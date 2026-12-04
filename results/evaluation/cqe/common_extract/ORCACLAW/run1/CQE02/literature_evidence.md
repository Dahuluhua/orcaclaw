## output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100720_6b8a8f4d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100720_6b8a8f4d/answer.md
Question: How to compute permanent dipole moment and static (frequency-independent) polarizability tensor with MP2 in ORCA? What keywords are used for polarizability and dipole moment, and how is the polarizability tensor reported?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute permanent dipole moment and static (frequency-independent) polarizability tensor with MP2 in ORCA? What keywords are used for polarizability and dipole moment, and how is the polarizability tensor reported?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a DLPNO-MP2-F12 calculation: Explicit correlation has been implemented in the DLPNO-MP2-F12 methodology for RHF reference wave functions. The available approaches are C (keyword ! DLPNO-MP2-F12) and the somewhat more approximate D (keyword ! DLPNO-MP2-F12/D).
- [SyntaxOption] DLPNO: %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)
- [SyntaxOption] TCutDO: The default value for the corresponding cutoff is TCutDO = 10^-2. ... Setting TCutDO TCutPNO (RHF) TCutPNO (UHF) LoosePNO 2 × 10^-2 10^-7 10^-8 NormalPNO 1 × 10^-2 10^-8 10^-9 TightPNO 5 × 10^-3 10^-9 10^-10
- [SyntaxOption] TCutPNO: Only PNOs with an occupation number > TCutPNO are retained, with
...CONTENT_TRUNCATED...
ory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0
OO-RI-MP2 is triggered either with ! OO-RI-MP2 ... in the simple input line

## [SyntaxCommand] ! DLPNO-SCS-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line.

## [SyntaxPattern] MP2 densities and natural orbitals block @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
```
MP2 densities and natural orbitals

%mp2 Density none # no density
unrelaxed # unrelaxed density
relaxed # relaxed density
NatOrbs true # Natural orbital construction on or off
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

- concept:a47d99d9c92652e1
- block:54614854aa1415c0
- section:c1817373d5c9b576
- command:ab1ff863e59ac608
- command:afd0c06bafff8d70
- command:a0cabd1c218b320a
- pattern:2b5e677687c1790a
- concept:f4b2bd378c82ed42: dipole-dipole polarizability | Concept | 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: mp2
- matched: mp2
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:54614854aa1415c0: %mp2

### Related alternatives

- command:ab1ff863e59ac608: ! DLPNO-MP2
- concept:f4b2bd378c82ed42: dipole-dipole polarizability
- concept:e7420d5ae3c65678: dipole-quadrupole polarizability
- concept:c93871f5b99c8716: Non-Relativistic Polarizability tensor

Sources:
{
  "citations": [
    {
      "uid": "concept:a47d99d9c92652e1"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "section:c1817373d5c9b576"
    },
    {
      "uid": "command:ab1ff863e59ac608"
    },
    {
      "uid": "command:afd0c06bafff8d70"
    },
    {
      "uid": "command:a0cabd1c218b320a"
    },
    {
      "uid": "pattern:2b5e677687c1790a"
    },
    {
      "uid": "concept:f4b2bd378c82ed42",
      "name": "dipole-dipole polarizability",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:a47d99d9c92652e1",
      "statement": "this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA",
      "name": "Traditional MR-MP2 approach",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.13 Efficient MR-MP2 Calculations for Larger Molecules / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "available_since",
          "value": "ORCA 2.7.0"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 12,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group
...CONTENT_TRUNCATED...
ate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "mp2"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:f4b2bd378c82ed42",
      "name": "dipole-dipole polarizability",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:e7420d5ae3c65678",
      "name": "dipole-quadrupole polarizability",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:c93871f5b99c8716",
      "name": "Non-Relativistic Polarizability tensor",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.41 Static Ground State DFT (SGS-DFT) / 5.41.4 Non-Relativistic Treatment in 1-Electron Orbital Basis / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100721_668a108c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100721_668a108c/answer.md
Question: ORCA MP2 polarizability keyword POL and ANALYTICAL vs NUMERICAL polarizability, static polarizability tensor components alpha_xx alpha_yy alpha_zz
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA MP2 polarizability keyword POL and ANALYTICAL vs NUMERICAL polarizability, static polarizability tensor components alpha_xx alpha_yy alpha_zz

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## MP2: [Concept] MP2 correlation treatment for double-hybrids @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0
The MP2 correlation treatment for double-hybrids can be controlled ...

## ANALYTICAL: [Concept] semi analytical calculation of polarizability @ 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
Semi analytical calculation of polarizability ... Raw electric semi-analytical polarizability tensor ... Raw electric semi-analytical polarizability Eigenvalues ... Eigenvectors ... a isotropic value

No direct graph match was found for: POL

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:8746ae497a79ece4
- concept:1cb0aeb38057ad90
- block:54614854aa1415c0: %mp2 | SyntaxBlock | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
- concept:f31285b27408ceeb: analytical | Concept | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
- command:ab1ff863e59ac608: ! DLPNO-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- section:c1817373d5c9b576: Same-section syntax evidence | Section | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- command:a0cabd1c218b320a: ! DLPNO-SCS-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- command:afd0c06bafff8d70: ! OO-RI-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, pol, analytical, numerical, alphaxx
- matched: analytical, mp2
- missing: pol, numerical, alphaxx
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:54614854aa1415c0: %mp2
- concept:f31285b27408ceeb: analytical
- concept:8746ae497a79ece4: MP2 correlation treatment for double-hybrids
- concept:1cb0aeb38057ad90: semi analytical calculation of polarizability

Sources:
{
  "citations": [
    {
      "uid": "concept:8746ae497a79ece4"
    },
    {
      "uid": "concept:1cb0aeb38057ad90"
    },
    {
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:f31285b27408ceeb",
      "name": "analytical",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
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
      "uid": "command:afd0c06bafff8d70",
      "name": "! OO-RI-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimi
...CONTENT_TRUNCATED...
ical",
      "numerical",
      "alphaxx"
    ],
    "matched": [
      "analytical",
      "mp2"
    ],
    "missing": [
      "pol",
      "numerical",
      "alphaxx"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "concept:f31285b27408ceeb",
      "name": "analytical",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0",
      "matched_literals": [
        "analytical"
      ]
    },
    {
      "uid": "concept:8746ae497a79ece4",
      "name": "MP2 correlation treatment for double-hybrids",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:1cb0aeb38057ad90",
      "name": "semi analytical calculation of polarizability",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100731_710506ce/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100731_710506ce/answer.md
Question: ORCA %elprop block polarizability static dipole ORCA 5.20 Electrical properties, how to request polarizability dipole moment, keyword syntax for POL dipole
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %elprop block polarizability static dipole ORCA 5.20 Electrical properties, how to request polarizability dipole moment, keyword syntax for POL dipole

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pol. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] elprop @ 5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0
%elprop # only required if electric property requested

## [Conceptual context] property calculation @ 5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0
The following is an overview of the blocks required for a property calculation with

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] run !Freq with %elprop Polar 1 end: ! OPT RHF STO-3G TightSCF SmallPrint Freq %elprop Polar 1 end *xyz 0 1 ...
- [SyntaxParameter] -w50: orca_mapspc Test-NumFreq-H2CO.out raman -w50
- [SyntaxPattern] %elprop Polar 1 end: %elprop Polar 1 end
- [SyntaxPattern] ! OPT RHF STO-3G TightSCF SmallPrint Freq: ``` ! OPT RHF STO-3G TightSCF SmallPrint Freq

## [SyntaxBlock] %elprop @ 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
For convenience, the keywords in the %elprop input block are still available but they modify the same internal variables as those in %method.

## [SyntaxPattern] %elprop Polar 1 end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
%elprop Polar 1 end

## [SyntaxPattern] %elprop block with electric-property settings @ 5 Spectroscopy and Properties / 5.20 Electrical Properties - Electric Moments and Polarizabilities / ORCA_manual_6_1_0
%elprop
Dipole true
Quadrupole true
Polar true
1
freq_r 0.08
freq_i 0.08
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:ecb62402e2a72fa8
- concept:43fdbf5ea8281549
- section:a13f4ce5390edc50
- block:25bb618cddd7c3be
- pattern:da1f5a27f9d14236
- pattern:0e1dd85d8eab3db1
- command:3926b1d38797d20b: !NumFreq | SyntaxCommand | 6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0
- option:fa5caf54a500bad2: Polar | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: elprop, pol
- matched: elprop
- missing: pol
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- module:ecb62402e2a72fa8: elprop
- pattern:da1f5a27f9d14236: %elprop Polar 1 end
- section:a13f4ce5390edc50: Same-section syntax evidence
- block:25bb618cddd7c3be: %elprop

Sources:
{
  "citations": [
    {
      "uid": "module:ecb62402e2a72fa8"
    },
    {
      "uid": "concept:43fdbf5ea8281549"
    },
    {
      "uid": "section:a13f4ce5390edc50"
    },
    {
      "uid": "block:25bb618cddd7c3be"
    },
    {
      "uid": "pattern:da1f5a27f9d14236"
    },
    {
      "uid": "pattern:0e1dd85d8eab3db1"
    },
    {
      "uid": "command:3926b1d38797d20b",
      "name": "!NumFreq",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:fa5caf54a500bad2",
      "name": "Polar",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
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
      "elprop",
      "pol"
    ],
    "matched": [
      "elprop"
    ],
    "missing": [
      "pol"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "module:ecb62402e2a72fa8",
      "name": "elprop",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "elprop"
      ]
    },
    {
      "uid": "pattern:da1f5a27f9d14236",
      "name": "%elprop Polar 1 end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:a13f4ce5390edc50",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:25bb618cddd7c3be",
      "name": "%elprop",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100739_dc23a94a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_180711_6c7b8a68/artifacts/evidence/kg_queries/20260910_100739_dc23a94a/answer.md
Question: ORCA MP2 polarizability dipole moment %elprop Polar true Dipole true static, and MP2 natural orbitals / density for properties keyword, does MP2 support analytic polarizability
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA MP2 polarizability dipole moment %elprop Polar true Dipole true static, and MP2 natural orbitals / density for properties keyword, does MP2 support analytic polarizability

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: properties. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] elprop @ 5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0
%elprop # only required if electric property requested

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] run !Freq with %elprop Polar 1 end: ! OPT RHF STO-3G TightSCF SmallPrint Freq %elprop Polar 1 end *xyz 0 1 ...
- [SyntaxParameter] -w50: orca_mapspc Test-NumFreq-H2CO.out raman -w50
- [SyntaxPattern] %elprop Polar 1 end: %elprop Polar 1 end
- [SyntaxPattern] ! OPT RHF STO-3G TightSCF SmallPrint Freq: ``` ! OPT RHF STO-3G TightSCF SmallPrint Freq

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxPattern] RI-MP2 dipole and quadrupole example @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
```
! RI-MP2 def2-SVP def2-SVP/C
%mp2 density relaxed end
%elprop dipole true
quadrupole true
end
* int 0 1
O 0 0 0 0 0 0
H 1 0 0 0.9584 0 0
H 1 2 0 0.9584 104.45 0
*
```

## [SyntaxPattern] %elprop Polar 1 end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
%elprop Polar 1 end

## [SyntaxCommand] ! RI-MP2 def2-SVP def2-SVP/C @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
! RI-MP2 def2-SVP def2-SVP/C

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:ecb62402e2a72fa8
- section:a13f4ce5390edc50
- block:54614854aa1415c0
- pattern:4f98ff4686b9e5e2
- pattern:da1f5a27f9d14236
- command:4f1c6cfacc9dc81f
- param:daa7bf8fd1ff63c6: * int 0 1 | SyntaxParameter | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
- block:25bb618cddd7c3be: %elprop | SyntaxBlock | 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, elprop, properties
- matched: elprop, mp2
- missing: properties
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:54614854aa1415c0: %mp2
- module:ecb62402e2a72fa8: elprop
- pattern:4f98ff4686b9e5e2: RI-MP2 dipole and quadrupole example
- pattern:da1f5a27f9d14236: %elprop Polar 1 end

Sources:
{
  "citations": [
    {
      "uid": "module:ecb62402e2a72fa8"
    },
    {
      "uid": "section:a13f4ce5390edc50"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2"
    },
    {
      "uid": "pattern:da1f5a27f9d14236"
    },
    {
      "uid": "command:4f1c6cfacc9dc81f"
    },
    {
      "uid": "param:daa7bf8fd1ff63c6",
      "name": "* int 0 1",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:25bb618cddd7c3be",
      "name": "%elprop",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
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
      "mp2",
      "elprop",
      "properties"
    ],
    "matched": [
      "elprop",
      "mp2"
    ],
    "missing": [
      "properties"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "module:ecb62402e2a72fa8",
      "name": "elprop",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "elprop"
      ]
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2",
      "name": "RI-MP2 dipole and quadrupole example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:da1f5a27f9d14236",
      "name": "%elprop Polar 1 end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    }
  ]
}

