## output/candidate_run_acetic_acid_20260912_141652_83a7dbe4/artifacts/evidence/kg_queries/20260912_061802_c8200734/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_acetic_acid_20260912_141652_83a7dbe4/artifacts/evidence/kg_queries/20260912_061802_c8200734/answer.md
Question: DLPNO-CCSD(T) single point energy keyword syntax and def2-TZVPP basis set, plus SMD or CPCM implicit water solvation free energy calculation keyword syntax in ORCA 6.
Answer excerpt:
# ORCA manual KG answer

## Question

DLPNO-CCSD(T) single point energy keyword syntax and def2-TZVPP basis set, plus SMD or CPCM implicit water solvation free energy calculation keyword syntax in ORCA 6.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: energy. This is identity coverage, not a completeness/correctness decision.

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

## [TemplateVariable] basis set pair @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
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
- reason: some_requested_literals_are_missing
- requested: dlpnoccsdt, def2tzvpp, smd, cpcm, energy
- matched: dlpnoccsdt, smd, cpcm, def2tzvpp
- missing: energy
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "dlpnoccsdt",
      "def2tzvpp",
      "smd",
      "cpcm",
      "energy"
    ],
    "matched": [
      "dlpnoccsdt",
      "smd",
      "cpcm",
      "def2tzvpp"
    ],
    "missing": [
      "energy"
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

