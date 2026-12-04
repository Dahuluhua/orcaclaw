## output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122817_dc1deb7d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122817_dc1deb7d/answer.md
Question: How to compute condensed Fukui functions or atomic charges with different population analysis methods (Mulliken, Hirshfeld, Loewdin) in ORCA? What keywords control population analysis?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute condensed Fukui functions or atomic charges with different population analysis methods (Mulliken, Hirshfeld, Loewdin) in ORCA? What keywords control population analysis?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.6 Notes / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Keyword corrections are done internally when necessary.: Keyword corrections are done internally when necessary.
- [SyntaxOption] DecomposeFoscLength: Starting in ORCA 6.1, the keywords DoHigherMoments, DecomposeFoscLength and DecomposeFoscVelocity have been consolidated into a single, simplified keyword: DecomposeFosc.
- [SyntaxPattern] OPS-utilizing modules standardized input keywords: Input keywords have been standardized across all OPS-utilizing modules; Orca 5.x are no longer valid.
- [SyntaxPattern] CASSCF and MRCI absorption and ECD keywords not in %rel block: In CASSCF and MRCI, keywords controlling the absorption and ECD spectrum no longer belong in the %rel block.
- [SyntaxPattern] OPS tables values in atomic units (au): All values in the OPS tables are expressed in atomic units (au) unless otherwise specified.

## [SyntaxCommand] orca @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [SyntaxPattern] OPS-utilizing modules standardized input keywords @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.6 Notes / ORCA_manual_6_1_0
Input keywords have been standardized across all OPS-utilizing modules; Orca 5.x are no longer valid.

## [SyntaxParameter] ORCA input files @ 9 Utilities and Visualization / 9.2 Utility Programs / ORCA_manual_6_1_0
It is also able to generate ORCA input files

## [SyntaxPattern] ECP library keywords table @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
Table 2.38: Overview of library keywords for ECPs and associated basis sets available in ORCA. ECP keyword | Core | Elements | Valence basis sets

## [SyntaxBlock] %rel @ 2 Essential Calculation Elements / 2.12 Relativistic Calculations / 2.12.2 Approximate Relativistic Hamiltonians / ORCA_manual_6_1_0
The approximation can be controlled explicitly via the simple keywords !Rel1C (on) and !RelFull (off), or the OneCenter keyword in the %rel block.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:fb32bec868b9e9a8
- command:a753c3945400cd54
- pattern:07cc5a9dab7fec88
- param:a451408923a8f77e
- pattern:f742c408db9870a7
- block:066604109a087130
- concept:b9054e267f4d24d1: MBIS population analysis | Concept | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.7 MBIS Charges / ORCA_manual_6_1_0
- concept:fcd2e74d74fc8119: Population analysis section | Concept | 2 Essential Calculation Elements / 2.18 Fragment Specification / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "section:fb32bec868b9e9a8"
    },
    {
      "uid": "command:a753c3945400cd54"
    },
    {
      "uid": "pattern:07cc5a9dab7fec88"
    },
    {
      "uid": "param:a451408923a8f77e"
    },
    {
      "uid": "pattern:f742c408db9870a7"
    },
    {
      "uid": "block:066604109a087130"
    },
    {
      "uid": "concept:b9054e267f4d24d1",
      "name": "MBIS population analysis",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.7 MBIS Charges / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:fcd2e74d74fc8119",
      "name": "Population analysis section",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.18 Fragment Specification / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122924_8b64ef3c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122924_8b64ef3c/answer.md
Question: What is the ORCA keyword to request Hirshfeld population analysis and Mulliken population analysis? How to print atomic charges/charges with Hirshfeld, Mulliken, Loewdin? Is there a "%output" block option like Print[ P_Hirshfeld ]?"
Answer excerpt:
# ORCA manual KG answer

## Question

What is the ORCA keyword to request Hirshfeld population analysis and Mulliken population analysis? How to print atomic charges/charges with Hirshfeld, Mulliken, Loewdin? Is there a "%output" block option like Print[ P_Hirshfeld ]?"

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Print[ P_Hirshfeld ] @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
It can further be requested via the Print[ P_Hirshfeld ] 1 keyword in the %output block: %output Print[ P_Hirshfeld ] 1 # default = off end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request Hirshfeld charges in an ORCA calculation: The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword. It can further be requested via the Print[ P_Hirshfeld ] 1 keyword in the %output block
- [SyntaxOption] Print[ P_Hirshfeld ]: Print[ P_Hirshfeld ] 1 # default = off
- [SyntaxCommand] !HIRSHFELD: The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword.
! HIRSHFELD
- [SyntaxPattern] %output / Print[ P_Hirshfeld ] 1 / end: ```
%output
Print[ P_Hirshfeld ] 1 # default = off
end
```
- [SyntaxPattern] ATOM CHARGE SPIN: ```
ATOM CHARGE SPIN
0 O -0.333756 0.000000
1 H 0.1668
...CONTENT_TRUNCATED...
al_6_1_0
Outfile-file = name of an ORCA output file name of an ORCA Hessian file (for IR and Raman)

## [ExampleTemplate] %output print options for UHF natural orbital population analysis @ 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.11 Population Analysis of UNOs / ORCA_manual_6_1_0
Population analyses for *UHF natural Orbitals* can be requested via the respective print options in the %output block:

```
%output
Print[ P_UNO_OccNum ] = 1; # Occupation numbers
Print[ P_UNO_AtPopMO_M ] = 0; # Mulliken atom pop. per UNO
Print[ P_UNO_OrbPopMO_M] = 0; # Mulliken orbital pop. per UNO
Print[ P_UNO_ReducedOrbPopMO_M] = 0; # Mulliken reduced orbital pop. per UNO
Print[ P_UNO_AtPopMO_L ] = 0; # Loewdin atom pop. per UNO
Print[ P_UNO_OrbPopMO_L] = 0; # Loewdin orbital pop. per UNO
Print[ P_UNO_ReducedOrbPopMO_L] = 0; # Loewdin reduced orbital pop. per UNO
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:fb5de4627fb5b445
- section:b453e0f050baf33a
- block:b05923d18df30213
- templatevar:59749f1211de9485
- param:aa3e3afa23380fd3
- example:92660d662218ad75
- option:fb5de4627fb5b445: Print[ P_Hirshfeld ] | SyntaxOption | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
- option:c4ca4238a0b92382: 1 | SyntaxOption | 5 Spectroscopy and Properties / 5.3 Fractional Occupation Number Weighted Density (FOD) / 5.3.2 FOD Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: output, phirshfeld
- matched: phirshfeld, output
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:59749f1211de9485: P_Hirshfeld
- block:b05923d18df30213: %output
- option:fb5de4627fb5b445: Print[ P_Hirshfeld ]
- param:aa3e3afa23380fd3: Output-file

Sources:
{
  "citations": [
    {
      "uid": "concept:fb5de4627fb5b445"
    },
    {
      "uid": "section:b453e0f050baf33a"
    },
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "templatevar:59749f1211de9485"
    },
    {
      "uid": "param:aa3e3afa23380fd3"
    },
    {
      "uid": "example:92660d662218ad75"
    },
    {
      "uid": "option:fb5de4627fb5b445",
      "name": "Print[ P_Hirshfeld ]",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:c4ca4238a0b92382",
      "name": "1",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.3 Fractional Occupation Number Weighted Density (FOD) / 5.3.2 FOD Plots / ORCA_manual_6_1_0"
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
      "output",
      "phirshfeld"
    ],
    "matched": [
      "phirshfeld",
      "output"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "templatevar:59749f1211de9485",
      "name": "P_Hirshfeld",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "phirshfeld"
      ]
    },
    {
      "uid": "block:b05923d18df30213",
      "name": "%output",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "output"
      ]
    },
    {
      "uid": "option:fb5de4627fb5b445",
      "name": "Print[ P_Hirshfeld ]",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:aa3e3afa23380fd3",
      "name": "Output-file",
      "kind": "SyntaxParameter",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.1 orca__mapspc / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122932_b760b391/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_202810_6beabe8b/artifacts/evidence/kg_queries/20260910_122932_b760b391/answer.md
Question: What %output Print keys request Mulliken and Loewdin population analysis / charges? Print[ P_Mulliken ] and Print[ P_Loewdin ]?
Answer excerpt:
# ORCA manual KG answer

## Question

What %output Print keys request Mulliken and Loewdin population analysis / charges? Print[ P_Mulliken ] and Print[ P_Loewdin ]?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] P_MULLIKEN @ 2 Essential Calculation Elements / 2.4 Control of Output / 2.4.1 Print Options / ORCA_manual_6_1_0
P_MULLIKEN

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.1 Mulliken Population Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Print detailed Mulliken charges, bond orders, and MO populations: These options allow to get very detailed information about the computed wavefunctions and is much more convenient than to look at the MOs directly.
- [SyntaxOption] Print[ P_Mulliken ]: %output
Print[ P_Mulliken ] 1 # default = on
end
- [SyntaxOption] Print[ P_FragPopMO_M ]: Print[ P_FragPopMO_M ] 1 # Print the fragment population for for each MO
- [SyntaxOption] Print[ P_ReducedOrbPopMO_M ]: Print[ P_ReducedOrbPopMO_M] 1 # Print reduced orbital pop for each MO
- [SyntaxOption] Print[ P_OrbPopMO_M ]: Print[ P_OrbPopMO_M ] 1 # Print orbital populaiton for each MO
- [SyntaxOption] Print[ P_ReducedOrbPop_M ]: Print[ P_ReducedOrbPop_M ] 1 # Print reduced orb. Charges
- [SyntaxCommand] !MULLIKEN: The Mulliken population analysis can be invoked by the !MULLIKEN input keyword: ! MULLIKEN
- [TemplateVariable] P_Mulliken
...CONTENT_TRUNCATED...
Mulliken ] 1 # default = on
end

## [ExampleTemplate] %output print options for UHF natural orbital population analysis @ 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.11 Population Analysis of UNOs / ORCA_manual_6_1_0
Population analyses for *UHF natural Orbitals* can be requested via the respective print options in the %output block:

```
%output
Print[ P_UNO_OccNum ] = 1; # Occupation numbers
Print[ P_UNO_AtPopMO_M ] = 0; # Mulliken atom pop. per UNO
Print[ P_UNO_OrbPopMO_M] = 0; # Mulliken orbital pop. per UNO
Print[ P_UNO_ReducedOrbPopMO_M] = 0; # Mulliken reduced orbital pop. per UNO
Print[ P_UNO_AtPopMO_L ] = 0; # Loewdin atom pop. per UNO
Print[ P_UNO_OrbPopMO_L] = 0; # Loewdin orbital pop. per UNO
Print[ P_UNO_ReducedOrbPopMO_L] = 0; # Loewdin reduced orbital pop. per UNO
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

- environmentvariable:6c90c62a8b239b9b
- section:808ad14b5c057a72
- block:b05923d18df30213
- templatevar:a1b0cabb543d6c6c
- option:8955f9fb137a09a7
- example:92660d662218ad75
- pattern:413e28673a936b38: %output / Print[ P_Mayer ] 1 / end | SyntaxPattern | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.4 Mayer Population Analysis / ORCA_manual_6_1_0
- option:285ae08d1c1b62c3: Print[ P_UNO_AtPopMO_L ] | SyntaxOption | 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.11 Population Analysis of UNOs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: output, pmulliken, ploewdin
- matched: pmulliken, ploewdin, output
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:b05923d18df30213: %output
- environmentvariable:6c90c62a8b239b9b: P_MULLIKEN
- templatevar:a1b0cabb543d6c6c: P_Loewdin
- option:8955f9fb137a09a7: Print[ P_Mulliken ]

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:6c90c62a8b239b9b"
    },
    {
      "uid": "section:808ad14b5c057a72"
    },
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "templatevar:a1b0cabb543d6c6c"
    },
    {
      "uid": "option:8955f9fb137a09a7"
    },
    {
      "uid": "example:92660d662218ad75"
    },
    {
      "uid": "pattern:413e28673a936b38",
      "name": "%output / Print[ P_Mayer ] 1 / end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.4 Mayer Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:285ae08d1c1b62c3",
      "name": "Print[ P_UNO_AtPopMO_L ]",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.11 Population Analysis of UNOs / ORCA_manual_6_1_0"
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
      "output",
      "pmulliken",
      "ploewdin"
    ],
    "matched": [
      "pmulliken",
      "ploewdin",
      "output"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:b05923d18df30213",
      "name": "%output",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "output"
      ]
    },
    {
      "uid": "environmentvariable:6c90c62a8b239b9b",
      "name": "P_MULLIKEN",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.4 Control of Output / 2.4.1 Print Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "pmulliken"
      ]
    },
    {
      "uid": "templatevar:a1b0cabb543d6c6c",
      "name": "P_Loewdin",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.2 Löwdin Population Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "ploewdin"
      ]
    },
    {
      "uid": "option:8955f9fb137a09a7",
      "name": "Print[ P_Mulliken ]",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.1 Mulliken Population Analysis / ORCA_manual_6_1_0"
    }
  ]
}

