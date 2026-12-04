## output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190242_e32165ab/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190242_e32165ab/answer.md
Question: DLPNO-CCSD(T) numerical frequency calculation and analytical frequencies with def2-TZVPP, and how to combine these
Answer excerpt:
# ORCA manual KG answer

## Question

DLPNO-CCSD(T) numerical frequency calculation and analytical frequencies with def2-TZVPP, and how to combine these

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Local Pair Natural Orbital Test @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
``` Local Pair Natural Orbital Test ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD TightSCF

## [SyntaxParameter] DLPNO-CCSD(T) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0
method is optional and can be either MP2 or DLPNO-CCSD(T), the latter being the default.

## [TemplateVariable] basis set pair @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
`def2-TZVPP def2-TZVPP/C` in the three usage lines.

## [SyntaxCommand] ! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [SyntaxPattern] ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED *xyz 0 1 @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.1 Closed shell LED / ORCA_manual_6_1_0
``` ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED *xyz 0 1 ... ```

## [SyntaxCommand] DLPNO-CCSD @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
The DLPNO-CCSD and DLPNO-CCSD(T) calculations are available for single-point calculations

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:7adc3bfac92c7097
- param:9b025cf382b02cb6
- templatevar:657ea1e63bd36130
- command:98ce6642fbcd0263
- pattern:bdc9e7912855b79d
- command:95c8b137f2d66129
- command:6592db1742f1bb2e: !CCSD(T) TZVPP | SyntaxCommand | 2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0
- pattern:1fd24c70bc60f967: Numerical gradient example input | SyntaxPattern | 2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: dlpnoccsdt, def2tzvpp
- matched: dlpnoccsdt, def2tzvpp
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:9b025cf382b02cb6: DLPNO-CCSD(T)
- templatevar:657ea1e63bd36130: basis set pair
- command:6592db1742f1bb2e: !CCSD(T) TZVPP
- pattern:7adc3bfac92c7097: Local Pair Natural Orbital Test

Sources:
{
  "citations": [
    {
      "uid": "pattern:7adc3bfac92c7097"
    },
    {
      "uid": "param:9b025cf382b02cb6"
    },
    {
      "uid": "templatevar:657ea1e63bd36130"
    },
    {
      "uid": "command:98ce6642fbcd0263"
    },
    {
      "uid": "pattern:bdc9e7912855b79d"
    },
    {
      "uid": "command:95c8b137f2d66129"
    },
    {
      "uid": "command:6592db1742f1bb2e",
      "name": "!CCSD(T) TZVPP",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1fd24c70bc60f967",
      "name": "Numerical gradient example input",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0"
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
      "dlpnoccsdt",
      "def2tzvpp"
    ],
    "matched": [
      "dlpnoccsdt",
      "def2tzvpp"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:9b025cf382b02cb6",
      "name": "DLPNO-CCSD(T)",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0",
      "matched_literals": [
        "dlpnoccsdt"
      ]
    },
    {
      "uid": "templatevar:657ea1e63bd36130",
      "name": "basis set pair",
      "kind": "TemplateVariable",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2tzvpp"
      ]
    },
    {
      "uid": "command:6592db1742f1bb2e",
      "name": "!CCSD(T) TZVPP",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7adc3bfac92c7097",
      "name": "Local Pair Natural Orbital Test",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190243_050d0011/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190243_050d0011/answer.md
Question: CPCM implicit water solvation (SMD) input block syntax and enthalpy/free energy printed output
Answer excerpt:
# ORCA manual KG answer

## Question

CPCM implicit water solvation (SMD) input block syntax and enthalpy/free energy printed output

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Concept] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

## [SyntaxOption] smd @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
smd true # turn on SMD

## [SyntaxCommand] !CPCM(ethanol) @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0
!CPCM(ethanol) STEOM-CCSD TightSCF def2-TZVP def2-TZVP/C def2/J

## [SyntaxCommand] !CPCM(water) @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
!CPCM(water)

## [SyntaxPattern] !CPCM(ethanol) STEOM-CCSD TightSCF def2-TZVP def2-TZVP/C def2/J %mdci Nroots 5 DoSolv true end @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0
```\n!CPCM(ethanol) STEOM-CCSD TightSCF def2-TZVP def2-TZVP/C def2/J\n%mdci\nNroots 5\nDoSolv true\nend\n```

## [EnvironmentVariable] SMD @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0
SMD

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:bac42d30d6424923
- option:3a096b9fe19fedd4
- command:d805c46a16e9c5dc
- command:e25658c37cbf8f65
- pattern:6d6704dc6312f211
- environmentvariable:3a096b9fe19fedd4
- param:2d8f6676ab0043e7: ethanol | SyntaxParameter | 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0
- block:9d8189dbe55d65d9: %cpcm | SyntaxBlock | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: cpcm, smd
- matched: smd, cpcm
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3a096b9fe19fedd4: smd
- concept:bac42d30d6424923: CPCM
- command:d805c46a16e9c5dc: !CPCM(ethanol)
- command:e25658c37cbf8f65: !CPCM(water)

Sources:
{
  "citations": [
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "option:3a096b9fe19fedd4"
    },
    {
      "uid": "command:d805c46a16e9c5dc"
    },
    {
      "uid": "command:e25658c37cbf8f65"
    },
    {
      "uid": "pattern:6d6704dc6312f211"
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4"
    },
    {
      "uid": "param:2d8f6676ab0043e7",
      "name": "ethanol",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9d8189dbe55d65d9",
      "name": "%cpcm",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "cpcm",
      "smd"
    ],
    "matched": [
      "smd",
      "cpcm"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3a096b9fe19fedd4",
      "name": "smd",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0",
      "matched_literals": [
        "smd"
      ]
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "command:d805c46a16e9c5dc",
      "name": "!CPCM(ethanol)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190312_26ea8786/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190312_26ea8786/answer.md
Question: can DLPNO-CCSD(T) single point energies be computed with CPCM implicit solvation, and does thermochemistry (freq) work with DLPNO-CCSD(T)
Answer excerpt:
# ORCA manual KG answer

## Question

can DLPNO-CCSD(T) single point energies be computed with CPCM implicit solvation, and does thermochemistry (freq) work with DLPNO-CCSD(T)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: cpcm. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] DNA duplex formation example: Let us now demonstrate multi-fragment ORCA/LED input files for the DNA duplex formation example (see Fig. 5.72) at both the DLPNO-CCSD(T) and HFLD levels.
- [SyntaxCommand] ! DLPNO-CCSD(T): ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C
- [SyntaxParameter] :: Prefix fragment labels (4), (5), and (6) with a ":" sign to designate them as ghost atoms.
- [SyntaxPattern] ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1: ``` ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1 H(1) ... ```
- [SyntaxCommand] ! VeryTightSCF CPCM(water) NormalPNO LED: ! VeryTightSCF CPCM(water) NormalPNO LED
- [SyntaxCommand] ! VeryTightSCF: ! VeryTightSCF CPCM(water) LoosePNO
- [SyntaxCommand] ! VeryTightSCF CPCM(water): ! VeryTightSCF CPCM(water)

## [SyntaxParameter] DLPNO-CCSD(T) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0
method is optional and can be
...CONTENT_TRUNCATED...
-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1 @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
``` ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1 H(1) ... ```

## [SyntaxCommand] ! VeryTightSCF CPCM(water) NormalPNO LED @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
! VeryTightSCF CPCM(water) NormalPNO LED

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- section:9a657d611180da8b
- param:9b025cf382b02cb6
- command:d805c46a16e9c5dc
- pattern:4e7a2834895693be
- pattern:62c5ae0f2743e53f
- command:236fe1a4b08bbc0c
- example:a951ffb223043310: Subsystem input without BSSE correction | ExampleTemplate | 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
- example:044aff713446151e: Subsystem input preparation when BSSE correction is not required | ExampleTemplate | 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dlpnoccsdt, cpcm
- matched: dlpnoccsdt
- missing: cpcm
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:9b025cf382b02cb6: DLPNO-CCSD(T)
- pattern:4e7a2834895693be: ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED
- section:9a657d611180da8b: Same-section syntax evidence
- command:236fe1a4b08bbc0c: ! VeryTightSCF CPCM(water) NormalPNO LED

Sources:
{
  "citations": [
    {
      "uid": "section:9a657d611180da8b"
    },
    {
      "uid": "param:9b025cf382b02cb6"
    },
    {
      "uid": "command:d805c46a16e9c5dc"
    },
    {
      "uid": "pattern:4e7a2834895693be"
    },
    {
      "uid": "pattern:62c5ae0f2743e53f"
    },
    {
      "uid": "command:236fe1a4b08bbc0c"
    },
    {
      "uid": "example:a951ffb223043310",
      "name": "Subsystem input without BSSE correction",
      "kind": "ExampleTemplate",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    },
    {
      "uid": "example:044aff713446151e",
      "name": "Subsystem input preparation when BSSE correction is not required",
      "kind": "ExampleTemplate",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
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
      "dlpnoccsdt",
      "cpcm"
    ],
    "matched": [
      "dlpnoccsdt"
    ],
    "missing": [
      "cpcm"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:9b025cf382b02cb6",
      "name": "DLPNO-CCSD(T)",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0",
      "matched_literals": [
        "dlpnoccsdt"
      ]
    },
    {
      "uid": "pattern:4e7a2834895693be",
      "name": "! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:9a657d611180da8b",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:236fe1a4b08bbc0c",
      "name": "! VeryTightSCF CPCM(water) NormalPNO LED",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190314_82e14d94/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_190314_82e14d94/answer.md
Question: SMD true option and solvation free energy printed in output, and standard state correction for 1 mol/L
Answer excerpt:
# ORCA manual KG answer

## Question

SMD true option and solvation free energy printed in output, and standard state correction for 1 mol/L

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: moll, true. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Free energy of solvation (dGsolv) @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0
Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute solvation free energies with SMD: If one is interested in the calculation of free energies of solvation using the SMD model... a concentration term equal to 1.89 kcal/mol has to be added
- [SyntaxOption] smd: smd true # turn on SMD
- [SyntaxOption] SMD18: It is requested via the SMD18 tag in the simple input: `! SMD(solvent) SMD18`
- [SyntaxOption] SMDsolvent: SMDsolvent "solvent" # specify the name of solvent from the list
- [SyntaxOption] soln25: soln25 | # index of refraction at optical frequencies at 298 K
- [SyntaxOption] soln: soln | # index of refraction at optical frequencies at 293 K
- [TemplateVariable] SMD18: SMD18 true # default = false
- [SyntaxPattern] ! SMD(solvent): The SMD solvation model is invoked in the input file via `! SMD(solvent)`

## [SyntaxOption] smd @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
smd true # turn on SMD

## [SyntaxPattern] SMD CDS free energy correction energy @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
SMD CDS free energy correction energy : 1.44927 Kcal/mol

## [SyntaxPattern] ! SMD(solvent) @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
The SMD solvation model is invoked in the input file via `! SMD(solvent)`

## [SyntaxParameter] "solvent" @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
SMDsolvent "solvent" # specify the name of solvent from the list

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 4
- item_count: 8
- evidence_path_count: 4
- section_group_count: 2

## Citations

- concept:b338a0159bd23765
- section:8341ff1aed5c26ca
- option:3a096b9fe19fedd4
- pattern:fcae1858be5899c0
- pattern:408c03e31336bfdf
- param:a98c0b0c9f4b8fe2
- pattern:9785e38eb56ebb98: Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol | SyntaxPattern | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0
- pattern:54dd1e8bbe50714d: SOLVATION DATA | SyntaxPattern | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: smd, moll, true
- matched: smd
- missing: moll, true
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3a096b9fe19fedd4: smd
- pattern:9785e38eb56ebb98: Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol
- pattern:fcae1858be5899c0: SMD CDS free energy correction energy
- section:8341ff1aed5c26ca: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:b338a0159bd23765"
    },
    {
      "uid": "section:8341ff1aed5c26ca"
    },
    {
      "uid": "option:3a096b9fe19fedd4"
    },
    {
      "uid": "pattern:fcae1858be5899c0"
    },
    {
      "uid": "pattern:408c03e31336bfdf"
    },
    {
      "uid": "param:a98c0b0c9f4b8fe2"
    },
    {
      "uid": "pattern:9785e38eb56ebb98",
      "name": "Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:54dd1e8bbe50714d",
      "name": "SOLVATION DATA",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 4,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 2
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "smd",
      "moll",
      "true"
    ],
    "matched": [
      "smd"
    ],
    "missing": [
      "moll",
      "true"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3a096b9fe19fedd4",
      "name": "smd",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0",
      "matched_literals": [
        "smd"
      ]
    },
    {
      "uid": "pattern:9785e38eb56ebb98",
      "name": "Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.6 OpenCOSMO-RS / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:fcae1858be5899c0",
      "name": "SMD CDS free energy correction energy",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:8341ff1aed5c26ca",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_191010_0afebf06/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_030215_c9af1dca/artifacts/evidence/kg_queries/20260910_191010_0afebf06/answer.md
Question: SMD true with CPCM simple keyword how to specify solvent name SMDsolvent vs CPCM(water) conflict
Answer excerpt:
# ORCA manual KG answer

## Question

SMD true with CPCM simple keyword how to specify solvent name SMDsolvent vs CPCM(water) conflict

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## SMD: [WorkflowStep] Invoke SMD via simple input @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
The SMD solvation model is invoked in the input file via ! SMD(solvent)

No direct graph match was found for: CPCM, SMDsolvent

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflow:16498935138ee835
- command:e25658c37cbf8f65: !CPCM(water) | SyntaxCommand | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- concept:bac42d30d6424923: CPCM | Concept | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
- command:d805c46a16e9c5dc: !CPCM(ethanol) | SyntaxCommand | 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0
- option:aa3b2d42036955c0: SMDsolvent | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
- section:1b712c853a293802: Same-section syntax evidence | Section | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- command:cce74249e9a9b437: !CPCM(solvent) | SyntaxCommand | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
- block:bc3cf07a8708c638: %mdci | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: smd, cpcm, smdsolvent, cpcmwater, simple
- matched: cpcmwater, cpcm, smd
- missing: smdsolvent, simple
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:e25658c37cbf8f65: !CPCM(water)
- concept:bac42d30d6424923: CPCM
- command:d805c46a16e9c5dc: !CPCM(ethanol)
- workflow:16498935138ee835: Invoke SMD via simple input

Sources:
{
  "citations": [
    {
      "uid": "workflow:16498935138ee835"
    },
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:d805c46a16e9c5dc",
      "name": "!CPCM(ethanol)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:aa3b2d42036955c0",
      "name": "SMDsolvent",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1b712c853a293802",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:cce74249e9a9b437",
      "name": "!CPCM(solvent)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and P
...CONTENT_TRUNCATED...
"missing": [
      "smdsolvent",
      "simple"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcmwater"
      ]
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "command:d805c46a16e9c5dc",
      "name": "!CPCM(ethanol)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0",
      "matched_literals": [
        "smd",
        "cpcm"
      ]
    },
    {
      "uid": "workflow:16498935138ee835",
      "name": "Invoke SMD via simple input",
      "kind": "WorkflowStep",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0"
    }
  ]
}

