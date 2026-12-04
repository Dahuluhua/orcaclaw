## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173054_ffbfd43c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173054_ffbfd43c/answer.md
Question: How to compute thermochemical corrections, Gibbs free energies, and vibrational frequencies for isotope effect calculations using HF with SMD/COSMO implicit solvation in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute thermochemical corrections, Gibbs free energies, and vibrational frequencies for isotope effect calculations using HF with SMD/COSMO implicit solvation in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] COSMO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

## [Conceptual context] SMD @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0
SMD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Choose an ORCA calculation method: ORCA provides several classes of methods: Hartree–Fock (HF), Density functional theory (DFT), semi-empirical methods based on the NDDO approach, etc. This choice is controlled via the simple input, e.g. !HF, or via the method variable in the %method block
- [SyntaxCommand] !HF: This choice is controlled via the simple input, e.g. !HF
- [TemplateVariable] DFT: method DFT
- [SyntaxPattern] %method / method <value> / end: ```
%method
method DFT
end
```

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

## [SyntaxCommand] ! HF-3c @ 3 Model Chemistries / 3.7 Composite Methods (3c methods) / 3.7.1 HF-3c / ORCA_manual_6_1_0
The HF-3c method can only be invoked with a simple keyword: ! HF-3c. ! HF-3c is a compound keyword and equals ! HF MINIX D3BJ GCP(HF/MINIX) PATOM, hence no basis set etc. has to be specified.

## [TemplateVariable] HF @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
! HF DEF2-SVP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:32a8bd4d676f4fef
- environmentvariable:3a096b9fe19fedd4
- section:e16c1f3e29a969ff
- command:6f2eb2e74e3c691b
- command:bd4df052bba77897
- templatevar:ff4827739b75d73e
- command:4509dd8d760bcf9f: ! HF pcSseg-1 Mass2016 Bohrs | SyntaxCommand | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- concept:2e560892a8aaee35: epsilon function type | Concept | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: hf, smd, cosmo
- matched: cosmo, hf, smd
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6f2eb2e74e3c691b: !HF
- concept:32a8bd4d676f4fef: COSMO
- environmentvariable:3a096b9fe19fedd4: SMD
- section:e16c1f3e29a969ff: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:32a8bd4d676f4fef"
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4"
    },
    {
      "uid": "section:e16c1f3e29a969ff"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "command:bd4df052bba77897"
    },
    {
      "uid": "templatevar:ff4827739b75d73e"
    },
    {
      "uid": "command:4509dd8d760bcf9f",
      "name": "! HF pcSseg-1 Mass2016 Bohrs",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:2e560892a8aaee35",
      "name": "epsilon function type",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0"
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
      "hf",
      "smd",
      "cosmo"
    ],
    "matched": [
      "cosmo",
      "hf",
      "smd"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:6f2eb2e74e3c691b",
      "name": "!HF",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0",
      "matched_literals": [
        "hf"
      ]
    },
    {
      "uid": "concept:32a8bd4d676f4fef",
      "name": "COSMO",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cosmo"
      ]
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4",
      "name": "SMD",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0",
      "matched_literals": [
        "smd"
      ]
    },
    {
      "uid": "section:e16c1f3e29a969ff",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173107_22948374/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173107_22948374/answer.md
Question: How to specify SMD implicit water solvation and perform a frequency calculation ("Freq") with a geometry optimization in a single job; what does the ORCA thermochemistry output report for Gibbs free energy and vibrational corrections
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify SMD implicit water solvation and perform a frequency calculation ("Freq") with a geometry optimization in a single job; what does the ORCA thermochemistry output report for Gibbs free energy and vibrational corrections

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The use of vibrational frequency calculations is fairly simple: @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
The use of vibrational frequency calculations is fairly simple:

## [Conceptual context] SMD @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0
SMD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For the above input, the following output is obtained:: For the above input, the following output is obtained:
- [SyntaxCommand] !CPCM(water): !CPCM(water)
- [TemplateVariable] DTol: “DTol 1e-5” in the %mdci block.
- [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD: ! aug-cc-pVDZ IH-FSMR-CCSD
- [TemplateVariable] IH-FSMR-CCSD: All the keywords controlling the IH-FSMR-CCSD are similar to STEOM-CCSD... No UHF variant of IH-FSMR-CCSD is currently available.
- [SyntaxPattern] State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV): State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV)
- [SyntaxPattern] Contributions of the 'fast' term to the solvent shift: Contributions of the 'fast' term to the solvent shift
- [SyntaxPattern] CPCM MODEL: CPCM MODEL

## [SyntaxCommand] ! Freq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxPattern] ! SMD(solvent) DRACO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0
```\n! SMD(solvent) DRACO\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:8b638ffb520d16f1
- environmentvariable:3a096b9fe19fedd4
- section:1b712c853a293802
- command:ba28612b2c09d451
- command:3092f000a0c8ab5f
- pattern:ad516346d723fee7
- command:e25658c37cbf8f65: !CPCM(water) | SyntaxCommand | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- block:bc3cf07a8708c638: %mdci | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: smd, freq
- matched: freq, smd
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:ba28612b2c09d451: ! Freq
- environmentvariable:3a096b9fe19fedd4: SMD
- command:e25658c37cbf8f65: !CPCM(water)
- section:1b712c853a293802: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:8b638ffb520d16f1"
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4"
    },
    {
      "uid": "section:1b712c853a293802"
    },
    {
      "uid": "command:ba28612b2c09d451"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "pattern:ad516346d723fee7"
    },
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:bc3cf07a8708c638",
      "name": "%mdci",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0"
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
      "smd",
      "freq"
    ],
    "matched": [
      "freq",
      "smd"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:ba28612b2c09d451",
      "name": "! Freq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4",
      "name": "SMD",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0",
      "matched_literals": [
        "smd"
      ]
    },
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1b712c853a293802",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173119_56d01cbb/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173119_56d01cbb/answer.md
Question: Complete %cpcm block syntax for SMD model with water solvent including SMDsolvent option, and how to add CavityType, and the exact keyword to request SMD with CPCM
Answer excerpt:
# ORCA manual KG answer

## Question

Complete %cpcm block syntax for SMD model with water solvent including SMDsolvent option, and how to add CavityType, and the exact keyword to request SMD with CPCM

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: cavitytype. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

## [Conceptual context] SMD @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / ORCA_manual_6_1_0
SMD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SMD in single-point calculations: SMD can be employed in single point calculations
- [SyntaxOption] SMDsolvent: SMDsolvent "solvent" # specify the name of solvent from the list
- [SyntaxOption] smd: smd true # turn on SMD
- [SyntaxOption] SMD18: It is requested via the SMD18 tag in the simple input: `! SMD(solvent) SMD18`
- [SyntaxOption] soln25: soln25 | # index of refraction at optical frequencies at 298 K
- [SyntaxOption] soln: soln | # index of refraction at optical frequencies at 293 K

## [SyntaxOption] smd @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
smd true # turn on SMD

## [SyntaxOption] SMDsolvent @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0
SMDsolvent "solvent" # specify the name of solvent from the list

## [SyntaxCommand] !CPCM(water) @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
!CPCM(water)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:bac42d30d6424923
- environmentvariable:3a096b9fe19fedd4
- section:8341ff1aed5c26ca
- option:3a096b9fe19fedd4
- option:aa3b2d42036955c0
- command:e25658c37cbf8f65
- block:9d8189dbe55d65d9: %cpcm | SyntaxBlock | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0
- templatevar:aa3b2d42036955c0: SMDsolvent | TemplateVariable | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: cpcm, smd, smdsolvent, cavitytype
- matched: smdsolvent, smd, cpcm
- missing: cavitytype
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:aa3b2d42036955c0: SMDsolvent
- option:3a096b9fe19fedd4: smd
- concept:bac42d30d6424923: CPCM
- command:e25658c37cbf8f65: !CPCM(water)

Sources:
{
  "citations": [
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "environmentvariable:3a096b9fe19fedd4"
    },
    {
      "uid": "section:8341ff1aed5c26ca"
    },
    {
      "uid": "option:3a096b9fe19fedd4"
    },
    {
      "uid": "option:aa3b2d42036955c0"
    },
    {
      "uid": "command:e25658c37cbf8f65"
    },
    {
      "uid": "block:9d8189dbe55d65d9",
      "name": "%cpcm",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:aa3b2d42036955c0",
      "name": "SMDsolvent",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0"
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
      "cpcm",
      "smd",
      "smdsolvent",
      "cavitytype"
    ],
    "matched": [
      "smdsolvent",
      "smd",
      "cpcm"
    ],
    "missing": [
      "cavitytype"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:aa3b2d42036955c0",
      "name": "SMDsolvent",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.4 The SMD Solvation Model / ORCA_manual_6_1_0",
      "matched_literals": [
        "smdsolvent"
      ]
    },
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
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173121_2c34fd10/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173121_2c34fd10/answer.md
Question: How to specify atomic masses for deuterium isotope substitution in ORCA input using the mass keyword in xyz coordinates, i.e. "M D 2.0141" atom mass labels
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify atomic masses for deuterium isotope substitution in ORCA input using the mass keyword in xyz coordinates, i.e. "M D 2.0141" atom mass labels

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [EnvironmentVariable] MASS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0
MASS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.2 List of known Properties / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Inspect compound-block recoverable properties: The name and a sort explanation of all the known variables that can be automatically recovered, from the property file, are given in the next table
- [SyntaxOption] AUTOCI_NUCLEAR_GRADIENT_ATOM_NUMBERS: AUTOCI_NUCLEAR_GRADIENT_ATOM_NUMBERS AutoCI The atomic numbers of the atoms in the gradient
- [SyntaxOption] MDCI_DTRIPLET_CORR_ENERGY: MDCI_DTRIPLET_CORR_ENERGY Correlation energy from triplet electron pairs (only for closed-shell) (double excitations)
- [SyntaxOption] MDCI_SSINGLET_CORR_ENERGY: MDCI_SSINGLET_CORR_ENERGY Correlation energy from singlet electron pairs (only for closed-shell) (single excitations)
- [SyntaxOption] MDCI_STRIPLET_CORR_ENERGY: MDCI_STRIPLET_CORR_ENERGY Correlation energy from triplet electron pairs (only for closed-shell) (single excitations)
- [SyntaxOption] MDCI_DSINGLET_CORR_ENERGY: MDCI_DSINGLET_CORR_ENERGY Correlation energy from sing
...CONTENT_TRUNCATED...
)

## [SyntaxBlock] $atoms @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
This can be done by editing the $atoms section of the input file or directly in the Hessian file itself.

## [SyntaxOption] EFieldOriginCenterOfMass @ 2 Essential Calculation Elements / 2.17 Finite Electric Fields / 2.17.4 Keywords / ORCA_manual_6_1_0
EFieldOriginCenterOfMass | Sets origin to center of mass

## [SyntaxCommand] !Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:d90ccffa01275a7a
- section:fef5329a66649069
- option:a52c3de15aff9977
- block:7f51000b6e0d0d90
- option:566519e2629f835f
- command:6de15fe01fd9c723
- option:a89824d06dcee65e: BASE-NAME.ES.hess | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
- workflow:a3ed8cf2c577e5b2: Edit $atoms section | WorkflowStep | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: mass
- matched: mass
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- environmentvariable:d90ccffa01275a7a: MASS

### Related alternatives

- option:a52c3de15aff9977: THERMO_TOTAL_MASS
- block:7f51000b6e0d0d90: $atoms
- section:fef5329a66649069: Same-section syntax evidence
- option:566519e2629f835f: EFieldOriginCenterOfMass

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:d90ccffa01275a7a"
    },
    {
      "uid": "section:fef5329a66649069"
    },
    {
      "uid": "option:a52c3de15aff9977"
    },
    {
      "uid": "block:7f51000b6e0d0d90"
    },
    {
      "uid": "option:566519e2629f835f"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "option:a89824d06dcee65e",
      "name": "BASE-NAME.ES.hess",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:a3ed8cf2c577e5b2",
      "name": "Edit $atoms section",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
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
      "mass"
    ],
    "matched": [
      "mass"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "environmentvariable:d90ccffa01275a7a",
      "name": "MASS",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0",
      "matched_literals": [
        "mass"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "option:a52c3de15aff9977",
      "name": "THERMO_TOTAL_MASS",
      "kind": "SyntaxOption",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.2 List of known Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7f51000b6e0d0d90",
      "name": "$atoms",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:fef5329a66649069",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.2 List of known Properties / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:566519e2629f835f",
      "name": "EFieldOriginCenterOfMass",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.17 Finite Electric Fields / 2.17.4 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173132_e9f4f6e4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_173132_e9f4f6e4/answer.md
Question: How to set atomic mass for specific atoms in ORCA xyz coordinates using integer atom labels followed by isotope mass value, example format "C 0.0 0.0 0.0" vs "I 12.0 0.0 0.0 0.0" isotope mass specification
Answer excerpt:
# ORCA manual KG answer

## Question

How to set atomic mass for specific atoms in ORCA xyz coordinates using integer atom labels followed by isotope mass value, example format "C 0.0 0.0 0.0" vs "I 12.0 0.0 0.0 0.0" isotope mass specification

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] orca @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [UseCase] isotope shift prediction and custom mass adjustment @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
The key advantage is that the .hess file is a user-editable plain text file, which allows manual modifications, e.g., for isotope shift predictions or custom mass adjustments.

## [TemplateVariable] isotope mass value @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
Here we have changed 15.999 for oxygen into 18.0 in order to see the oxygen 18 effects

## [UseCase] isotope shift predictions @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
which allows manual modifications, e.g., for isotope shift predictions

## [UseCase] custom mass adjustments @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
which allows manual modifications, e.g., for isotope shift predictions or custom mass adjustments.

## [TemplateVariable] isotope_assignment @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0
pick the 17*O* isotope ... ist=17

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- command:a753c3945400cd54
- usecase:cb8b756e8ae18005
- templatevar:866980b54373ccb0
- usecase:51ebb5e98b194d2b
- usecase:55f45153c54ea9ee
- templatevar:fca934d0cabb8987
- templatevar:92751017f4c8f08a: mass of the virtual particle | TemplateVariable | 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "command:a753c3945400cd54"
    },
    {
      "uid": "usecase:cb8b756e8ae18005"
    },
    {
      "uid": "templatevar:866980b54373ccb0"
    },
    {
      "uid": "usecase:51ebb5e98b194d2b"
    },
    {
      "uid": "usecase:55f45153c54ea9ee"
    },
    {
      "uid": "templatevar:fca934d0cabb8987"
    },
    {
      "uid": "templatevar:92751017f4c8f08a",
      "name": "mass of the virtual particle",
      "kind": "TemplateVariable",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "program:a753c3945400cd54",
      "name": "ORCA",
      "kind": "Program",
      "source": "1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175331_575dce0f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175331_575dce0f/answer.md
Question: exact syntax to specify isotope mass in ORCA xyz coordinate input block, e.g. how to write "H 0.0 0.0 0.0" with a custom mass for deuterium; is it "H(2)" or a fourth column or a $new_job %basis mass specification
Answer excerpt:
# ORCA manual KG answer

## Question

exact syntax to specify isotope mass in ORCA xyz coordinate input block, e.g. how to write "H 0.0 0.0 0.0" with a custom mass for deuterium; is it "H(2)" or a fourth column or a $new_job %basis mass specification

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: h2. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] * xyzfile 1 2 mycoords.xyz @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0
```\n* xyzfile 1 2 mycoords.xyz\n```

## [Conceptual context] new_job @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
new_job

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Perform a preliminary less accurate SCF job: We first perform a less accurate (but quicker) job using the RI approximation, a GGA functional, and a small basis set without polarization functions. Note that a larger damping factor has been used in order to guide the calculation (!SlowConv).
- [SyntaxOption] GuessMode: %scf GuessMode CMatrix end
- [SyntaxBlock] %scf: ```\n*xyz -2 2\nCu 0 0 0\nCl 2.25 0 0\nCl -2.25 0 0\nCl 0 2.25 0\nCl 0 -2.25 0\n*\n%compound\nNewStep\n!BP86 SV SlowConv\nStepEnd\nReadMOs(1);\nNewStep\n! B3LYP NoRI TZVP TightSCF\n%scf GuessMode CMatrix end\nStepEnd\nEndRun\n```
- [TemplateVariab
...CONTENT_TRUNCATED...
d State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
You may use the $NEW_JOB option, just changing the IROOT, to write everything in a single input.

## [Concept] cc-pVDZ @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
TABLE[Table 2.22: List of available correlation-consistent basis sets.] :: Basis Set | Elem. | ECP | Comment ; cc-pVDZ | H–Ar, Ca–Kr | – | Dunning correlation-consistent polarized double-ζ

## [SyntaxPattern] ... specification for the first job $new_job ! keywords * xyzfile 1 2 @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0
```\n... specification for the first job\n$new_job\n! keywords\n* xyzfile 1 2\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:d37300deac927e55
- concept:d12faff56824aeb2
- section:b3f498cbdbb5d5ec
- param:6aaa76531559885f
- concept:378c34e5f395706d
- pattern:3846e009ee1042bd
- pattern:26387b6600f08cb4: *xyz -2 2 | SyntaxPattern | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0
- command:4e3d547c1d539e3c: ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO | SyntaxCommand | 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.2 Example_ LED analysis of intermolecular interactions / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: h2, newjob, basis
- matched: newjob, basis
- missing: h2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:d12faff56824aeb2: new_job
- concept:378c34e5f395706d: cc-pVDZ
- pattern:3846e009ee1042bd: ... specification for the first job $new_job ! keywords * xyzfile 1 2
- pattern:26387b6600f08cb4: *xyz -2 2

Sources:
{
  "citations": [
    {
      "uid": "pattern:d37300deac927e55"
    },
    {
      "uid": "concept:d12faff56824aeb2"
    },
    {
      "uid": "section:b3f498cbdbb5d5ec"
    },
    {
      "uid": "param:6aaa76531559885f"
    },
    {
      "uid": "concept:378c34e5f395706d"
    },
    {
      "uid": "pattern:3846e009ee1042bd"
    },
    {
      "uid": "pattern:26387b6600f08cb4",
      "name": "*xyz -2 2",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:4e3d547c1d539e3c",
      "name": "! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.2 Example_ LED analysis of intermolecular interactions / ORCA_manual_6_1_0"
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
      "h2",
      "newjob",
      "basis"
    ],
    "matched": [
      "newjob",
      "basis"
    ],
    "missing": [
      "h2"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:d12faff56824aeb2",
      "name": "new_job",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "newjob"
      ]
    },
    {
      "uid": "concept:378c34e5f395706d",
      "name": "cc-pVDZ",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0",
      "matched_literals": [
        "basis"
      ]
    },
    {
      "uid": "pattern:3846e009ee1042bd",
      "name": "... specification for the first job $new_job ! keywords * xyzfile 1 2",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:26387b6600f08cb4",
      "name": "*xyz -2 2",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175351_21a9474c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175351_21a9474c/answer.md
Question: isotope mass specification in coordinate block: "Element x y z isotope" where isotope is mass; also atomic mass in %basis NewGTO or basis block; how to change mass of an element in ORCA input for frequencies
Answer excerpt:
# ORCA manual KG answer

## Question

isotope mass specification in coordinate block: "Element x y z isotope" where isotope is mass; also atomic mass in %basis NewGTO or basis block; how to change mass of an element in ORCA input for frequencies

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: coordinate. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] basis block @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0
%basis
NewGTO

## [Conceptual context] NewGTO @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
using NewGTO (see *Assigning Basis Functions to an Element*).

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Select a built-in ORCA basis set by family and element range: outline of natively implemented basis sets from various families, like the Karlsruhe def2 and correlation consistent basis sets, and list which elements are covered by each. If an ECP is necessary for heavy elements, it is documented in the respective table entries and invoked by default if the basis is selected in the simple input or via the basis keyword in the %basis block.
- [SyntaxOption] ano-pVTZ: ! ano-pVTZ Conv TightSCF CCSD(T)
- [SyntaxOption] RI-AO: This is done via the "RI-AO" keyword:  
! ano-pVTZ cc-pVTZ/JK RI-AO Conv TightSCF AO-CCSD(T)
- [SyntaxOption] AO-CCSD(T): !
...CONTENT_TRUNCATED...
0
O 1 0 0 1.2 0 0
H 1 2 0 1.1 120 0
H 1 2 3 1.1 120 180
- [TemplateVariable] charge_multiplicity: * int 0 1

## [SyntaxOption] NewGTO @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0
```\n*int 0 1\nC 0 0 0 0.00 0.0 0.00\nAddGTO\nD 1\n1 1.0 1.0\nend\nO 1 0 0 1.13 0.0 0.00\nNewGTO\n"6-311G"\nD 1\n1 1.2 1.0\nend\n*\n```

## [SyntaxParameter] "def2-TZVP" @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
%basis NewGTO S "def2-TZVP" end

## [SyntaxPattern] H: NewGTO S 1 1 1e6 1 end NewAuxJGTO S 1 1 2e6 1 end @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0
H: NewGTO S 1 1 1e6 1 end NewAuxJGTO S 1 1 2e6 1␣\n,→end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:206c8576c29c0f1e
- concept:7c223293cc363e73
- section:4bf33c71f0c7fd50
- option:7c223293cc363e73
- param:75d4c370add76f86
- pattern:9719c7220c2ec4dd
- pattern:ac7bffe8f32c4f2a: simple-input basis keyword selection | SyntaxPattern | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
- option:84c537034777bfe3: def2-TZVP | SyntaxOption | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: basis, newgto, coordinate
- matched: newgto, basis
- missing: coordinate
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:7c223293cc363e73: NewGTO
- concept:206c8576c29c0f1e: basis block
- param:75d4c370add76f86: "def2-TZVP"
- pattern:ac7bffe8f32c4f2a: simple-input basis keyword selection

Sources:
{
  "citations": [
    {
      "uid": "concept:206c8576c29c0f1e"
    },
    {
      "uid": "concept:7c223293cc363e73"
    },
    {
      "uid": "section:4bf33c71f0c7fd50"
    },
    {
      "uid": "option:7c223293cc363e73"
    },
    {
      "uid": "param:75d4c370add76f86"
    },
    {
      "uid": "pattern:9719c7220c2ec4dd"
    },
    {
      "uid": "pattern:ac7bffe8f32c4f2a",
      "name": "simple-input basis keyword selection",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:84c537034777bfe3",
      "name": "def2-TZVP",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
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
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "basis",
      "newgto",
      "coordinate"
    ],
    "matched": [
      "newgto",
      "basis"
    ],
    "missing": [
      "coordinate"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:7c223293cc363e73",
      "name": "NewGTO",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0",
      "matched_literals": [
        "newgto"
      ]
    },
    {
      "uid": "concept:206c8576c29c0f1e",
      "name": "basis block",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.1 Input Blocks / ORCA_manual_6_1_0",
      "matched_literals": [
        "basis"
      ]
    },
    {
      "uid": "param:75d4c370add76f86",
      "name": "\"def2-TZVP\"",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:ac7bffe8f32c4f2a",
      "name": "simple-input basis keyword selection",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175618_a2bd241f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175618_a2bd241f/answer.md
Question: "Input of Coordinates" section: how is an isotope or atomic mass specified for an atom; is there a 4th field after xyz coordinates for mass, or an "isotope" keyword, or "M" marker; what is the exact format for specifying deuterium mass 2.0 on a hydrogen atom
Answer excerpt:
# ORCA manual KG answer

## Question

"Input of Coordinates" section: how is an isotope or atomic mass specified for an atom; is there a 4th field after xyz coordinates for mass, or an "isotope" keyword, or "M" marker; what is the exact format for specifying deuterium mass 2.0 on a hydrogen atom

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- - Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is consid...

Exact canonical literal coverage: partial; missing: 4th. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] isotope @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
isotope

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] While this can be influenced later through the orca\_vib routine (see Section *Isotope Shifts...: While this can be influenced later through the orca\_vib routine (see Section *Isotope Shifts...
- [SyntaxCommand] !Mass2016: This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.
- [TemplateVariable] Coordinate block atoms: C 0 0 0 0.0000 0 0
C 1 0 0 1.2160 0 0
H 1 2 0 1.083 180 0
H 2 1 3 1.083 180 0
- [SyntaxParameter] 8192: %maxcore 8192 -
...CONTENT_TRUNCATED...
rtain element.

## [SyntaxOption] Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0
Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes instead of atomic weights

## [SyntaxPattern] nuclei = all O { aiso, adip, fgrad, shift, ist=17 } @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0
``` 
%eprnmr
nuclei = all O { aiso, adip, fgrad, shift, ist=17 }
end
```

## [SyntaxOption] %MaxCore @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.5 Out of Memory (OOM) / ORCA_manual_6_1_0
A typical error message that occurs if %MaxCore is not given or if insufficient memory is available for the calculation to proceed is Please increase MaxCore. Note: MaxCore is given in MB and is the amount of maximum memory to allocate PER PROCESSING CORE!

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:12ebc4a65f671aca
- concept:a8b1c31fc8c4c565
- section:848837f86ae8a588
- command:6de15fe01fd9c723
- option:5e46804b01ff8e3b
- pattern:1ae884e0c2829da5
- option:02b608d4ed589401
- block:bb2095243d57b0bf: %FREQ | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- - Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is consid...

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: 4th, isotope
- matched: isotope
- missing: 4th
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:a8b1c31fc8c4c565: isotope
- command:6de15fe01fd9c723: !Mass2016
- section:848837f86ae8a588: Same-section syntax evidence
- option:02b608d4ed589401: %MaxCore

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:12ebc4a65f671aca"
    },
    {
      "uid": "concept:a8b1c31fc8c4c565"
    },
    {
      "uid": "section:848837f86ae8a588"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "option:5e46804b01ff8e3b"
    },
    {
      "uid": "pattern:1ae884e0c2829da5"
    },
    {
      "uid": "option:02b608d4ed589401"
    },
    {
      "uid": "block:bb2095243d57b0bf",
      "name": "%FREQ",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "workflowstep:12ebc4a65f671aca",
      "statement": "- Since ORCA 4.2, an additional term, called \"4th-order doubles-triples correction\" is consid...",
      "name": "- Since ORCA 4.2, an additional term, called \"4th-order doubles-triples correction\" is consid...",
      "kind": "WorkflowStep",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.2 Basic Usage / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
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
      "4th",
      "isotope"
    ],
    "matched": [
      "isotope"
    ],
    "missing": [
      "4th"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:a8b1c31fc8c4c565",
      "name": "isotope",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0",
      "matched_literals": [
        "isotope"
      ]
    },
    {
      "uid": "command:6de15fe01fd9c723",
      "name": "!Mass2016",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:848837f86ae8a588",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:02b608d4ed589401",
      "name": "%MaxCore",
      "kind": "SyntaxOption",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.5 Out of Memory (OOM) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175658_58d9c1ff/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175658_58d9c1ff/answer.md
Question: Does ORCA use a special element symbol format for isotopes in xyz coordinates such as writing "H" with an appended mass number in parentheses or braces, or the element symbol followed by a star, or is there a %coords block with an "Mass" attribute per atom; exact token how to attach mass 2 to one hydrogen
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA use a special element symbol format for isotopes in xyz coordinates such as writing "H" with an appended mass number in parentheses or braces, or the element symbol followed by a star, or is there a %coords block with an "Mass" attribute per atom; exact token how to attach mass 2 to one hydrogen

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] MASS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0
MASS

## [Conceptual context] - | Coords @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
- | Coords

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] %coords @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
the specification of the coordinates, total charge, and spin multiplicity for the system, either with a %coords block

## [SyntaxBlock] [COORDS] ... [END] @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
Missing geometry:  
You must have a [COORDS] ... [END] block in your input

## [SyntaxOption] Coords @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
"Coords": [0.0,0.0,0.0]

## [SyntaxCommand] !Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:d90ccffa01275a7a
- workflowstep:98e17b50b1545413
- block:1c790099e03a8655
- block:9bc2ef509436fda8
- option:fb1b8c2e2fd04e6d
- command:6de15fe01fd9c723
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- pattern:16632058d3c2a1e8: Dummy atom symbol definition | SyntaxPattern | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.3 Special definitions / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: coords, mass
- matched: coords, mass
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- workflowstep:98e17b50b1545413: - | Coords
- environmentvariable:d90ccffa01275a7a: MASS
- block:9bc2ef509436fda8: [COORDS] ... [END]
- block:1c790099e03a8655: %coords

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:d90ccffa01275a7a"
    },
    {
      "uid": "workflowstep:98e17b50b1545413"
    },
    {
      "uid": "block:1c790099e03a8655"
    },
    {
      "uid": "block:9bc2ef509436fda8"
    },
    {
      "uid": "option:fb1b8c2e2fd04e6d"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:16632058d3c2a1e8",
      "name": "Dummy atom symbol definition",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.3 Special definitions / ORCA_manual_6_1_0"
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
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "coords",
      "mass"
    ],
    "matched": [
      "coords",
      "mass"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "workflowstep:98e17b50b1545413",
      "name": "- | Coords",
      "kind": "WorkflowStep",
      "source": "9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0",
      "matched_literals": [
        "coords"
      ]
    },
    {
      "uid": "environmentvariable:d90ccffa01275a7a",
      "name": "MASS",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0",
      "matched_literals": [
        "mass"
      ]
    },
    {
      "uid": "block:9bc2ef509436fda8",
      "name": "[COORDS] ... [END]",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:1c790099e03a8655",
      "name": "%coords",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175816_b8c05f48/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175816_b8c05f48/answer.md
Question: In the ORCA Cartesian coordinate block "* xyz", what is the exact syntax for specifying an atomic mass different from the default isotope? Is it the fourth field written as a decimal, or the fourth field as an integer mass number, or is the mass given with a leading "M" character, e.g. "H 0 0 1 M 2.014" or "H 0 0 1 2"? Show the exact literal format from the "Input of Coordinates" section 2.2.
Answer excerpt:
# ORCA manual KG answer

## Question

In the ORCA Cartesian coordinate block "* xyz", what is the exact syntax for specifying an atomic mass different from the default isotope? Is it the fourth field written as a decimal, or the fourth field as an integer mass number, or is the mass given with a leading "M" character, e.g. "H 0 0 1 M 2.014" or "H 0 0 1 2"? Show the exact literal format from the "Input of Coordinates" section 2.2.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## coordinate: [Concept] coordinate @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0
coordinate

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:f5d7aa3ba4929cc1
- pattern:ae271edfca55923c: Moessbauer quadrupole splitting parameter (proper coordinate system) | SyntaxPattern | 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
- pattern:7e139271de5b038e: *xyz coordinate syntax | SyntaxPattern | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
- templatevar:d2380398c7dd804b: {B 1 0 C} | TemplateVariable | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0
- warning:7c87e9279cfa8be5: Do not mix coordinate systems for derivatives | Warning | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
- usecase:1e6ed03af22efc73: Configure excited-state dynamics coordinate handling | UseCase | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern | SyntaxPattern | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- pattern:a7549a45ef5ae038: * xyzfile <filename> | SyntaxPattern | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: coordinate
- matched: coordinate
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- concept:f5d7aa3ba4929cc1: coordinate

### Related alternatives

- pattern:ae271edfca55923c: Moessbauer quadrupole splitting parameter (proper coordinate system)
- pattern:7e139271de5b038e: *xyz coordinate syntax
- templatevar:d2380398c7dd804b: {B 1 0 C}
- warning:7c87e9279cfa8be5: Do not mix coordinate systems for derivatives

Sources:
{
  "citations": [
    {
      "uid": "concept:f5d7aa3ba4929cc1"
    },
    {
      "uid": "pattern:ae271edfca55923c",
      "name": "Moessbauer quadrupole splitting parameter (proper coordinate system)",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7e139271de5b038e",
      "name": "*xyz coordinate syntax",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:d2380398c7dd804b",
      "name": "{B 1 0 C}",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0"
    },
    {
      "uid": "warning:7c87e9279cfa8be5",
      "name": "Do not mix coordinate systems for derivatives",
      "kind": "Warning",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:1e6ed03af22efc73",
      "name": "Configure excited-state dynamics coordinate handling",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1bba026a60
...CONTENT_TRUNCATED...
ral; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "concept:f5d7aa3ba4929cc1",
      "name": "coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0",
      "matched_literals": [
        "coordinate"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:ae271edfca55923c",
      "name": "Moessbauer quadrupole splitting parameter (proper coordinate system)",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7e139271de5b038e",
      "name": "*xyz coordinate syntax",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:d2380398c7dd804b",
      "name": "{B 1 0 C}",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.3 ScanTS option / ORCA_manual_6_1_0"
    },
    {
      "uid": "warning:7c87e9279cfa8be5",
      "name": "Do not mix coordinate systems for derivatives",
      "kind": "Warning",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175825_d763a5a4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_175825_d763a5a4/answer.md
Question: "*xyz coordinate syntax" pattern from troubleshooting section 1.7.4: show the full content and any mention of atomic mass isotope fourth column in the xyz coordinate line
Answer excerpt:
# ORCA manual KG answer

## Question

"*xyz coordinate syntax" pattern from troubleshooting section 1.7.4: show the full content and any mention of atomic mass isotope fourth column in the xyz coordinate line

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Error: Missing keyword in <BLOCK_NAME> block Missing keyword : <KEYWORD> @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
```
Error: Missing keyword in <BLOCK_NAME> block
Missing keyword : <KEYWORD>
```

## [SyntaxBlock] *xyz @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
using the *xyz coordinate syntax

## [SyntaxPattern] Moessbauer quadrupole splitting parameter (proper coordinate system) @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
Moessbauer quadrupole splitting parameter (proper coordinate system)

## [TemplateVariable] <KEYWORD> @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
UNRECOGNIZED OR DUPLICATED KEYWORD(S) IN SIMPLE INPUT LINE
<KEYWORD>

## [SyntaxBlock] * xyz @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0
Code block: `* xyz 0 1 O ... H ... H ... *`

## [SyntaxPattern] * xyz charge multiplicity @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
coordinate input forms such as * xyz charge mult, *xyz, *xyzfile

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:d46d9432d5d087e1
- block:82363d0e41b92717
- pattern:ae271edfca55923c
- templatevar:a616c1d3073bfb0a
- block:4b12deca195336e3
- pattern:58ef1fff1aab095f
- pattern:0ae5c6d3ff85f671: *xyz coordinate block | SyntaxPattern | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- templatevar:ddfea2faf09af73f: *xyzfile | TemplateVariable | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:d46d9432d5d087e1"
    },
    {
      "uid": "block:82363d0e41b92717"
    },
    {
      "uid": "pattern:ae271edfca55923c"
    },
    {
      "uid": "templatevar:a616c1d3073bfb0a"
    },
    {
      "uid": "block:4b12deca195336e3"
    },
    {
      "uid": "pattern:58ef1fff1aab095f"
    },
    {
      "uid": "pattern:0ae5c6d3ff85f671",
      "name": "*xyz coordinate block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:ddfea2faf09af73f",
      "name": "*xyzfile",
      "kind": "TemplateVariable",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_180222_9526a6d0/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_20260911_013012_cb2b144a/artifacts/evidence/kg_queries/20260910_180222_9526a6d0/answer.md
Question: ORCA manual section 2.2 Input of Coordinates: the complete atom line format for Cartesian coordinates, including the optional atomic mass field. Show the exact grammar like "Element x y z [M mass]" or the presence of an isotope integer after coordinates
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA manual section 2.2 Input of Coordinates: the complete atom line format for Cartesian coordinates, including the optional atomic mass field. Show the exact grammar like "Element x y z [M mass]" or the presence of an isotope integer after coordinates

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Section] 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=example_to_section | path: 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 -[DOCUMENTED_IN]-> !Mass2016 (SyntaxCommand) | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | path: 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0... | adaptive: fallback_same_section_support | same section: !Mass2016 (SyntaxCommand); ! STO-3G NumFreq (SyntaxPattern) | excerpt: 
[Section] 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=example_to_section | path: 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 -[DOCUMENTED_IN]-> ! STO-3G NumFreq (SyntaxPattern) | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | path: 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0... | adaptive: fallback_same_section_support | same section: !Mass2016 (SyntaxCommand); ! STO-3G NumFreq (SyntaxPattern) | excerpt: 
[Section] 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from
...CONTENT_TRUNCATED...
from external files / ORCA_manual_6_1_0 | template=example_to_section | path: 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0 -[DOCUMENTED_IN]-> ! keywords (TemplateVariable) | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0 | path: 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading... | adaptive: fallback_same_section_support | same section: ! keywords (SyntaxCommand); ! keywords (TemplateVariable) | excerpt:

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:848837f86ae8a588
- section:d9fedef231d17661
- section:1bef8440e5bc6b10: 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0 | Section | 2 Essential Calculation Elements > 2.2 Input of Coordinates > 2.2.5 Mixing internal and Cartesian coordinates > ORCA_manual_6_1_0
- section:a13c66fffa9c47cf: 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0 | Section | 2 Essential Calculation Elements > 2.2 Input of Coordinates > 2.2.1 Reading coordinates from the input file > ORCA_manual_6_1_0
- command:6de15fe01fd9c723: !Mass2016 | SyntaxCommand | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- pattern:df12672cf0eed57b: ! STO-3G NumFreq | SyntaxPattern | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- command:896224b098376ef8: ! keywords | SyntaxCommand | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0
- templatevar:896224b098376ef8: ! keywords | TemplateVariable | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "section:848837f86ae8a588"
    },
    {
      "uid": "section:d9fedef231d17661"
    },
    {
      "uid": "section:1bef8440e5bc6b10",
      "name": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "2 Essential Calculation Elements > 2.2 Input of Coordinates > 2.2.5 Mixing internal and Cartesian coordinates > ORCA_manual_6_1_0"
    },
    {
      "uid": "section:a13c66fffa9c47cf",
      "name": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "2 Essential Calculation Elements > 2.2 Input of Coordinates > 2.2.1 Reading coordinates from the input file > ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6de15fe01fd9c723",
      "name": "!Mass2016",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:df12672cf0eed57b",
      "name": "! STO-3G NumFreq",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:896224b098376ef8",
      "name": "! keywords",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:896224b098376ef8",
      "name": "! keywords",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.2 Reading coordinates from external files / ORCA_manual_6_1_0"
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
    "section_group_count": 4
  }
}

