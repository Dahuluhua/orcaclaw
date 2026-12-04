## output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142553_0fce00c2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142553_0fce00c2/answer.md
Question: How to compute static polarizability tensor and dipole moment at MP2 level in ORCA 6.0 using the Polar block
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute static polarizability tensor and dipole moment at MP2 level in ORCA 6.0 using the Polar block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [SyntaxOption] ewin: %mp2 ewin -1.5, 1.0e3 end
- [SyntaxOption] NoFrozenCore: The frozen core option can be switched on or off with FrozenCore or NoFrozenCore in the simple input line.
- [SyntaxPattern] %method FrozenCore FC_EWIN end: ```
%method FrozenCore FC_EWIN end
%mp2 ewin -1.5, 1.0e3 end
```

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxOption] Polar @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
%elprop Polar 1 end

## [SyntaxPattern] %mp2 ewin -1.5, 1.0e3 end @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
```
%method FrozenCore FC_EWIN end
%mp2 ewin -1.5, 1.0e3 end
```

## [SyntaxPattern] MP2 densities and natural orbitals block @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
```
MP2 densities and natural orbitals

%mp2 Density none # no density
unrelaxed # unrelaxed density
relaxed # relaxed density
NatOrbs true # Natural orbital construction on or off
end
```

## [SyntaxPattern] %mp2 MaxCore 100 / end @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
%mp2 MaxCore 100 end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a47d99d9c92652e1
- section:05e160df9fd73cb1
- block:54614854aa1415c0
- option:fa5caf54a500bad2
- pattern:5b5b3d2079e26ce9
- pattern:2b5e677687c1790a
- pattern:4b4ae33d29bb735f
- command:ab1ff863e59ac608: ! DLPNO-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0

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

- block:54614854aa1415c0: %mp2
- option:fa5caf54a500bad2: Polar
- section:05e160df9fd73cb1: Same-section syntax evidence
- pattern:5b5b3d2079e26ce9: %mp2 ewin -1.5, 1.0e3 end

Sources:
{
  "citations": [
    {
      "uid": "concept:a47d99d9c92652e1"
    },
    {
      "uid": "section:05e160df9fd73cb1"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "option:fa5caf54a500bad2"
    },
    {
      "uid": "pattern:5b5b3d2079e26ce9"
    },
    {
      "uid": "pattern:2b5e677687c1790a"
    },
    {
      "uid": "pattern:4b4ae33d29bb735f"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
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
    "section_group_count": 6
  },
  "litera
...CONTENT_TRUNCATED...
nly_match_across_separate_items",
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
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "mp2"
      ]
    },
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
      "uid": "section:05e160df9fd73cb1",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5b5b3d2079e26ce9",
      "name": "%mp2 ewin -1.5, 1.0e3 end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142603_a3b479ba/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142603_a3b479ba/answer.md
Question: Exact syntax of %elprop block Polar directive for computing static dipole polarizability tensor frequencies, e.g. polar 1 end
Answer excerpt:
# ORCA manual KG answer

## Question

Exact syntax of %elprop block Polar directive for computing static dipole polarizability tensor frequencies, e.g. polar 1 end

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [Module] elprop @ 5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0
%elprop # only required if electric property requested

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

## [SyntaxOption] dipole @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
%elprop dipole true

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:ecb62402e2a72fa8
- section:a13f4ce5390edc50
- block:25bb618cddd7c3be
- pattern:da1f5a27f9d14236
- pattern:0e1dd85d8eab3db1
- option:b3e74e3ddf2a48de
- command:3926b1d38797d20b: !NumFreq | SyntaxCommand | 6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0
- option:fa5caf54a500bad2: Polar | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: elprop
- matched: elprop
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- module:ecb62402e2a72fa8: elprop

### Related alternatives

- pattern:da1f5a27f9d14236: %elprop Polar 1 end
- section:a13f4ce5390edc50: Same-section syntax evidence
- block:25bb618cddd7c3be: %elprop
- command:3926b1d38797d20b: !NumFreq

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
      "uid": "block:25bb618cddd7c3be"
    },
    {
      "uid": "pattern:da1f5a27f9d14236"
    },
    {
      "uid": "pattern:0e1dd85d8eab3db1"
    },
    {
      "uid": "option:b3e74e3ddf2a48de"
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
      "elprop"
    ],
    "matched": [
      "elprop"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "module:ecb62402e2a72fa8",
      "name": "elprop",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "elprop"
      ]
    }
  ],
  "related_evidence": [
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
    },
    {
      "uid": "command:3926b1d38797d20b",
      "name": "!NumFreq",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142604_411b1d6b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260910_222511_86c7e22a/artifacts/evidence/kg_queries/20260910_142604_411b1d6b/answer.md
Question: How to print dipole moment at MP2 level; MP2 relaxed density for dipole using %mp2 Density relaxed
Answer excerpt:
# ORCA manual KG answer

## Question

How to print dipole moment at MP2 level; MP2 relaxed density for dipole using %mp2 Density relaxed

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [SyntaxOption] ewin: %mp2 ewin -1.5, 1.0e3 end
- [SyntaxOption] NoFrozenCore: The frozen core option can be switched on or off with FrozenCore or NoFrozenCore in the simple input line.
- [SyntaxPattern] %method FrozenCore FC_EWIN end: ```
%method FrozenCore FC_EWIN end
%mp2 ewin -1.5, 1.0e3 end
```

## [SyntaxCommand] ! DLPNO-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line. ... %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)

## [SyntaxCommand] ! SCS-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
! SCS-MP2 def2-TZVPP TightSCF

## [SyntaxCommand] SCS-MP2 @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
Remember that SCS-MP2 (RI-SCS-MP2) and double hybrid functionals will usually produce more accurate results than MP2 itself.

## [SyntaxPattern] %mp2 ewin -1.5, 1.0e3 end @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
```
%method FrozenCore FC_EWIN end
%mp2 ewin -1.5, 1.0e3 end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- block:54614854aa1415c0
- section:05e160df9fd73cb1
- command:ab1ff863e59ac608
- command:efd3afec77c9ae5a
- command:5c7db4b49b0c2f06
- pattern:5b5b3d2079e26ce9
- pattern:2b5e677687c1790a: MP2 densities and natural orbitals block | SyntaxPattern | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
- pattern:4b4ae33d29bb735f: %mp2 MaxCore 100 / end | SyntaxPattern | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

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

- section:05e160df9fd73cb1: Same-section syntax evidence
- command:ab1ff863e59ac608: ! DLPNO-MP2
- command:efd3afec77c9ae5a: ! SCS-MP2
- command:5c7db4b49b0c2f06: SCS-MP2

Sources:
{
  "citations": [
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "section:05e160df9fd73cb1"
    },
    {
      "uid": "command:ab1ff863e59ac608"
    },
    {
      "uid": "command:efd3afec77c9ae5a"
    },
    {
      "uid": "command:5c7db4b49b0c2f06"
    },
    {
      "uid": "pattern:5b5b3d2079e26ce9"
    },
    {
      "uid": "pattern:2b5e677687c1790a",
      "name": "MP2 densities and natural orbitals block",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:4b4ae33d29bb735f",
      "name": "%mp2 MaxCore 100 / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "mp2"
    ],
    "matched": [
      "mp2"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "section:05e160df9fd73cb1",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:efd3afec77c9ae5a",
      "name": "! SCS-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:5c7db4b49b0c2f06",
      "name": "SCS-MP2",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0"
    }
  ]
}

