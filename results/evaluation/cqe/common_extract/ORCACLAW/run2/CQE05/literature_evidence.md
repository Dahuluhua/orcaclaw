## output/candidate_run_acetic_acid_20260910_203508_54b7f103/artifacts/evidence/kg_queries/20260910_123546_f8d98c05/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260910_203508_54b7f103/artifacts/evidence/kg_queries/20260910_123546_f8d98c05/answer.md
Question: DLPNO-CCSD(T) single point energy with def2-TZVPP basis, and def2/J RIJCOSX auxiliary basis, plus CPCM water implicit solvation. What is the exact ORCA 6.0 input syntax? Can DLPNO-CCSD(T) be combined with CPCM solvent?
Answer excerpt:
# ORCA manual KG answer

## Question

DLPNO-CCSD(T) single point energy with def2-TZVPP basis, and def2/J RIJCOSX auxiliary basis, plus CPCM water implicit solvation. What is the exact ORCA 6.0 input syntax? Can DLPNO-CCSD(T) be combined with CPCM solvent?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: rijcosx, cpcm. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] DLPNO-CCSD(T) @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.1 Closed shell LED / ORCA_manual_6_1_0
LED decomposes separately the reference (Hartree-Fock) and correlation parts of the DLPNO-CCSD(T) energy.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] DNA duplex formation example: Let us now demonstrate multi-fragment ORCA/LED input files for the DNA duplex formation example (see Fig. 5.72) at both the DLPNO-CCSD(T) and HFLD levels.
- [SyntaxCommand] ! DLPNO-CCSD(T): ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C
- [SyntaxParameter] :: Prefix fragment labels (4), (5), and (6) with a ":" sign to designate them as ghost atoms.
- [SyntaxPattern] ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1: ``` ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1 H(1) ... ```
...CONTENT_TRUNCATED...
X DefGrid3 def2/J def2-TZVP/C

## [TemplateVariable] basis set pair @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
`def2-TZVPP def2-TZVPP/C` in the three usage lines.

## [SyntaxOption] def2/J @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0
Split-RI-J using the def2/J auxiliary basis is the default for non-hybrid DFT. RIJCOSX using the def2/J auxiliary basis is the default for hybrid DFT.

## [SyntaxCommand] !RIJCOSX @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / 2.8.4 RIJCOSX / ORCA_manual_6_1_0
The RIJCOSX approximation can be invoked by the !RIJCOSX keyword:

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- program:9b025cf382b02cb6
- section:9a657d611180da8b
- command:8a2618679b15aac8
- templatevar:657ea1e63bd36130
- option:e745466301ea0ab4
- command:3c6b93b685f76706
- command:017c12e11839241c: ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C | SyntaxCommand | 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
- usecase:76cff8d18960b84a: Run a DLPNO-CCSD(T) LED calculation | UseCase | 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.1 Closed shell LED / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dlpnoccsdt, def2tzvpp, def2j, rijcosx, cpcm
- matched: dlpnoccsdt, def2j, def2tzvpp
- missing: rijcosx, cpcm
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:8a2618679b15aac8: ! DLPNO-CCSD(T)
- option:e745466301ea0ab4: def2/J
- templatevar:657ea1e63bd36130: basis set pair
- command:017c12e11839241c: ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C

Sources:
{
  "citations": [
    {
      "uid": "program:9b025cf382b02cb6"
    },
    {
      "uid": "section:9a657d611180da8b"
    },
    {
      "uid": "command:8a2618679b15aac8"
    },
    {
      "uid": "templatevar:657ea1e63bd36130"
    },
    {
      "uid": "option:e745466301ea0ab4"
    },
    {
      "uid": "command:3c6b93b685f76706"
    },
    {
      "uid": "command:017c12e11839241c",
      "name": "! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:76cff8d18960b84a",
      "name": "Run a DLPNO-CCSD(T) LED calculation",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.1 Closed shell LED / ORCA_manual_6_1_0"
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
      "dlpnoccsdt",
      "def2tzvpp",
      "def2j",
      "rijcosx",
      "cpcm"
    ],
    "matched": [
      "dlpnoccsdt",
      "def2j",
      "def2tzvpp"
    ],
    "missing": [
      "rijcosx",
      "cpcm"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:8a2618679b15aac8",
      "name": "! DLPNO-CCSD(T)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0",
      "matched_literals": [
        "dlpnoccsdt"
      ]
    },
    {
      "uid": "option:e745466301ea0ab4",
      "name": "def2/J",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2j"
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
      "uid": "command:017c12e11839241c",
      "name": "! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0"
    }
  ]
}

