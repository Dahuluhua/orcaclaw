## output/candidate_run_acetic_acid_20260910_182618_ad074cb9/artifacts/evidence/kg_queries/20260910_102717_52e8255d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260910_182618_ad074cb9/artifacts/evidence/kg_queries/20260910_102717_52e8255d/answer.md
Question: DLPNO-CCSD(T) with CPCM implicit solvent in ORCA 6.0: how to specify, and can DLPNO-CCSD(T) compute solvation free energies and analytic frequencies?
Answer excerpt:
# ORCA manual KG answer

## Question

DLPNO-CCSD(T) with CPCM implicit solvent in ORCA 6.0: how to specify, and can DLPNO-CCSD(T) compute solvation free energies and analytic frequencies?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: cpcm. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.9 Fragment-Pairwise Local Energy Decomposition / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For simplicity, the previous sections focused on LED analysis of DLPNO-CCSD(T) interaction en...: For simplicity, the previous sections focused on LED analysis of DLPNO-CCSD(T) interaction en...
- [SyntaxCommand] ! VeryTightSCF CPCM(water) NormalPNO LED: ! VeryTightSCF CPCM(water) NormalPNO LED
- [SyntaxParameter] :: Prefix fragment labels (4), (5), and (6) with a ":" sign to designate them as ghost atoms.
- [SyntaxCommand] ! VeryTightSCF CPCM(water): ! VeryTightSCF CPCM(water)
- [SyntaxPattern] ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1: ``` ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C ! VeryTightSCF CPCM(water) NormalPNO LED %mdci TCutPairs 1e-5 end *xyz 0 1 H(1) ... ```
- [SyntaxCommand] ! DLPNO-CCSD(T): ! DLPNO-CCSD(T) def2-TZVP(-f) RIJCOSX DefGrid3 def2/J def2-TZVP/C
- [SyntaxCommand] ! VeryTightSCF: ! VeryTightSCF CPCM(water) LoosePNO

## [SyntaxParameter] DLPNO-CCSD(T) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0
method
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

