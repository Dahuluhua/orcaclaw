## output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_101929_4a7f372e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_101929_4a7f372e/answer.md
Question: ORCA keywords to print Mulliken, Hirshfeld, and Loewdin population analysis (atomic charges) in a single-point ROHF calculation
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA keywords to print Mulliken, Hirshfeld, and Loewdin population analysis (atomic charges) in a single-point ROHF calculation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [EnvironmentVariable] ROHF @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
ROHF

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [SyntaxPattern] ! ROHF def2-svp tightscf pmodel AUTOCI-CCSD @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.9 Keywords / ORCA_manual_6_1_0
``` ! ROHF def2-svp tightscf pmodel AUTOCI-CCSD ```

## [SyntaxOption] ROHFOP @ 3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / 3.1.1 ROHF Options / ORCA_manual_6_1_0
ROHFOP Case User # manual input of ROHF variables

## [SyntaxCommand] AUTOCI-CCSD @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.9 Keywords / ORCA_manual_6_1_0
! ROHF def2-svp tightscf pmodel AUTOCI-CCSD

## [SyntaxOption] def2-TZVPP/C @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0
def2-TZVPP/C | H–Rn

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:2b2180d9b6111aaa
- command:763e968ef6423838
- pattern:b6fc023dea20c323
- option:ffbdd2afa7e7bf7f
- command:3ac7150de5712660
- option:6baec486bb74e302
- param:f1029778f7c3c109: def2-TZVPP | SyntaxParameter | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
- pattern:72b3699ef1f2003a: ! cc-pvtz TightSCF Def2/JK PModel NoIter | SyntaxPattern | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: rohf
- matched: rohf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- environmentvariable:2b2180d9b6111aaa: ROHF

### Related alternatives

- command:763e968ef6423838: ! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO
- pattern:b6fc023dea20c323: ! ROHF def2-svp tightscf pmodel AUTOCI-CCSD
- option:ffbdd2afa7e7bf7f: ROHFOP
- option:6baec486bb74e302: def2-TZVPP/C

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:2b2180d9b6111aaa"
    },
    {
      "uid": "command:763e968ef6423838"
    },
    {
      "uid": "pattern:b6fc023dea20c323"
    },
    {
      "uid": "option:ffbdd2afa7e7bf7f"
    },
    {
      "uid": "command:3ac7150de5712660"
    },
    {
      "uid": "option:6baec486bb74e302"
    },
    {
      "uid": "param:f1029778f7c3c109",
      "name": "def2-TZVPP",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:72b3699ef1f2003a",
      "name": "! cc-pvtz TightSCF Def2/JK PModel NoIter",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.7 Guess_ Atomic Valence Active Space (AVAS) / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "rohf"
    ],
    "matched": [
      "rohf"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separa
...CONTENT_TRUNCATED...
ify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "environmentvariable:2b2180d9b6111aaa",
      "name": "ROHF",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0",
      "matched_literals": [
        "rohf"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "command:763e968ef6423838",
      "name": "! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b6fc023dea20c323",
      "name": "! ROHF def2-svp tightscf pmodel AUTOCI-CCSD",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.9 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:ffbdd2afa7e7bf7f",
      "name": "ROHFOP",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.1 Wavefunction Types_ RHF_RKS, UHF_UKS, ROKS and more / 3.1.1 ROHF Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:6baec486bb74e302",
      "name": "def2-TZVPP/C",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_102002_677e85be/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_102002_677e85be/answer.md
Question: ORCA %output block Print keys for charges: Mulliken (P_Mulliken), Loewdin (P_Loewdin), and Hirshfeld charges
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %output block Print keys for charges: Mulliken (P_Mulliken), Loewdin (P_Loewdin), and Hirshfeld charges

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
- [SyntaxOption] Print[ P_ReducedOrbPop_M ]: Print[ P_ReducedOrbPop_M ] 1 # Print reduced orb. Charges
- [SyntaxOption] Print[ P_AtPopMO_M ]: Print[ P_AtPopMO_M ] 1 # Print atomic charges in each MO
- [SyntaxOption] Print[ P_FragCharges_M ]: Print[ P_FragCharges_M] 1 # Print fragment charges
- [SyntaxOption] Print[ P_OrbCharges_M ]: Print[ P_OrbCharges_M ] 1 # Print orbital charges
- [SyntaxCommand] !MULLIKEN: The Mulliken population analysis can be invoked by the !MULLIKEN input keyword: ! MULLIKEN

## [SyntaxBlock] %output @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2
...CONTENT_TRUNCATED...
6_1_0
%output
Print[ P_Mulliken ] 1 # default = on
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

- source_count: 14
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
- command:69bfa240fc43b06d: LargePrint | SyntaxCommand | 2 Essential Calculation Elements / 2.4 Control of Output / 2.4.2 Simple Input Keywords / ORCA_manual_6_1_0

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
      "uid": "command:69bfa240fc43b06d",
      "name": "LargePrint",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.4 Control of Output / 2.4.2 Simple Input Keywords / ORCA_manual_6_1_0"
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


## output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_102015_e7cd3a59/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260910_181923_7d8c7de2/artifacts/evidence/kg_queries/20260910_102015_e7cd3a59/answer.md
Question: Hirshfeld atomic charges population analysis print option key in ORCA %output block
Answer excerpt:
# ORCA manual KG answer

## Question

Hirshfeld atomic charges population analysis print option key in ORCA %output block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Print @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
- Print(*D.Print*) ... - Print (*Goat.Print*)

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] %output @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
Using !LargePrint or %output Print[P_gCP] 2 end states the gCP level, the 4 parameters mentioned above, and the computed correction.

## [SyntaxOption] Print @ 2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.5 Options available in the %Symmetry input block / ORCA_manual_6_1_0
Print | Integer | 1 | Determines the output size for symmetry handling in general and point group detection in particular; 0 – No output during point group detection; 1 – Normal output; 2 – Detailed information; 3 – Debug print.

## [SyntaxOption] Print[<option>] @ 2 Essential Calculation Elements / 2.4 Control of Output / ORCA_manual_6_1_0
General control of the output is provided by the PrintLevel and Print[<option>] keywords in the %output block: Specifying Print after PrintLevel can be used to modify these defaults.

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

## [SyntaxPattern] %output / Print[ P_Mayer ] 1 / end @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.4 Mayer Population Analysis / ORCA_manual_6_1_0
%output
Print[ P_Mayer ] 1 # default = on
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- program:f7531e2d0ea27233
- block:b05923d18df30213
- option:f7531e2d0ea27233
- option:c1847fc19ecaa496
- example:92660d662218ad75
- pattern:413e28673a936b38
- block:28a3f687a7e58992: [OUTPUT] | SyntaxBlock | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0
- command:e49267fc4369ebb7: ! XYZFile | SyntaxCommand | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: output, print
- matched: output, print
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:b05923d18df30213: %output
- option:f7531e2d0ea27233: Print
- block:28a3f687a7e58992: [OUTPUT]
- option:c1847fc19ecaa496: Print[<option>]

Sources:
{
  "citations": [
    {
      "uid": "program:f7531e2d0ea27233"
    },
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "option:f7531e2d0ea27233"
    },
    {
      "uid": "option:c1847fc19ecaa496"
    },
    {
      "uid": "example:92660d662218ad75"
    },
    {
      "uid": "pattern:413e28673a936b38"
    },
    {
      "uid": "block:28a3f687a7e58992",
      "name": "[OUTPUT]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:e49267fc4369ebb7",
      "name": "! XYZFile",
      "kind": "SyntaxCommand",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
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
      "output",
      "print"
    ],
    "matched": [
      "output",
      "print"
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
      "uid": "option:f7531e2d0ea27233",
      "name": "Print",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.19 ORCA and Symmetry / 2.19.5 Options available in the %Symmetry input block / ORCA_manual_6_1_0",
      "matched_literals": [
        "print"
      ]
    },
    {
      "uid": "block:28a3f687a7e58992",
      "name": "[OUTPUT]",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.2 Surface Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:c1847fc19ecaa496",
      "name": "Print[<option>]",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.4 Control of Output / ORCA_manual_6_1_0"
    }
  ]
}

