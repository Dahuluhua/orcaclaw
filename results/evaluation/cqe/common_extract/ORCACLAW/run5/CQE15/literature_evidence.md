## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054035_90203da6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054035_90203da6/answer.md
Question: spin-flip TDDFT with CAM-B3LYP: keyword syntax, and minimum-energy crossing point (MECP) / conical intersection optimization (SurfCrossOpt) syntax
Answer excerpt:
# ORCA manual KG answer

## Question

spin-flip TDDFT with CAM-B3LYP: keyword syntax, and minimum-energy crossing point (MECP) / conical intersection optimization (SurfCrossOpt) syntax

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CAM-B3LYP @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

Related or per-literal evidence (must not be combined into the requested structure):

## [WorkflowStep] Use %tddft block @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
%tddft ... end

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

- source_count: 9
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:3889bd78462bd7dd
- environmentvariable:7e453de9e6b4d28d
- workflow:02eed56643f8df92
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- command:95f0b9202b25eec4
- chunk:f067c4877402919c: Chunk 350 | Chunk | Chunk 350
- section:5fe8d7c0f3d0e514: 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA > 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: tddft, camb3lyp, mecp, surfcrossopt
- matched: camb3lyp, surfcrossopt, mecp, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- concept:3889bd78462bd7dd: CAM-B3LYP
- environmentvariable:7e453de9e6b4d28d: MECP
- workflow:02eed56643f8df92: Use %tddft block

Sources:
{
  "citations": [
    {
      "uid": "concept:3889bd78462bd7dd"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d"
    },
    {
      "uid": "workflow:02eed56643f8df92"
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
      "uid": "chunk:f067c4877402919c",
      "name": "Chunk 350",
      "kind": "Chunk",
      "source": "Chunk 350"
    },
    {
      "uid": "section:5fe8d7c0f3d0e514",
      "name": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA > 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) > ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 9,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "tddft",
      "camb3lyp",
      "mecp",
      "surfcrossopt"
    ],
    "matched": [
      "camb3lyp",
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
      "uid": "concept:3889bd78462bd7dd",
      "name": "CAM-B3LYP",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "camb3lyp"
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
      "uid": "workflow:02eed56643f8df92",
      "name": "Use %tddft block",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054053_0fdcd016/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054053_0fdcd016/answer.md
Question: spin-flip SF-TDA / SF-TDDFT: how to request spin-flip excitation from triplet reference, NRoots, SF keyword, and whether SurfCrossOpt MECP works with SF-TDDFT for S0/S1 and S0/T1 crossings
Answer excerpt:
# ORCA manual KG answer

## Question

spin-flip SF-TDA / SF-TDDFT: how to request spin-flip excitation from triplet reference, NRoots, SF keyword, and whether SurfCrossOpt MECP works with SF-TDDFT for S0/S1 and S0/T1 crossings

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nroots, surfcrossopt. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

## [Conceptual context] NROOTS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.11 Example_ Large Active Spaces using ICE-CI / ORCA_manual_6_1_0
NROOTS

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] nroots @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
Keywords which may need to be changed here are nroots, mult, weights, and irrep.

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] ! ZINDO/S TightSCF DIIS NoMOPrint ; %cis NRoots | 40 ; end ; * xyz 0 1 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.2 Semiempirical Methods / ORCA_manual_6_1_0
TABLE[# Test CIS in conjunction with INDO/S] :: ! ZINDO/S TightSCF DIIS NoMOPrint ; %cis<br>NRoots | 40 ; end ; * xyz 0 1

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 16
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:297dba9348e69c0d
- environmentvariable:9637be028ca37346
- option:9637be028ca37346
- option:60d31eb37595dd44
- pattern:64e6d2c64cce8890
- pattern:5851c5b6196e40bb
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1) | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- option:b326b5062b2f0e69: TRUE | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: sftda, sftddft, nroots, sf, surfcrossopt
- matched: sf, sftda, sftddft
- missing: nroots, surfcrossopt
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- concept:297dba9348e69c0d: SF-TDA
- option:9637be028ca37346: nroots
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "environmentvariable:9637be028ca37346"
    },
    {
      "uid": "option:9637be028ca37346"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:64e6d2c64cce8890"
    },
    {
      "uid": "pattern:5851c5b6196e40bb"
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:b326b5062b2f0e69",
      "name": "TRUE",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 16,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "sftda",
      "sftddft",
      "nroots",
      "sf",
      "surfcrossopt"
    ],
    "matched": [
      "sf",
      "sftda",
      "sftddft"
    ],
    "missing": [
      "nroots",
      "surfcrossopt"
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
        "sftda",
        "sftddft"
      ]
    },
    {
      "uid": "option:9637be028ca37346",
      "name": "nroots",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054055_ee25591b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054055_ee25591b/answer.md
Question: MECP SurfCrossOpt %mecp block options for intersystem crossing between singlet and triplet; how to specify mult 1 and the crossing between S0 and T1
Answer excerpt:
# ORCA manual KG answer

## Question

MECP SurfCrossOpt %mecp block options for intersystem crossing between singlet and triplet; how to specify mult 1 and the crossing between S0 and T1

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0, t1. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## [SyntaxCommand] ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:b2c430b259c5bddf
- block:42e6be89727f5093
- option:3750ad3a142338ee
- command:04fc0fba81d0ab3a
- command:95f0b9202b25eec4
- command:c8d31b84b2a59a67
- option:0f9f2d92c2583ef9: mult | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- option:03cfc3fd8efd13a8: MOInp | SyntaxOption | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mecp, surfcrossopt, s0, t1
- matched: surfcrossopt, mecp
- missing: s0, t1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:42e6be89727f5093: %mecp
- option:3750ad3a142338ee: SurfCrossOpt
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2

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
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "command:c8d31b84b2a59a67"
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
      "mecp",
      "surfcrossopt",
      "s0",
      "t1"
    ],
    "matched": [
      "surfcrossopt",
      "mecp"
    ],
    "missing": [
      "s0",
      "t1"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b2c430b259c5bddf",
      "name": "casscf_weights[0] = 0.5,0.2,0.2,0.2",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054112_34b9f17d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054112_34b9f17d/answer.md
Question: ORCA conical intersection optimization section 4.9 CI minima, how to request S0/S1 conical intersection optimization, SurfCrossNumFreq or CI optimization with SF-TDA from triplet reference
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA conical intersection optimization section 4.9 CI minima, how to request S0/S1 conical intersection optimization, SurfCrossNumFreq or CI optimization with SF-TDA from triplet reference

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ci, s0, s1, surfcrossnumfreq. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] SF-TDA @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
The collinear spin-flip version of CIS/TDA (always starting from an open-shell reference!) can be invoked in a similar manner, using: %tddft Nroots 5 sf true end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF-TDA EXCITED STATES @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF-TDA EXCITED STATES

## [SyntaxBlock] * XYZ 0 1 @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:297dba9348e69c0d
- section:df12d23db0203c04
- option:60d31eb37595dd44
- pattern:717e9c2ff8b196c1
- block:f71387f3576b1b01
- block:7c287728bad99d4d
- pattern:5851c5b6196e40bb: SF true | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
- option:b326b5062b2f0e69: TRUE | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ci, s0, s1, surfcrossnumfreq, sftda
- matched: sftda
- missing: ci, s0, s1, surfcrossnumfreq
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:297dba9348e69c0d: SF-TDA
- option:60d31eb37595dd44: SF
- section:df12d23db0203c04: Same-section syntax evidence
- pattern:717e9c2ff8b196c1: SF-TDA EXCITED STATES

Sources:
{
  "citations": [
    {
      "uid": "concept:297dba9348e69c0d"
    },
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:717e9c2ff8b196c1"
    },
    {
      "uid": "block:f71387f3576b1b01"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:5851c5b6196e40bb",
      "name": "SF true",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:b326b5062b2f0e69",
      "name": "TRUE",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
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
      "ci",
      "s0",
      "s1",
      "surfcrossnumfreq",
      "sftda"
    ],
    "matched": [
      "sftda"
    ],
    "missing": [
      "ci",
      "s0",
      "s1",
      "surfcrossnumfreq"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:df12d23db0203c04",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:717e9c2ff8b196c1",
      "name": "SF-TDA EXCITED STATES",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054113_36d3bc76/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054113_36d3bc76/answer.md
Question: %mecp block full options list: Mult, ETol, GTol, MaxIter, Hessian, PreOpt; how to specify which two states cross with NRoots
Answer excerpt:
# ORCA manual KG answer

## Question

%mecp block full options list: Mult, ETol, GTol, MaxIter, Hessian, PreOpt; how to specify which two states cross with NRoots

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] PREOPT @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
PREOPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure a CASSCF calculation: Simple input keywords for CASSCF are given in Table 3.47. All of them require the CASSCF block as minimal input, the options for which are given below.
- [SyntaxOption] RTol: RTol 1e-10 # default 0.1*ETol in CASSCF
- [SyntaxOption] FreezeActive: FreezeActive 0.03 # keep almost doubly occupied orbitals as long as their contribution is less than 3% to the ||g||
- [SyntaxOption] FreezeIE: FreezeIE 0.4 # keep active space until int-ext rotation have a contribution of less than 40% to the ||g||
- [SyntaxOption] ExactDiagSwitch: ExactDiagSwitch 512 # up to this dimension the Hessian is exactly diagonalized (small problems)
- [SyntaxOption] printgstate: printgstate true # optional printing of the state-specific orbital gradients
- [SyntaxBlock] CFG input mask: define arbitrary CI space using the CFG input mask refs arbitrary CFGs. {2 2 2 0 0 0}
- [SyntaxOption] NTOStates: NTOStates 1,2,3 #States to consider for NTO analysis. If empty, all are done

## [SyntaxOption] ETol @ 3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0
ETol 9

## [SyntaxOption] GTol @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
GTol 1e-3 # convergence criteria for ||g||

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxBlock] orbital optimization @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
orbital optimization (optional)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:b0a00d10b9ff6ca9
- section:95e339805e928164
- option:e80201a204f2fc9f
- option:71413387227f39e2
- option:4508a9419f4e73e8
- block:45ed84402f882031
- block:9f6a9d7dc5557e60: %casscf | SyntaxBlock | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
- block:a91449b152f4f679: %ice | SyntaxBlock | 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: mecp, etol, gtol, maxiter, preopt
- matched: gtol, preopt, etol, maxiter, mecp
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:71413387227f39e2: GTol
- option:e80201a204f2fc9f: ETol
- option:4508a9419f4e73e8: MaxIter
- environmentvariable:b0a00d10b9ff6ca9: PREOPT

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:b0a00d10b9ff6ca9"
    },
    {
      "uid": "section:95e339805e928164"
    },
    {
      "uid": "option:e80201a204f2fc9f"
    },
    {
      "uid": "option:71413387227f39e2"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "block:45ed84402f882031"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:a91449b152f4f679",
      "name": "%ice",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.10 Large-scale approximate CASSCF_ ICE-SCF / ORCA_manual_6_1_0"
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
      "mecp",
      "etol",
      "gtol",
      "maxiter",
      "preopt"
    ],
    "matched": [
      "gtol",
      "preopt",
      "etol",
      "maxiter",
      "mecp"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:71413387227f39e2",
      "name": "GTol",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "gtol"
      ]
    },
    {
      "uid": "option:e80201a204f2fc9f",
      "name": "ETol",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.13 Arbitrary Order Coupled-Cluster (MRCC interface) / ORCA_manual_6_1_0",
      "matched_literals": [
        "etol"
      ]
    },
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
      ]
    },
    {
      "uid": "environmentvariable:b0a00d10b9ff6ca9",
      "name": "PREOPT",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "preopt"
      ]
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054133_988e969b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054133_988e969b/answer.md
Question: Optimize conical intersection between two states using ORCA: SurfCrossOpt with CI optimization, the %mecp block IrootMult Jroot, how to optimize S0/S1 seam and S0/T1 seam with the same optimizer
Answer excerpt:
# ORCA manual KG answer

## Question

Optimize conical intersection between two states using ORCA: SurfCrossOpt with CI optimization, the %mecp block IrootMult Jroot, how to optimize S0/S1 seam and S0/T1 seam with the same optimizer

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CI module @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0
The CI module reads in the SCF wavefunction and optimizes the coefficient of the CI expansion.

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] casscf_weights[0] = 0.5,0.2,0.2,0.2 @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
casscf_weights[0] = 0.5,0.2,0.2,0.2 # singlet weights

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxOption] IROOTMULT @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
IROOTMULT TRIPLET would search in the triplet PES

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:9a1ff87aec739789
- environmentvariable:7e453de9e6b4d28d
- pattern:b2c430b259c5bddf
- option:3750ad3a142338ee
- option:ec35f136d207177e
- command:95f0b9202b25eec4
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- chunk:f067c4877402919c: Chunk 350 | Chunk | Chunk 350

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, ci, mecp, irootmult, s0
- matched: surfcrossopt, irootmult, mecp, ci
- missing: s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- option:ec35f136d207177e: IROOTMULT
- environmentvariable:7e453de9e6b4d28d: MECP
- module:9a1ff87aec739789: CI module

Sources:
{
  "citations": [
    {
      "uid": "module:9a1ff87aec739789"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d"
    },
    {
      "uid": "pattern:b2c430b259c5bddf"
    },
    {
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "option:ec35f136d207177e"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "chunk:f067c4877402919c",
      "name": "Chunk 350",
      "kind": "Chunk",
      "source": "Chunk 350"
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
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "surfcrossopt",
      "ci",
      "mecp",
      "irootmult",
      "s0"
    ],
    "matched": [
      "surfcrossopt",
      "irootmult",
      "mecp",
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
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "surfcrossopt"
      ]
    },
    {
      "uid": "option:ec35f136d207177e",
      "name": "IROOTMULT",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0",
      "matched_literals": [
        "irootmult"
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
      "uid": "module:9a1ff87aec739789",
      "name": "CI module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0",
      "matched_literals": [
        "ci"
      ]
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054326_ad38966f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054326_ad38966f/answer.md
Question: %tddft spin flip options: DoSF, SF true, and how spin-flip excitation reference multiplicity works. Does SF require the reference to be triplet and do spin-flip roots include Ms=-1,0,+1?
Answer excerpt:
# ORCA manual KG answer

## Question

%tddft spin flip options: DoSF, SF true, and how spin-flip excitation reference multiplicity works. Does SF require the reference to be triplet and do spin-flip roots include Ms=-1,0,+1?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: dosf. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] FLIP @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
FLIP

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Another approach to obtain excited states via CIS/TD-DFT are the so called spin-flip methods...: Another approach to obtain excited states via CIS/TD-DFT are the so called spin-flip methods...
- [SyntaxCommand] !DEF2-TZVPD OPT: !DEF2-TZVPD OPT
- [TemplateVariable] functional_hyb_gga_xc_bhandhlyp: Functional hyb_gga_xc_bhandhlyp
- [SyntaxPattern] STATE 3: E= 0.106201 au 2.890 eV 23308.4 cm**-1 <S**2> = 1.029543 Mult 3: STATE 3: E= 0.106201 au 2.890 eV 23308.4 cm**-1 <S**2> = 1.029543␣
,→Mult 3
- [SyntaxPattern] STATE 3: E= 0.108154 au 2.943 eV 23737.1 cm**-1 <S**2> = 1.030736 Mult 3: STATE 3: E= 0.108154 au 2.943 eV 23737.1 cm**-1 <S**2> = 1.030736␣
,→Mult 3
- [SyntaxPattern] STATE 1: E= 0.024173 au 0.658 eV 5305.3 cm**-1 <S**2> = 0.023478 Mult 1: STATE 1: E= 0.024173 au 0.658 eV 5305.3 cm**-1 <S**2> = 0.023478␣
...CONTENT_TRUNCATED...
0.032615

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## [SyntaxPattern] (SPIN-FLIP GROUND STATE) @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
(SPIN-FLIP GROUND STATE)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:e6e5fd26daa9bca9
- section:5fe8d7c0f3d0e514
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- pattern:5851c5b6196e40bb
- pattern:8680a96cb90282ae
- option:b326b5062b2f0e69: TRUE | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
- pattern:a65ef47329090dea: %tddft / FIRKEEPFIRSTREF TRUE | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, dosf, sf, flip
- matched: sf, flip, tddft
- missing: dosf
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- block:7c287728bad99d4d: %TDDFT
- environmentvariable:e6e5fd26daa9bca9: FLIP
- pattern:8680a96cb90282ae: (SPIN-FLIP GROUND STATE)

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e6e5fd26daa9bca9"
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
      "uid": "pattern:5851c5b6196e40bb"
    },
    {
      "uid": "pattern:8680a96cb90282ae"
    },
    {
      "uid": "option:b326b5062b2f0e69",
      "name": "TRUE",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "tddft",
      "dosf",
      "sf",
      "flip"
    ],
    "matched": [
      "sf",
      "flip",
      "tddft"
    ],
    "missing": [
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
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "environmentvariable:e6e5fd26daa9bca9",
      "name": "FLIP",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0",
      "matched_literals": [
        "flip"
      ]
    },
    {
      "uid": "pattern:8680a96cb90282ae",
      "name": "(SPIN-FLIP GROUND STATE)",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054327_1317874d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054327_1317874d/answer.md
Question: for MECP between singlet and triplet surfaces, is the correct %mecp syntax "Mult 3" with a singlet reference (charge 0 multiplicity 1), or does the reference need to be the triplet. How does SurfCrossOpt define which two states cross
Answer excerpt:
# ORCA manual KG answer

## Question

for MECP between singlet and triplet surfaces, is the correct %mecp syntax "Mult 3" with a singlet reference (charge 0 multiplicity 1), or does the reference need to be the triplet. How does SurfCrossOpt define which two states cross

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


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054411_60af84f5/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054411_60af84f5/answer.md
Question: conical intersection optimization keyword SurfCrossOpt vs a separate CI optimization. In the conical intersection section 4.9, what is the main keyword to trigger S0/S1 conical intersection minimization and does it use %mecp block with IrootMult Jroot
Answer excerpt:
# ORCA manual KG answer

## Question

conical intersection optimization keyword SurfCrossOpt vs a separate CI optimization. In the conical intersection section 4.9, what is the main keyword to trigger S0/S1 conical intersection minimization and does it use %mecp block with IrootMult Jroot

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

## CI: [Concept] variational solution of the CI problem @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0
the program keeps cycling between variational solution of the CI problem, generation of new configurations and perturbative selection until convergence of the energy is achieved

No direct graph match was found for: S0

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- usecase:dec0dde48251dcbf
- concept:402b7a933060563f
- option:3750ad3a142338ee: SurfCrossOpt | SyntaxOption | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- environmentvariable:7e453de9e6b4d28d: MECP | EnvironmentVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
- block:42e6be89727f5093: %mecp | SyntaxBlock | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- pattern:b2c430b259c5bddf: casscf_weights[0] = 0.5,0.2,0.2,0.2 | SyntaxPattern | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- command:1e6f81603f3bb3d5: ! B3LYP SV SurfCrossOpt SurfCrossNumFreq | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: surfcrossopt, ci, s0, s1, mecp
- matched: surfcrossopt, mecp
- missing: ci, s0, s1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- environmentvariable:7e453de9e6b4d28d: MECP
- usecase:dec0dde48251dcbf: Configure an MECP optimization with PES2 settings
- concept:402b7a933060563f: variational solution of the CI problem

Sources:
{
  "citations": [
    {
      "uid": "usecase:dec0dde48251dcbf"
    },
    {
      "uid": "concept:402b7a933060563f"
    },
    {
      "uid": "option:3750ad3a142338ee",
      "name": "SurfCrossOpt",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:7e453de9e6b4d28d",
      "name": "MECP",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0"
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
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:1e6f81603f3bb3d5",
      "name": "! B3LYP SV SurfCrossOpt SurfCrossNumFreq",
      "kind": "SyntaxCommand",
      "sou
...CONTENT_TRUNCATED...
"matched": [
      "surfcrossopt",
      "mecp"
    ],
    "missing": [
      "ci",
      "s0",
      "s1"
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
    },
    {
      "uid": "concept:402b7a933060563f",
      "name": "variational solution of the CI problem",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.3 A Simple Example Calculation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054608_15b0c499/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054608_15b0c499/answer.md
Question: %mecp block all valid keywords/options: list of settings for SurfCrossOpt MECP optimization convergence tolerances (EThresh, GThresh, MaxIter, TolE, TolG, Etol, Gtol, dE, MaxIter)
Answer excerpt:
# ORCA manual KG answer

## Question

%mecp block all valid keywords/options: list of settings for SurfCrossOpt MECP optimization convergence tolerances (EThresh, GThresh, MaxIter, TolE, TolG, Etol, Gtol, dE, MaxIter)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: gthresh. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] MECP @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / ORCA_manual_6_1_0
MECP

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] casscf_weights[0] = 0.5,0.2,0.2,0.2 @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
casscf_weights[0] = 0.5,0.2,0.2,0.2 # singlet weights

## [SyntaxOption] SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
SurfCrossOpt true # switches on the MECP optimization
alternatively use: ! SurfCrossOpt

## [SyntaxOption] EThresh @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0
EThresh value | Energy threshold up to which CSFs are included (in eV)

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxCommand] ! SurfCrossOpt @ 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / 4.10.1 Keywords / ORCA_manual_6_1_0
alternatively use: ! SurfCrossOpt

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:7e453de9e6b4d28d
- pattern:b2c430b259c5bddf
- option:3750ad3a142338ee
- option:e01ffdbd0f5bca77
- option:4508a9419f4e73e8
- command:95f0b9202b25eec4
- command:04fc0fba81d0ab3a: ! B3LYP TZVP Opt SurfCrossOpt SlowConv | SyntaxCommand | 4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0
- templatevar:542cff5f1e069d52: Ethresh value | TemplateVariable | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mecp, surfcrossopt, ethresh, gthresh, maxiter
- matched: surfcrossopt, ethresh, maxiter, mecp
- missing: gthresh
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3750ad3a142338ee: SurfCrossOpt
- option:e01ffdbd0f5bca77: EThresh
- option:4508a9419f4e73e8: MaxIter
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
      "uid": "option:3750ad3a142338ee"
    },
    {
      "uid": "option:e01ffdbd0f5bca77"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "command:95f0b9202b25eec4"
    },
    {
      "uid": "command:04fc0fba81d0ab3a",
      "name": "! B3LYP TZVP Opt SurfCrossOpt SlowConv",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.10 Minimum Energy Crossing Points (MECP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:542cff5f1e069d52",
      "name": "Ethresh value",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0"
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
      "mecp",
      "surfcrossopt",
      "ethresh",
      "gthresh",
      "maxiter"
    ],
    "matched": [
      "surfcrossopt",
      "ethresh",
      "maxiter",
      "mecp"
    ],
    "missing": [
      "gthresh"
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
      "uid": "option:e01ffdbd0f5bca77",
      "name": "EThresh",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "ethresh"
      ]
    },
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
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


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054609_77fac179/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054609_77fac179/answer.md
Question: SF-TDDFT spin-flip TDA %tddft block: what option enables spin flip, is it "SF true" or "DoSF" or "SFType", and how to request TDA (RPA false or TDA true) exactly
Answer excerpt:
# ORCA manual KG answer

## Question

SF-TDDFT spin-flip TDA %tddft block: what option enables spin flip, is it "SF true" or "DoSF" or "SFType", and how to request TDA (RPA false or TDA true) exactly

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: tda, dosf. This is identity coverage, not a completeness/correctness decision.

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

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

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

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:297dba9348e69c0d
- section:89310437b72fe769
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- pattern:5851c5b6196e40bb
- pattern:a65ef47329090dea
- command:9f80a24901be17db: RPAC | SyntaxCommand | 3 Model Chemistries / 3.9 Random Phase Approximation (RPA) / ORCA_manual_6_1_0
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: sftddft, tda, tddft, sf, dosf
- matched: sf, tddft, sftddft
- missing: tda, dosf
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- option:60d31eb37595dd44: SF
- concept:297dba9348e69c0d: SF-TDA
- command:9f80a24901be17db: RPAC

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
      "uid": "pattern:5851c5b6196e40bb"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "command:9f80a24901be17db",
      "name": "RPAC",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.9 Random Phase Approximation (RPA) / ORCA_manual_6_1_0"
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
      "sftddft",
      "tda",
      "tddft",
      "sf",
      "dosf"
    ],
    "matched": [
      "sf",
      "tddft",
      "sftddft"
    ],
    "missing": [
      "tda",
      "dosf"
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
        "sftddft"
      ]
    },
    {
      "uid": "command:9f80a24901be17db",
      "name": "RPAC",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.9 Random Phase Approximation (RPA) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054905_77ec1565/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_20260913_134024_ec2a76f7/artifacts/evidence/kg_queries/20260913_054905_77ec1565/answer.md
Question: conical intersection optimization between excited states section 4.9: what is the main keyword to trigger CI minimization (CI, CIOPT, ConicalIntersection, OptCI), and how does it combine with SF TDDFT to find S0/S1 conical intersection
Answer excerpt:
# ORCA manual KG answer

## Question

conical intersection optimization between excited states section 4.9: what is the main keyword to trigger CI minimization (CI, CIOPT, ConicalIntersection, OptCI), and how does it combine with SF TDDFT to find S0/S1 conical intersection

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ciopt, conicalintersection, optci. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CI module @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0
The CI module reads in the SCF wavefunction and optimizes the coefficient of the CI expansion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The full CI results for that is 1.50 eV, so it is already almost there!: The full CI results for that is 1.50 eV, so it is already almost there!
- [SyntaxCommand] !DEF2-TZVPD OPT: !DEF2-TZVPD OPT
- [TemplateVariable] functional_hyb_gga_xc_bhandhlyp: Functional hyb_gga_xc_bhandhlyp
- [SyntaxPattern] 0.233 eV: the final predicted adiabatic singlet-triplet gap is 0.233 eV
- [TemplateVariable] spin_multiplicity: * xyz 0 3
- [SyntaxPattern] UHF/UKS reference: multiplicity estimated based on rounded <S**2> value, RELEVANCE IS LIMITED!: UHF/UKS reference: multiplicity estimated based on rounded <S**2> value, RELEVANCE␣
,→IS LIMITED!
- [SyntaxPattern] STATE 3: E= 0.
...CONTENT_TRUNCATED...
: STATE 3: E= 0.108154 au 2.943 eV 23737.1 cm**-1 <S**2> = 1.030736␣
,→Mult 3

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxPattern] SF-TDA EXCITED STATES @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF-TDA EXCITED STATES

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## [SyntaxOption] TRUE @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
set USEJ TRUE

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:9a1ff87aec739789
- section:5fe8d7c0f3d0e514
- option:60d31eb37595dd44
- pattern:717e9c2ff8b196c1
- pattern:5851c5b6196e40bb
- option:b326b5062b2f0e69
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- block:444d0080aafefd44: %METHOD | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ci, ciopt, conicalintersection, optci, sf
- matched: sf, ci
- missing: ciopt, conicalintersection, optci
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:60d31eb37595dd44: SF
- module:9a1ff87aec739789: CI module
- pattern:5851c5b6196e40bb: SF true
- option:b326b5062b2f0e69: TRUE

Sources:
{
  "citations": [
    {
      "uid": "module:9a1ff87aec739789"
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
      "ci",
      "ciopt",
      "conicalintersection",
      "optci",
      "sf"
    ],
    "matched": [
      "sf",
      "ci"
    ],
    "missing": [
      "ciopt",
      "conicalintersection",
      "optci"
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
      "uid": "module:9a1ff87aec739789",
      "name": "CI module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.1 Introduction / ORCA_manual_6_1_0",
      "matched_literals": [
        "ci"
      ]
    },
    {
      "uid": "pattern:5851c5b6196e40bb",
      "name": "SF true",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:b326b5062b2f0e69",
      "name": "TRUE",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    }
  ]
}

