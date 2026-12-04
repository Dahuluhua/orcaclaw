## output/candidate_run_nitrobenzene_20260911_003420_b2374160/artifacts/evidence/kg_queries/20260910_163427_ea316701/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_003420_b2374160/artifacts/evidence/kg_queries/20260910_163427_ea316701/answer.md
Question: How to compute dipole moment and static polarizability at MP2 level using %mp2 and Polar keyword in ORCA 6?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute dipole moment and static polarizability at MP2 level using %mp2 and Polar keyword in ORCA 6?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a DLPNO-MP2 calculation: The local MP2 method becomes truly beneficial for very large molecules and can be used to compute energies of systems containing several hundred atoms.
- [SyntaxOption] DLPNO: %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)
- [SyntaxOption] TCutDO: The default value for the corresponding cutoff is TCutDO = 10^-2. ... Setting TCutDO TCutPNO (RHF) TCutPNO (UHF) LoosePNO 2 × 10^-2 10^-7 10^-8 NormalPNO 1 × 10^-2 10^-8 10^-9 TightPNO 5 × 10^-3 10^-9 10^-10
- [SyntaxOption] TCutPNO: Only PNOs with an occupation number > TCutPNO are retained, with a default value of TCutPNO = 10^-8 for DLPNO-MP2. ... Setting TCutDO TCutPNO (RHF) TCutPNO (UHF) LoosePNO ...
- [SyntaxOption] TScalePNO_Core: The cutoff for pairs involving core orbitals is given by TCutPNO × TScalePNO_Core, where TScalePNO_Core = 10^-2 by default.
- [SyntaxOption] TCutMKN: Fitting domains are determined by means of orbital
...CONTENT_TRUNCATED...
urbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
Analytical second derivatives with respect to electric and magnetic fields are implemented for closed-shell DLPNO-MP2... analytic dipole polarizability and NMR shielding tensors...

## [SyntaxCommand] ! DLPNO-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line. ... %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)

## [SyntaxCommand] ! DLPNO-SCS-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:a47d99d9c92652e1
- section:c1817373d5c9b576
- block:54614854aa1415c0
- option:fa5caf54a500bad2
- usecase:ec5806cd9ad459d3
- command:ab1ff863e59ac608
- command:a0cabd1c218b320a
- command:952964292ccd059c: ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: mp2, polar
- matched: polar, mp2
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:fa5caf54a500bad2: Polar
- block:54614854aa1415c0: %mp2
- command:ab1ff863e59ac608: ! DLPNO-MP2
- section:c1817373d5c9b576: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:a47d99d9c92652e1"
    },
    {
      "uid": "section:c1817373d5c9b576"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "option:fa5caf54a500bad2"
    },
    {
      "uid": "usecase:ec5806cd9ad459d3"
    },
    {
      "uid": "command:ab1ff863e59ac608"
    },
    {
      "uid": "command:a0cabd1c218b320a"
    },
    {
      "uid": "command:952964292ccd059c",
      "name": "! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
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
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section
...CONTENT_TRUNCATED...
rals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "mp2",
      "polar"
    ],
    "matched": [
      "polar",
      "mp2"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:fa5caf54a500bad2",
      "name": "Polar",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "polar"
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
    }
  ]
}


## output/candidate_run_nitrobenzene_20260911_003420_b2374160/artifacts/evidence/kg_queries/20260910_164925_d97cfc0e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_003420_b2374160/artifacts/evidence/kg_queries/20260910_164925_d97cfc0e/answer.md
Question: How to disable frozen core in MP2 (NoFrozenCore) and how to compute NMR or polarizability requiring full correlation?
Answer excerpt:
# ORCA manual KG answer

## Question

How to disable frozen core in MP2 (NoFrozenCore) and how to compute NMR or polarizability requiring full correlation?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] GIAO-RI-MP2 NMR shielding calculation: Consider the following input for a GIAO-RI-MP2 NMR shielding calculation:
- [SyntaxOption] UsePertCanOrbs: UsePertCanOrbs true # Whether to use perturbed canonical orbitals for\nthe internal block of the perturbed Fock matrix
- [SyntaxOption] RespDijConv: RespDijConv false # Whether to store intermediates required for the\ninternal block of the response density on disk
- [SyntaxOption] PertCan_UThresh: PertCan_UThresh 10 # Coefficient threshold for special treatment of\nstrongly interacting orbital pairs
- [SyntaxOption] RespStoreT: RespStoreT true # Whether to precalculate and store all necessary\nunperturbed amplitudes on disk
- [SyntaxOption] PertCan_EThresh: PertCan_EThresh 1e-6 # Energy threshold for special treatment of\ndegenerate orbital pairs
- [SyntaxCommand] ! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore: ```\n! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore\n```
- [SyntaxOption] FCut: FCut 1e-5 # Threshold for internal perturbed Fo

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core
...CONTENT_TRUNCATED...
.

## [SyntaxOption] NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore

## [SyntaxCommand] ! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0
```\n! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore\n```

## [SyntaxCommand] ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:3d74651fb6657a50
- block:54614854aa1415c0
- example:6c9a6a2c86a4b56d
- option:3acc04fb854f7a37
- command:4ecc625d2d4ab3cb
- command:952964292ccd059c
- pattern:2b5e677687c1790a: MP2 densities and natural orbitals block | SyntaxPattern | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
- usecase:6a46f5d5110462e0: The input for NMR chemical shielding looks as follows: | UseCase | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: mp2, nofrozencore, nmr
- matched: nmr, mp2, nofrozencore
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:3acc04fb854f7a37: NMR
- block:54614854aa1415c0: %mp2
- example:6c9a6a2c86a4b56d: NoFrozenCore keyword insertion
- command:4ecc625d2d4ab3cb: ! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore

Sources:
{
  "citations": [
    {
      "uid": "section:3d74651fb6657a50"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "example:6c9a6a2c86a4b56d"
    },
    {
      "uid": "option:3acc04fb854f7a37"
    },
    {
      "uid": "command:4ecc625d2d4ab3cb"
    },
    {
      "uid": "command:952964292ccd059c"
    },
    {
      "uid": "pattern:2b5e677687c1790a",
      "name": "MP2 densities and natural orbitals block",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:6a46f5d5110462e0",
      "name": "The input for NMR chemical shielding looks as follows:",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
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
      "mp2",
      "nofrozencore",
      "nmr"
    ],
    "matched": [
      "nmr",
      "mp2",
      "nofrozencore"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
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
      "uid": "example:6c9a6a2c86a4b56d",
      "name": "NoFrozenCore keyword insertion",
      "kind": "ExampleTemplate",
      "source": "2 Essential Calculation Elements / 2.21 Frozen Core Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "nofrozencore"
      ]
    },
    {
      "uid": "command:4ecc625d2d4ab3cb",
      "name": "! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties / ORCA_manual_6_1_0"
    }
  ]
}

