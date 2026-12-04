## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_193007_33b9a3f3/artifacts/evidence/kg_queries/20260910_113029_b66eeead/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_193007_33b9a3f3/artifacts/evidence/kg_queries/20260910_113029_b66eeead/answer.md
Question: How to compute NMR chemical shifts and shielding tensors with HF method and a large basis set, including GIAO approach and printing of shifts referenced relative to a standard?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shifts and shielding tensors with HF method and a large basis set, including GIAO approach and printing of shifts referenced relative to a standard?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## NMR: [UseCase] Calculate ORCA NMR chemical shieldings @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
NMR chemical shifts at the HF, DFT ... levels ... can be obtained from the EPR/NMR module of ORCA.

No direct graph match was found for: HF, GIAO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:f7a7fea288eeedb3
- environmentvariable:3acc04fb854f7a37: NMR | EnvironmentVariable | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
- command:6f2eb2e74e3c691b: !HF | SyntaxCommand | 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
- environmentvariable:9e9deabf6b67216c: GIAO | EnvironmentVariable | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
- pattern:b4dfbb955cc66961: NMR Shielding (GIAO) | SyntaxPattern | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- section:b3e900677bcd5b07: Same-section syntax evidence | Section | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
- block:59557b3bea7a4fff: %autoci | SyntaxBlock | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.2 Basis Usage _ List of Features / ORCA_manual_6_1_0
- command:b430340724d40128: ! UHF cc-pVTZ G-Tensor ExtremeSCF AUTOCI-CCSD(T) | SyntaxCommand | 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, hf, giao
- matched: nmr, giao, hf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:3acc04fb854f7a37: NMR
- command:6f2eb2e74e3c691b: !HF
- environmentvariable:9e9deabf6b67216c: GIAO
- usecase:f7a7fea288eeedb3: Calculate ORCA NMR chemical shieldings

Sources:
{
  "citations": [
    {
      "uid": "usecase:f7a7fea288eeedb3"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6f2eb2e74e3c691b",
      "name": "!HF",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b4dfbb955cc66961",
      "name": "NMR Shielding (GIAO)",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:b3e900677bcd5b07",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:59557b3bea7a4fff",
...CONTENT_TRUNCATED...
"matched": [
      "nmr",
      "giao",
      "hf"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "command:6f2eb2e74e3c691b",
      "name": "!HF",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0",
      "matched_literals": [
        "hf"
      ]
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "giao"
      ]
    },
    {
      "uid": "usecase:f7a7fea288eeedb3",
      "name": "Calculate ORCA NMR chemical shieldings",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0"
    }
  ]
}

