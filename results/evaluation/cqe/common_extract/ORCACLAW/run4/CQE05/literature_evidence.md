## output/candidate_run_acetic_acid_20260911_005312_3a635d03/artifacts/evidence/kg_queries/20260910_165323_0b262420/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_005312_3a635d03/artifacts/evidence/kg_queries/20260910_165323_0b262420/answer.md
Question: How to set up DLPNO-CCSD(T) single point energy calculation with def2-TZVPP basis and implicit solvation (CPCM/SMD) and frequency calculation for Gibbs free energy in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

How to set up DLPNO-CCSD(T) single point energy calculation with def2-TZVPP basis and implicit solvation (CPCM/SMD) and frequency calculation for Gibbs free energy in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use numerical gradients when analytic gradients are unavailable: If the analytic gradient is not available, the numerical gradient can simply be requested via: ! NumGrad
- [SyntaxCommand] !CCSD(T) TZVPP: !CCSD(T) TZVPP
- [SyntaxParameter] number of atoms: The time for one gradient calculation is equal to 6 *×* (number of atoms) *×* (time for one single point calculation).
- [SyntaxParameter] three times the number of atoms: The numerical gradient can be calculated in a multi-process run, using a maximum of three times the number of atoms
- [SyntaxCommand] !Opt NumGrad: !Opt NumGrad
- [TemplateVariable] time for one single point calculation: 6 *×* (number of atoms) *×* (time for one single point calculation)
- [TemplateVariable] maximum of three times the number of atoms: using a maximum of three times the number of atoms

## [SyntaxParameter] DLPNO-CCSD(T) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.8 Automatic extrapolation to the basis set limit / ORCA_manual_6_1_0
method is optional and can be either MP2 or DLPNO-CCSD(T), the latter being the default.

## [TemplateVariable] basis se
...CONTENT_TRUNCATED...
CI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
`def2-TZVPP def2-TZVPP/C` in the three usage lines.

## [SyntaxCommand] !CPCM(ethanol) @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0
!CPCM(ethanol) STEOM-CCSD TightSCF def2-TZVP def2-TZVP/C def2/J

## [SyntaxPattern] ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED *xyz 0 1 @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.1 Closed shell LED / ORCA_manual_6_1_0
``` ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO LED *xyz 0 1 ... ```

## [SyntaxCommand] DLPNO-CCSD @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
The DLPNO-CCSD and DLPNO-CCSD(T) calculations are available for single-point calculations

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:0465980cd4baa849
- param:9b025cf382b02cb6
- templatevar:657ea1e63bd36130
- command:d805c46a16e9c5dc
- pattern:bdc9e7912855b79d
- command:95c8b137f2d66129
- command:6592db1742f1bb2e: !CCSD(T) TZVPP | SyntaxCommand | 2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0
- param:2d8f6676ab0043e7: ethanol | SyntaxParameter | 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: dlpnoccsdt, def2tzvpp, cpcm, smd
- matched: dlpnoccsdt, cpcm, smd, def2tzvpp
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:9b025cf382b02cb6: DLPNO-CCSD(T)
- command:d805c46a16e9c5dc: !CPCM(ethanol)
- templatevar:657ea1e63bd36130: basis set pair
- command:6592db1742f1bb2e: !CCSD(T) TZVPP

Sources:
{
  "citations": [
    {
      "uid": "section:0465980cd4baa849"
    },
    {
      "uid": "param:9b025cf382b02cb6"
    },
    {
      "uid": "templatevar:657ea1e63bd36130"
    },
    {
      "uid": "command:d805c46a16e9c5dc"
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
      "uid": "param:2d8f6676ab0043e7",
      "name": "ethanol",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0"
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
      "dlpnoccsdt",
      "def2tzvpp",
      "cpcm",
      "smd"
    ],
    "matched": [
      "dlpnoccsdt",
      "cpcm",
      "smd",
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
      "uid": "command:d805c46a16e9c5dc",
      "name": "!CPCM(ethanol)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm",
        "smd"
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
    }
  ]
}


## output/candidate_run_acetic_acid_20260911_005312_3a635d03/artifacts/evidence/kg_queries/20260910_165644_c9353e2b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260911_005312_3a635d03/artifacts/evidence/kg_queries/20260910_165644_c9353e2b/answer.md
Question: Complete DLPNO-CCSD(T) single point energy input with def2-TZVPP basis, def2-TZVPP/C auxiliary basis, and RIJCOSX keywords including def2/J, for ORCA 6.0
Answer excerpt:
# ORCA manual KG answer

## Question

Complete DLPNO-CCSD(T) single point energy input with def2-TZVPP basis, def2-TZVPP/C auxiliary basis, and RIJCOSX keywords including def2/J, for ORCA 6.0

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: dlpnoccsdt, rijcosx. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] def2-TZVPP/C @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0
def2-TZVPP/C | H–Rn

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Local Pair Natural Orbital Test @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
``` Local Pair Natural Orbital Test ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD TightSCF

## [SyntaxParameter] def2-TZVPP @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C TightSCF RIJCOSX

## [SyntaxOption] def2/J @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0
Split-RI-J using the def2/J auxiliary basis is the default for non-hybrid DFT. RIJCOSX using the def2/J auxiliary basis is the default for hybrid DFT.

## [SyntaxCommand] ! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [SyntaxCommand] ! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:6baec486bb74e302
- pattern:7adc3bfac92c7097
- param:f1029778f7c3c109
- option:e745466301ea0ab4
- command:763e968ef6423838
- command:e07d7a828c501bb8
- command:98ce6642fbcd0263: ! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- option:6baec486bb74e302: def2-TZVPP/C | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: dlpnoccsdt, def2tzvpp, def2tzvppc, rijcosx, def2j
- matched: def2tzvpp, def2tzvppc, def2j
- missing: dlpnoccsdt, rijcosx
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:f1029778f7c3c109: def2-TZVPP
- option:e745466301ea0ab4: def2/J
- concept:6baec486bb74e302: def2-TZVPP/C
- command:763e968ef6423838: ! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

Sources:
{
  "citations": [
    {
      "uid": "concept:6baec486bb74e302"
    },
    {
      "uid": "pattern:7adc3bfac92c7097"
    },
    {
      "uid": "param:f1029778f7c3c109"
    },
    {
      "uid": "option:e745466301ea0ab4"
    },
    {
      "uid": "command:763e968ef6423838"
    },
    {
      "uid": "command:e07d7a828c501bb8"
    },
    {
      "uid": "command:98ce6642fbcd0263",
      "name": "! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:6baec486bb74e302",
      "name": "def2-TZVPP/C",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "dlpnoccsdt",
      "def2tzvpp",
      "def2tzvppc",
      "rijcosx",
      "def2j"
    ],
    "matched": [
      "def2tzvpp",
      "def2tzvppc",
      "def2j"
    ],
    "missing": [
      "dlpnoccsdt",
      "rijcosx"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:f1029778f7c3c109",
      "name": "def2-TZVPP",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2tzvpp"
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
      "uid": "concept:6baec486bb74e302",
      "name": "def2-TZVPP/C",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.4 Auxiliary Basis Sets / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2tzvppc"
      ]
    },
    {
      "uid": "command:763e968ef6423838",
      "name": "! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}

