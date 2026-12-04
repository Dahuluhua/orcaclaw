## output/candidate_run_nitrobenzene_20260910_201608_9185e740/artifacts/evidence/kg_queries/20260910_121653_819e5934/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_201608_9185e740/artifacts/evidence/kg_queries/20260910_121653_819e5934/answer.md
Question: How to compute MP2 static polarizability tensor and dipole moment in ORCA 6.0? What input keywords (POLAR, DLPNO-MP2 vs canonical MP2) are needed?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute MP2 static polarizability tensor and dipole moment in ORCA 6.0? What input keywords (POLAR, DLPNO-MP2 vs canonical MP2) are needed?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## MP2: [Concept] MP2 correlation treatment for double-hybrids @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0
The MP2 correlation treatment for double-hybrids can be controlled ...

## POLAR: [Concept] dipole-dipole polarizability @ 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
Polar true # dipole-dipole polarizability

No direct graph match was found for: DLPNO-MP2

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:8746ae497a79ece4
- concept:f4b2bd378c82ed42
- command:ab1ff863e59ac608: ! DLPNO-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- block:54614854aa1415c0: %mp2 | SyntaxBlock | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
- pattern:da1f5a27f9d14236: %elprop Polar 1 end | SyntaxPattern | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
- section:c1817373d5c9b576: Same-section syntax evidence | Section | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- command:a0cabd1c218b320a: ! DLPNO-SCS-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- command:91cff800523ac9a3: ! DLPNO-SOS-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, polar, dlpnomp2
- matched: dlpnomp2, mp2
- missing: polar
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:ab1ff863e59ac608: ! DLPNO-MP2
- block:54614854aa1415c0: %mp2
- concept:8746ae497a79ece4: MP2 correlation treatment for double-hybrids
- concept:f4b2bd378c82ed42: dipole-dipole polarizability

Sources:
{
  "citations": [
    {
      "uid": "concept:8746ae497a79ece4"
    },
    {
      "uid": "concept:f4b2bd378c82ed42"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:da1f5a27f9d14236",
      "name": "%elprop Polar 1 end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:c1817373d5c9b576",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:a0cabd1c218b320a",
      "name": "! DLPNO-SCS-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:91cff800523ac9a3",
      "name": "! DLPNO-SOS-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Per
...CONTENT_TRUNCATED...
"requested": [
      "mp2",
      "polar",
      "dlpnomp2"
    ],
    "matched": [
      "dlpnomp2",
      "mp2"
    ],
    "missing": [
      "polar"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0",
      "matched_literals": [
        "dlpnomp2"
      ]
    },
    {
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "mp2"
      ]
    },
    {
      "uid": "concept:8746ae497a79ece4",
      "name": "MP2 correlation treatment for double-hybrids",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:f4b2bd378c82ed42",
      "name": "dipole-dipole polarizability",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    }
  ]
}

