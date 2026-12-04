## output/candidate_run_formaldehyde_20260910_212909_f761a577/artifacts/evidence/kg_queries/20260910_132952_4193e67a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260910_212909_f761a577/artifacts/evidence/kg_queries/20260910_132952_4193e67a/answer.md
Question: How to compute fluorescence emission rate / oscillator strength for S1->S0 transition using TDDFT in ORCA 6.0? What is the correct keyword for emission and transition dipole between ground and excited state?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute fluorescence emission rate / oscillator strength for S1->S0 transition using TDDFT in ORCA 6.0? What is the correct keyword for emission and transition dipole between ground and excited state?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0, correct. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request a conical intersection minimum between two excited states: In an analogous way, the conical intersection minima between two excited states can be requested by selection both an IROOT and a JROOT, shown below.
- [SyntaxOption] SF: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

## [SyntaxParameter] NewECP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0
you must use NewECP or DelECP

## [SyntaxPattern] SF true @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.5 Collinear Spin-Flip TDA (SF-TD-DFT) / ORCA_manual_6_1_0
SF true

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:df12d23db0203c04
- param:8ddf878039b70767
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- param:4d8438369e61874c
- pattern:5851c5b6196e40bb
- option:b326b5062b2f0e69: TRUE | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
- pattern:a65ef47329090dea: %tddft / FIRKEEPFIRSTREF TRUE | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s1, s0, tddft, correct
- matched: tddft, s1
- missing: s0, correct
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- param:8ddf878039b70767: s1
- option:60d31eb37595dd44: SF
- param:4d8438369e61874c: NewECP

Sources:
{
  "citations": [
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "param:4d8438369e61874c"
    },
    {
      "uid": "pattern:5851c5b6196e40bb"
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
      "s1",
      "s0",
      "tddft",
      "correct"
    ],
    "matched": [
      "tddft",
      "s1"
    ],
    "missing": [
      "s0",
      "correct"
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
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0",
      "matched_literals": [
        "s1"
      ]
    },
    {
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:4d8438369e61874c",
      "name": "NewECP",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260910_212909_f761a577/artifacts/evidence/kg_queries/20260910_133001_015fffdb/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260910_212909_f761a577/artifacts/evidence/kg_queries/20260910_133001_015fffdb/answer.md
Question: In TDDFT, how to compute transition dipole moment and oscillator strength and Einstein A coefficient (radiative rate) between ground and excited state for emission? What keyword controls IROOT for emission from optimized excited state geometry, and how to get the emission energy?
Answer excerpt:
# ORCA manual KG answer

## Question

In TDDFT, how to compute transition dipole moment and oscillator strength and Einstein A coefficient (radiative rate) between ground and excited state for emission? What keyword controls IROOT for emission from optimized excited state geometry, and how to get the emission energy?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IROOT @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0
IROOT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] optimize first excited state of ethylene: An optimization of the first excited state of ethylene:
- [TemplateVariable] tddft_root_index: IRoot 1
- [SyntaxPattern] %tddft ... end: %tddft
IRoot 1
end
- [TemplateVariable] method_and_basis_line: ! BLYP SVP Opt
! BLYP SVP OPT
- [SyntaxPattern] ! BLYP SVP Opt: ``` ! BLYP SVP Opt

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] iroot @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
iroot 0 # root for given imult counting from zero

## [SyntaxPattern] %tddft ... end @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0
%tddft
IRoot 1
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

- environmentvariable:e888117612c7316f
- section:6e7cb77fa21090ba
- block:7c287728bad99d4d
- option:e888117612c7316f
- pattern:fbf58b4c2d050822
- pattern:d9407f54fc198673
- option:9637be028ca37346: nroots | SyntaxOption | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
- pattern:a65ef47329090dea: %tddft / FIRKEEPFIRSTREF TRUE | SyntaxPattern | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: tddft, iroot
- matched: iroot, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- environmentvariable:e888117612c7316f: IROOT
- pattern:fbf58b4c2d050822: %tddft ... end
- section:6e7cb77fa21090ba: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:e888117612c7316f"
    },
    {
      "uid": "section:6e7cb77fa21090ba"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:e888117612c7316f"
    },
    {
      "uid": "pattern:fbf58b4c2d050822"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "option:9637be028ca37346",
      "name": "nroots",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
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
      "tddft",
      "iroot"
    ],
    "matched": [
      "iroot",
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
      "uid": "environmentvariable:e888117612c7316f",
      "name": "IROOT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD / ORCA_manual_6_1_0",
      "matched_literals": [
        "iroot"
      ]
    },
    {
      "uid": "pattern:fbf58b4c2d050822",
      "name": "%tddft ... end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:6e7cb77fa21090ba",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.1 Geometry Optimizations / ORCA_manual_6_1_0"
    }
  ]
}

