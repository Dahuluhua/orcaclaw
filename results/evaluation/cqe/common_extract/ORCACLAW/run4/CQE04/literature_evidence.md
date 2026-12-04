## output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164628_1fba43a9/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164628_1fba43a9/answer.md
Question: How to request Mulliken, Löwdin, and Hirshfeld population analyses in ORCA? Which %output / method blocks enable Hirshfeld charges, and is Hirshfeld population analysis available in ORCA 6?
Answer excerpt:
# ORCA manual KG answer

## Question

How to request Mulliken, Löwdin, and Hirshfeld population analyses in ORCA? Which %output / method blocks enable Hirshfeld charges, and is Hirshfeld population analysis available in ORCA 6?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] %output @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
Using !LargePrint or %output Print[P_gCP] 2 end states the gCP level, the 4 parameters mentioned above, and the computed correction.

## [SyntaxOption] method @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
``` %method
method HF
END ```

## [SyntaxPattern] Name: Ph Method: AA_SideChains_FG @ 2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0
Output block: `Name: Ph Method: AA_SideChains_FG`.

## [SyntaxPattern] Name: CH2 Method: AA_SideChains_FG @ 2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0
Output block: `Name: CH2 Method: AA_SideChains_FG`.

## [SyntaxPattern] %method METHOD INDO_1 end @ 3 Model Chemistries / 3.6 Semiempirical Methods / 3.6.1 Neglect of Differential Overlap_ CNDO, INDO, NDDO / ORCA_manual_6_1_0
Or by directly invoking the respective parameterization as METHOD  
%method METHOD INDO\_1 end

## [SyntaxPattern] %method METHOD INDO VERSION INDO_1 end @ 3 Model Chemistries / 3.6 Semiempirical Methods / 3.6.1 Neglect of Differential Overlap_ CNDO, INDO, NDDO / ORCA_manual_6_1_0
%method
METHOD INDO
VERSION INDO_1
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- block:b05923d18df30213
- option:ea9f6aca279138c5
- pattern:c76c64be8b179c6e
- pattern:f588ce788e7a3f27
- pattern:7c2feb82cea5f571
- pattern:1fe948c6a441aab8
- pattern:413e28673a936b38: %output / Print[ P_Mayer ] 1 / end | SyntaxPattern | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.4 Mayer Population Analysis / ORCA_manual_6_1_0
- example:92660d662218ad75: %output print options for UHF natural orbital population analysis | ExampleTemplate | 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / 5.1.11 Population Analysis of UNOs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: output, method
- matched: method, output
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:ea9f6aca279138c5: method
- block:b05923d18df30213: %output
- pattern:c76c64be8b179c6e: Name: Ph Method: AA_SideChains_FG
- pattern:f588ce788e7a3f27: Name: CH2 Method: AA_SideChains_FG

Sources:
{
  "citations": [
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "option:ea9f6aca279138c5"
    },
    {
      "uid": "pattern:c76c64be8b179c6e"
    },
    {
      "uid": "pattern:f588ce788e7a3f27"
    },
    {
      "uid": "pattern:7c2feb82cea5f571"
    },
    {
      "uid": "pattern:1fe948c6a441aab8"
    },
    {
      "uid": "pattern:413e28673a936b38",
      "name": "%output / Print[ P_Mayer ] 1 / end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.4 Mayer Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "example:92660d662218ad75",
      "name": "%output print options for UHF natural orbital population analysis",
      "kind": "ExampleTemplate",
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
      "method"
    ],
    "matched": [
      "method",
      "output"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:ea9f6aca279138c5",
      "name": "method",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "method"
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
      "uid": "pattern:c76c64be8b179c6e",
      "name": "Name: Ph Method: AA_SideChains_FG",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f588ce788e7a3f27",
      "name": "Name: CH2 Method: AA_SideChains_FG",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164637_f1d01275/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164637_f1d01275/answer.md
Question: Which ORCA keywords print Mulliken population analysis, Löwdin population analysis, and Hirshfeld population analysis / charges? Specifically what is the input syntax (%output or simple keywords) for Hirshfeld charges and Löwdin charges with their condensed atomic populations?
Answer excerpt:
# ORCA manual KG answer

## Question

Which ORCA keywords print Mulliken population analysis, Löwdin population analysis, and Hirshfeld population analysis / charges? Specifically what is the input syntax (%output or simple keywords) for Hirshfeld charges and Löwdin charges with their condensed atomic populations?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] simple model @ 5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / 5.16.1 General Description of the Program / ORCA_manual_6_1_0
The current implementation features so called "simple" ... models.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.1 orca__mapspc / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] X-ray absorption advanced analysis: Use Case: X-ray absorption (e.g., transition metal K-edges) where one needs to do complex/advanced analysis.

## [SyntaxBlock] %output @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.2 Geometrical Counterpoise Correction (gCP) / ORCA_manual_6_1_0
Using !LargePrint or %output Print[P_gCP] 2 end states the gCP level, the 4 parameters mentioned above, and the computed correction.

## [SyntaxCommand] !PrintBasis @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
a built-in b
...CONTENT_TRUNCATED...
RCA_manual_6_1_0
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

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a2d49344a3456e56
- section:7ae4627e2739e630
- block:b05923d18df30213
- command:c29c916407fe2052
- param:aa3e3afa23380fd3
- example:92660d662218ad75
- command:539db1c6411a4662: orca_exportbasis | SyntaxCommand | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
- pattern:1b4a1e020bbcb20d: ORCA basis-set export/import note | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.9 Reading Basis Sets from a File / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: output, simple
- matched: output, simple
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:b05923d18df30213: %output
- concept:a2d49344a3456e56: simple model
- command:c29c916407fe2052: !PrintBasis
- param:aa3e3afa23380fd3: Output-file

Sources:
{
  "citations": [
    {
      "uid": "concept:a2d49344a3456e56"
    },
    {
      "uid": "section:7ae4627e2739e630"
    },
    {
      "uid": "block:b05923d18df30213"
    },
    {
      "uid": "command:c29c916407fe2052"
    },
    {
      "uid": "param:aa3e3afa23380fd3"
    },
    {
      "uid": "example:92660d662218ad75"
    },
    {
      "uid": "command:539db1c6411a4662",
      "name": "orca_exportbasis",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1b4a1e020bbcb20d",
      "name": "ORCA basis-set export/import note",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.9 Reading Basis Sets from a File / ORCA_manual_6_1_0"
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
      "simple"
    ],
    "matched": [
      "output",
      "simple"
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
      "uid": "concept:a2d49344a3456e56",
      "name": "simple model",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / 5.16.1 General Description of the Program / ORCA_manual_6_1_0",
      "matched_literals": [
        "simple"
      ]
    },
    {
      "uid": "command:c29c916407fe2052",
      "name": "!PrintBasis",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:aa3e3afa23380fd3",
      "name": "Output-file",
      "kind": "SyntaxParameter",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.1 orca__mapspc / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164651_eef84da7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164651_eef84da7/answer.md
Question: Hirshfeld population analysis charges atoms
Answer excerpt:
# ORCA manual KG answer

## Question

Hirshfeld population analysis charges atoms

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Concept] Hirshfeld population analysis @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: Hirshfeld population analysis -[PARENT_OF]-> 5.1 Population Analysis (Concept) [bridge] ; 5.1 Population Analysis -[ASSOCIATED_WITH]-> 5.1.5 Natural Population Analysis (Concept) [bridge] | A population analysis method in the atoms in molecules (AIM) family used to partition electron density and compute Hirshfeld charges. | path: Hirshfeld population analysis -[PARENT_OF]-> 5.1 Population Analysis... | adaptive: expanded_to_second_hop | same section: !HIRSHFELD (SyntaxCommand); 5.1.6 Hirshfeld Population Analysis (Concept) | excerpt: The partitioning method by Hirshfeld is one of the most used approaches in the so-called atoms in molecules (AIM) methods.[578] In this case, the AIM density...
[Concept] Hirshfeld population analysis @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0 | template=content_local_enrichment | path: Hirshfeld population analysis -[ALIAS_OF]-> 5.1.6 Hirshfeld Population Analysis (Concept) | A population analysis method in the atoms in molecules (AIM) family used to partition electron density and compute Hirshfeld charges. | path: Hirshfeld population analysis -[ALIAS_OF]-> 5.1.6 Hirshfeld Population... | adaptive: fallback_same_section_support | same section: !HIRSHFELD (SyntaxCommand); 5.1.6 Hirshfeld Population Analysis (Concept) | excerpt: The partitioning method by Hirshfeld is one of the most used approaches in the so-called atoms in molecules (AIM) methods.[578] In this case, the AIM density...
[SyntaxCommand] !HIRSHFELD @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Popula
...CONTENT_TRUNCATED...
hfeld Population Analysis / ORCA_manual_6_1_0 | template=generic_content | path: !HIRSHFELD -[HAS_VARIABLE]-> Enable Hirshfeld population analysis in ORCA input (ExampleTemplate) ; Enable Hirshfeld population analysis in ORCA input -[SUITABLE_FOR]-> Request population analysis output (UseCase) [bridge] | Input keyword that invokes Hirshfeld population analysis. | path: !HIRSHFELD -[HAS_VARIABLE]-> Enable Hirshfeld population analysis in ORCA input (ExampleTemplate) ; Enable Hirshfeld population analysis in ORCA input... | adaptive: expanded_to_second_hop | same section: Hirshfeld population analysis (Concept); 5.1.6 Hirshfeld Population Analysis (Concept) | excerpt: The partitioning method by Hirshfeld is one of the most used approaches in the so-called atoms in molecules (AIM) methods.[578] In this case, the AIM density...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:531eb49c59967e15
- command:c6f5a1194c576988
- concept:b0f7473af5aed2be: 5.1.6 Hirshfeld Population Analysis | Concept | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
- templatevar:161c16003936bec4: HIRSHFELD | TemplateVariable | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
- concept:46b31684ad82bd5d: 5.1 Population Analysis | Concept | 5 Spectroscopy and Properties / 5.1 Population Analysis / ORCA_manual_6_1_0
- example:6abb0b1c47831fa0: Enable Hirshfeld population analysis in ORCA input | ExampleTemplate | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
- concept:2776dc05d58203df: Minimal Basis Iterative Stockholder (MBIS) method | Concept | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.7 MBIS Charges / ORCA_manual_6_1_0
- concept:648a1f8df6660f90: COSMO VDW radii | Concept | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.8 CHELPG Charges / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "concept:531eb49c59967e15"
    },
    {
      "uid": "command:c6f5a1194c576988"
    },
    {
      "uid": "concept:b0f7473af5aed2be",
      "name": "5.1.6 Hirshfeld Population Analysis",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:161c16003936bec4",
      "name": "HIRSHFELD",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:46b31684ad82bd5d",
      "name": "5.1 Population Analysis",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "example:6abb0b1c47831fa0",
      "name": "Enable Hirshfeld population analysis in ORCA input",
      "kind": "ExampleTemplate",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:2776dc05d58203df",
      "name": "Minimal Basis Iterative Stockholder (MBIS) method",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.7 MBIS Charges / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:648a1f8df6660f90",
      "name": "COSMO VDW radii",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.8 CHELPG Charges / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164700_ef7e779b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_toluene_20260911_004612_f9316665/artifacts/evidence/kg_queries/20260910_164700_ef7e779b/answer.md
Question: Enable Hirshfeld population analysis in ORCA input example template !HIRSHFELD
Answer excerpt:
# ORCA manual KG answer

## Question

Enable Hirshfeld population analysis in ORCA input example template !HIRSHFELD

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxCommand] !HIRSHFELD @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword.
! HIRSHFELD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Request Hirshfeld charges in an ORCA calculation: The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword. It can further be requested via the Print[ P_Hirshfeld ] 1 keyword in the %output block
- [SyntaxOption] Print[ P_Hirshfeld ]: Print[ P_Hirshfeld ] 1 # default = off
- [SyntaxCommand] !HIRSHFELD: The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword.
! HIRSHFELD
- [TemplateVariable] HIRSHFELD: !HF cc-pVDZ TightSCF HIRSHFELD
- [SyntaxPattern] %output / Print[ P_Hirshfeld ] 1 / end: ```
%output
Print[ P_Hirshfeld ] 1 # default = off
end
```
- [SyntaxPattern] ATOM CHARGE SPIN: ```
ATOM CHARGE SPIN
0 O -0.333756 0.000000
1 H 0.166879 0.000000
2 H 0.166879 0.000000
TOTAL 0.000003 0.000000
```
- [SyntaxPattern] HIRSHFELD ANALYSIS: ```
------------------
HIRSHFELD ANALYSIS
------------------
```

## [SyntaxPattern] %output / Print[ P_Hirshfeld ] 1 / end @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
```
%output
Print[ P_Hirshfeld ] 1 # default = off
end
```

## [SyntaxPattern] !HF cc-pVDZ TightSCF HIRSHFELD @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
```
!HF cc-pVDZ TightSCF HIRSHFELD
```

## [TemplateVariable] HIRSHFELD @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
!HF cc-pVDZ TightSCF HIRSHFELD

## [SyntaxPattern] HIRSHFELD ANALYSIS @ 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
```
------------------
HIRSHFELD ANALYSIS
------------------
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- command:c6f5a1194c576988
- section:b453e0f050baf33a
- pattern:b6d082fb00ba4156
- pattern:02cee40dc729ad91
- templatevar:161c16003936bec4
- pattern:bcec01dcb9f1aa20
- example:6abb0b1c47831fa0: Enable Hirshfeld population analysis in ORCA input | ExampleTemplate | 5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0
- templatevar:d16fb36f0911f878: xyz | TemplateVariable | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: hirshfeld
- matched: hirshfeld
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- command:c6f5a1194c576988: !HIRSHFELD

### Related alternatives

- example:6abb0b1c47831fa0: Enable Hirshfeld population analysis in ORCA input
- section:b453e0f050baf33a: Same-section syntax evidence
- templatevar:161c16003936bec4: HIRSHFELD
- templatevar:d16fb36f0911f878: xyz

Sources:
{
  "citations": [
    {
      "uid": "command:c6f5a1194c576988"
    },
    {
      "uid": "section:b453e0f050baf33a"
    },
    {
      "uid": "pattern:b6d082fb00ba4156"
    },
    {
      "uid": "pattern:02cee40dc729ad91"
    },
    {
      "uid": "templatevar:161c16003936bec4"
    },
    {
      "uid": "pattern:bcec01dcb9f1aa20"
    },
    {
      "uid": "example:6abb0b1c47831fa0",
      "name": "Enable Hirshfeld population analysis in ORCA input",
      "kind": "ExampleTemplate",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:d16fb36f0911f878",
      "name": "xyz",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "hirshfeld"
    ],
    "matched": [
      "hirshfeld"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "command:c6f5a1194c576988",
      "name": "!HIRSHFELD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "hirshfeld"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "example:6abb0b1c47831fa0",
      "name": "Enable Hirshfeld population analysis in ORCA input",
      "kind": "ExampleTemplate",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:b453e0f050baf33a",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:161c16003936bec4",
      "name": "HIRSHFELD",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.1 Population Analysis / 5.1.6 Hirshfeld Population Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:d16fb36f0911f878",
      "name": "xyz",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    }
  ]
}

