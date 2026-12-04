## output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/evidence/kg_queries/20260910_112029_4f50f3b2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260910_192008_091886d5/artifacts/evidence/kg_queries/20260910_112029_4f50f3b2/answer.md
Question: How to compute fluorescence (emission) from S1 excited state using TDDFT in ORCA: optimize S1 geometry and compute emission energy, and how to obtain the transition dipole moment and oscillator strength for fluorescence rate calculation
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute fluorescence (emission) from S1 excited state using TDDFT in ORCA: optimize S1 geometry and compute emission energy, and how to obtain the transition dipole moment and oscillator strength for fluorescence rate calculation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] if (s1="alpha") then ... EndIf @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
if (s1="alpha") then ... EndIf

## [SyntaxPattern] ESD fluorescence VG triplet setup @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
Run an ESD fluorescence calculation using the VG approximation, but where "IROOTMULT TRIPLET" is added to the %TDDFT block.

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

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- param:8ddf878039b70767
- block:7c287728bad99d4d
- pattern:5a4f9e67fce0bd79
- pattern:de7b24276ce43beb
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- param:323772ecddbe4f73: "alpha" | SyntaxParameter | 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
- pattern:8869bb7b29e1f83d: if (s1=s2) then ... EndIf | SyntaxPattern | 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: s1, tddft
- matched: tddft, s1
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- param:8ddf878039b70767: s1
- pattern:5a4f9e67fce0bd79: if (s1="alpha") then ... EndIf
- pattern:de7b24276ce43beb: ESD fluorescence VG triplet setup

Sources:
{
  "citations": [
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:5a4f9e67fce0bd79"
    },
    {
      "uid": "pattern:de7b24276ce43beb"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "param:323772ecddbe4f73",
      "name": "\"alpha\"",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:8869bb7b29e1f83d",
      "name": "if (s1=s2) then ... EndIf",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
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
      "s1",
      "tddft"
    ],
    "matched": [
      "tddft",
      "s1"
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
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0",
      "matched_literals": [
        "s1"
      ]
    },
    {
      "uid": "pattern:5a4f9e67fce0bd79",
      "name": "if (s1=\"alpha\") then ... EndIf",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:de7b24276ce43beb",
      "name": "ESD fluorescence VG triplet setup",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    }
  ]
}

