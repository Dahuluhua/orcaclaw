## output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131338_596aac3d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131338_596aac3d/answer.md
Question: How to specify isotopes (deuterium) on specific atoms for a frequency/thermochemistry calculation in ORCA, and how is the isotopic mass specified in the coordinate/geometry input to compute isotope effects on free energy?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify isotopes (deuterium) on specific atoms for a frequency/thermochemistry calculation in ORCA, and how is the isotopic mass specified in the coordinate/geometry input to compute isotope effects on free energy?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Concept] list of specific atoms @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.12 orca__exportbasis / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: list of specific atoms -[SUPPORTS]-> orca_exportbasis (Program) [bridge] ; orca_exportbasis -[SUPPORTS]-> ECP basis set (Concept) [bridge] | Optional list of elements to restrict basis-set export to selected atoms. | path: list of specific atoms -[SUPPORTS]-> orca_exportbasis (Program) [bridge] ; orca_exportbasis -[SUPPORTS]-> ECP basis set (Concept)... | adaptive: expanded_to_second_hop | same section: atom list (TemplateVariable) | excerpt: The orca\_exportbasis utility program prints out the basis sets used by ORCA. It requires the name of the basis set as specified in the ORCA input line....
[Concept] list of specific atoms @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.12 orca__exportbasis / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: list of specific atoms -[REFINES]-> List (Concept) [bridge] ; List -[REFINES]-> atom list (TemplateVariable) [bridge] | Optional list of elements to restrict basis-set export to selected atoms. | path: list of specific atoms -[REFINES]-> List (Concept) [bridge] ; List -[REFINES]-> atom list (TemplateVariable) [bridge] | same section... | adaptive: expanded_to_second_hop | same section: atom list (TemplateVariable) | excerpt: The orca\_exportbasis utility program prints out the basis sets used by ORCA. It requires the name of the basis set as specified in the ORCA input line....
[UseCase] AMatrix true AMatrixNuc 0, 2 If requested, one can specify isotopes for the calculat
...CONTENT_TRUNCATED...
isotopes for the calculations | source excerpt: In a first step, SOC contributions will be computed for any level of theory that is available ```... | adaptive: fallback_evidence_neighbors | excerpt: In a first step, SOC contributions will be computed for any level of theory that is available ``` ---------------------------------- QDPT WITH...
[TemplateVariable] atom list @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.12 orca__exportbasis / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: atom list -[REFINES]-> List (Concept) [bridge] ; List -[REFINES]-> list of specific atoms (Concept) [bridge] | Optional list of specific atoms or elements to export. | path: atom list -[REFINES]-> List (Concept) [bridge] ; List -[REFINES]-> list of specific atoms (Concept) [bridge] | same section also has: list of specific... | adaptive: expanded_to_second_hop | same section: list of specific atoms (Concept) | excerpt: The orca\_exportbasis utility program prints out the basis sets used by ORCA. It requires the name of the basis set as specified in the ORCA input line....

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:5242572953b27549
- usecase:6353c15e6a626575
- templatevar:bc92551c654dd204
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- program:539db1c6411a4662: orca_exportbasis | Program | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
- concept:10ae9fc7d453b0dd: List | Concept | 2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.3 Options available in the %frag input block / ORCA_manual_6_1_0
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "concept:5242572953b27549"
    },
    {
      "uid": "usecase:6353c15e6a626575"
    },
    {
      "uid": "templatevar:bc92551c654dd204"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "program:539db1c6411a4662",
      "name": "orca_exportbasis",
      "kind": "Program",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:10ae9fc7d453b0dd",
      "name": "List",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.3 Options available in the %frag input block / ORCA_manual_6_1_0"
    },
    {
      "uid": "program:a753c3945400cd54",
      "name": "ORCA",
      "kind": "Program",
      "source": "1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0"
    },
    {
      "uid": "recommendation:d6488d0964249e56",
      "name": "Call serial ORCA with full path",
      "kind": "Recommendation",
      "source": "2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131348_f8302b8b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131348_f8302b8b/answer.md
Question: How to specify atomic masses or isotopes in the geometry input (M mass field after coordinates) and the %freq block Isotopes keyword, for computing vibrational frequencies and thermochemistry with deuterium (mass 2.01410178) substituted on selected atoms?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify atomic masses or isotopes in the geometry input (M mass field after coordinates) and the %freq block Isotopes keyword, for computing vibrational frequencies and thermochemistry with deuterium (mass 2.01410178) substituted on selected atoms?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: isotopes. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The use of vibrational frequency calculations is fairly simple: @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
The use of vibrational frequency calculations is fairly simple:

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! Freq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxCommand] !def2-SVP Opt Freq @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
!def2-SVP Opt Freq

## [SyntaxPattern] ! OPT RHF STO-3G TightSCF SmallPrint Freq @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
``` ! OPT RHF STO-3G TightSCF SmallPrint Freq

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

- workflowstep:8b638ffb520d16f1
- command:ba28612b2c09d451
- command:3092f000a0c8ab5f
- command:9451f4dd14b598c2
- pattern:c179d3733d5164b5
- command:6de15fe01fd9c723
- command:73657df2dca5dbff: !BP86 | SyntaxCommand | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0
- pattern:7f4f14ee5b0f71af: %freq Restart true ... end | SyntaxPattern | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: freq, isotopes
- matched: freq
- missing: isotopes
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:ba28612b2c09d451: ! Freq
- command:3092f000a0c8ab5f: !BP86 Freq
- command:9451f4dd14b598c2: !def2-SVP Opt Freq
- pattern:c179d3733d5164b5: ! OPT RHF STO-3G TightSCF SmallPrint Freq

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:8b638ffb520d16f1"
    },
    {
      "uid": "command:ba28612b2c09d451"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "command:9451f4dd14b598c2"
    },
    {
      "uid": "pattern:c179d3733d5164b5"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "command:73657df2dca5dbff",
      "name": "!BP86",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:7f4f14ee5b0f71af",
      "name": "%freq Restart true ... end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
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
      "freq",
      "isotopes"
    ],
    "matched": [
      "freq"
    ],
    "missing": [
      "isotopes"
    ],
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
      "uid": "command:3092f000a0c8ab5f",
      "name": "!BP86 Freq",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9451f4dd14b598c2",
      "name": "!def2-SVP Opt Freq",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:c179d3733d5164b5",
      "name": "! OPT RHF STO-3G TightSCF SmallPrint Freq",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131359_23994604/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_131359_23994604/answer.md
Question: In the vibrational frequency section about mass dependencies, how exactly are user-specified atomic masses / isotopes given? Show the format for specifying a deuterium mass on a specific atom (e.g. using the mass column in the geometry or a %freq Isotopes block).
Answer excerpt:
# ORCA manual KG answer

## Question

In the vibrational frequency section about mass dependencies, how exactly are user-specified atomic masses / isotopes given? Show the format for specifying a deuterium mass on a specific atom (e.g. using the mass column in the geometry or a %freq Isotopes block).

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: isotopes. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The use of vibrational frequency calculations is fairly simple: @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
The use of vibrational frequency calculations is fairly simple:

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! Freq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxBlock] %FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%FREQ

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxCommand] !def2-SVP Opt Freq @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
!def2-SVP Opt Freq

## [SyntaxPattern] %freq XTBVPT2 False end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.2 Overtones, Combination Bands and Near IR Spectra via NEARIR / ORCA_manual_6_1_0
%freq XTBVPT2 False end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:8b638ffb520d16f1
- command:ba28612b2c09d451
- block:bb2095243d57b0bf
- command:3092f000a0c8ab5f
- command:9451f4dd14b598c2
- pattern:75e41e19accab328
- command:73657df2dca5dbff: !BP86 | SyntaxCommand | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0
- pattern:891287490b572656: %freq QuasiRRHO false / CutOffFreq <value> / end | SyntaxPattern | 4 Structure and Reactivity / 4.8 Thermochemistry / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: freq, isotopes
- matched: freq
- missing: isotopes
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:bb2095243d57b0bf: %FREQ
- command:3092f000a0c8ab5f: !BP86 Freq
- command:ba28612b2c09d451: ! Freq
- command:9451f4dd14b598c2: !def2-SVP Opt Freq

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:8b638ffb520d16f1"
    },
    {
      "uid": "command:ba28612b2c09d451"
    },
    {
      "uid": "block:bb2095243d57b0bf"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "command:9451f4dd14b598c2"
    },
    {
      "uid": "pattern:75e41e19accab328"
    },
    {
      "uid": "command:73657df2dca5dbff",
      "name": "!BP86",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:891287490b572656",
      "name": "%freq QuasiRRHO false / CutOffFreq <value> / end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.8 Thermochemistry / ORCA_manual_6_1_0"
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
      "freq",
      "isotopes"
    ],
    "matched": [
      "freq"
    ],
    "missing": [
      "isotopes"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:bb2095243d57b0bf",
      "name": "%FREQ",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "command:3092f000a0c8ab5f",
      "name": "!BP86 Freq",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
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
      "uid": "command:9451f4dd14b598c2",
      "name": "!def2-SVP Opt Freq",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_132532_d6b43f0b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_132532_d6b43f0b/answer.md
Question: How are isotopes specified in the ORCA coordinate input? Show the exact syntax for specifying a deuterium atom (mass 2) in a * xyz geometry block, e.g. whether to use the element symbol D, or H with a mass column, or a separate isotope specification like Isotopes or Mass2016 with an explicit atom list.
Answer excerpt:
# ORCA manual KG answer

## Question

How are isotopes specified in the ORCA coordinate input? Show the exact syntax for specifying a deuterium atom (mass 2) in a * xyz geometry block, e.g. whether to use the element symbol D, or H with a mass column, or a separate isotope specification like Isotopes or Mass2016 with an explicit atom list.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] geometry @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
geometry

## [Conceptual context] 4.1 Geometry Optimizations @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.11 Optimization FAQs / ORCA_manual_6_1_0
4.1 Geometry Optimizations

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0
Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes instead of atomic weights

## [SyntaxCommand] ! HF pcSseg-1 Mass2016 Bohrs @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n! HF pcSseg-1 Mass2016 Bohrs\n*xyz 0 1\n...

## [SyntaxCommand] !Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.

## [SyntaxParameter] Geometry @ 9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0
{
"Geometry": {
"Coordinates": {

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 16
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:ed7daeb157cd9b31
- concept:f69c72ca9c676e7a
- option:5e46804b01ff8e3b
- command:4509dd8d760bcf9f
- command:6de15fe01fd9c723
- param:ed7daeb157cd9b31
- option:bfc575b1c0977ccd: Bohrs | SyntaxOption | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0
- pattern:d2efb71ef8cf7e88: atom coordinate line with parameter references | SyntaxPattern | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: mass2016, geometry
- matched: mass2016, geometry
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:5e46804b01ff8e3b: Mass2016
- concept:ed7daeb157cd9b31: geometry
- command:4509dd8d760bcf9f: ! HF pcSseg-1 Mass2016 Bohrs
- option:bfc575b1c0977ccd: Bohrs

Sources:
{
  "citations": [
    {
      "uid": "concept:ed7daeb157cd9b31"
    },
    {
      "uid": "concept:f69c72ca9c676e7a"
    },
    {
      "uid": "option:5e46804b01ff8e3b"
    },
    {
      "uid": "command:4509dd8d760bcf9f"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "param:ed7daeb157cd9b31"
    },
    {
      "uid": "option:bfc575b1c0977ccd",
      "name": "Bohrs",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:d2efb71ef8cf7e88",
      "name": "atom coordinate line with parameter references",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 16,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "mass2016",
      "geometry"
    ],
    "matched": [
      "mass2016",
      "geometry"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:5e46804b01ff8e3b",
      "name": "Mass2016",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0",
      "matched_literals": [
        "mass2016"
      ]
    },
    {
      "uid": "concept:ed7daeb157cd9b31",
      "name": "geometry",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0",
      "matched_literals": [
        "geometry"
      ]
    },
    {
      "uid": "command:4509dd8d760bcf9f",
      "name": "! HF pcSseg-1 Mass2016 Bohrs",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:bfc575b1c0977ccd",
      "name": "Bohrs",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_132738_6e0d71f1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chlorides_sn1_solvolysis_20260910_211216_51ecac21/artifacts/evidence/kg_queries/20260910_132738_6e0d71f1/answer.md
Question: What is the exact syntax for specifying an atomic mass or isotope in the ORCA 6 coordinate input? Specifically, how does the Mass dependencies section of the Vibrational Frequencies chapter show specifying a custom isotope mass on an atom, including the exact coordinate line format (e.g. trailing mass, M flag, or H(2) notation)?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact syntax for specifying an atomic mass or isotope in the ORCA 6 coordinate input? Specifically, how does the Mass dependencies section of the Vibrational Frequencies chapter show specifying a custom isotope mass on an atom, including the exact coordinate line format (e.g. trailing mass, M flag, or H(2) notation)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: h2. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The following file (let's call it *filename.json*) is a json file for H\_2 molecule with STO-...: The following file (let's call it *filename.json*) is a json file for H\_2 molecule with STO-...
- [SyntaxOption] CoordinateUnits: "CoordinateUnits": "Angs"
- [SyntaxOption] Coords: "Coords": [0.0,0.0,0.0]
- [SyntaxOption] Coefficients: "Coefficients": [0.1543289707029839,0.5353281424384732,0.44463454202535485]
- [SyntaxOption] Exponents: "Exponents": [3.42525091,0.62391373,0.1688554]
- [SyntaxOption] NuclearCharge: "NuclearCharge": 1.0
- [SyntaxCommand] orca_2json filename.json -gbw: running then the command orca_2json filename.json -gbw should create a gbw file that ORCA can read.
- [SyntaxParameter] filename.json: The following file (let's call it filename.json) is a json file for H_2 molecule with STO-3G basis set.

## [SyntaxPattern] Angular momentum h basis functions @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
Angular momentum h (l = 5) .
...CONTENT_TRUNCATED...
SV SlowConv\nStepEnd\nReadMOs(1);\nNewStep\n! B3LYP NoRI TZVP TightSCF\n%scf GuessMode CMatrix end\nStepEnd\nEndRun\n```

## [SyntaxPattern] H 1 2 3 1.1 120 180 @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
H 1 2 3 1.1 120 180

## [SyntaxPattern] H 1 2 0 1.10 120.0 0.00 @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0
H 1 2 0 1.10 120.0 0.00

## [ExampleTemplate] orca_2json JSON-to-GBW import command @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
The program is called as a standalone via command line. orca_2json BaseName.json -gbw ... running then the command orca_2json filename.json -gbw should create a gbw file that ORCA can read.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:1a5de055736c16a6
- pattern:687ed63c9bede0e0
- pattern:26387b6600f08cb4
- pattern:e105f5a5805493eb
- pattern:35f77d73128b98b2
- example:e2ccc9fa61b0f724
- example:8698e13887ad4d5f: orca_2json JSON-to-GBW conversion command | ExampleTemplate | 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
- block:7cf1a173925a5810: %compound | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: h2
- matched: none
- missing: h2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- pattern:687ed63c9bede0e0: Angular momentum h basis functions
- pattern:26387b6600f08cb4: *xyz -2 2
- section:1a5de055736c16a6: Same-section syntax evidence
- pattern:e105f5a5805493eb: H 1 2 3 1.1 120 180

Sources:
{
  "citations": [
    {
      "uid": "section:1a5de055736c16a6"
    },
    {
      "uid": "pattern:687ed63c9bede0e0"
    },
    {
      "uid": "pattern:26387b6600f08cb4"
    },
    {
      "uid": "pattern:e105f5a5805493eb"
    },
    {
      "uid": "pattern:35f77d73128b98b2"
    },
    {
      "uid": "example:e2ccc9fa61b0f724"
    },
    {
      "uid": "example:8698e13887ad4d5f",
      "name": "orca_2json JSON-to-GBW conversion command",
      "kind": "ExampleTemplate",
      "source": "9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7cf1a173925a5810",
      "name": "%compound",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "h2"
    ],
    "matched": [],
    "missing": [
      "h2"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "pattern:687ed63c9bede0e0",
      "name": "Angular momentum h basis functions",
      "kind": "SyntaxPattern",
      "source": "9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:26387b6600f08cb4",
      "name": "*xyz -2 2",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1a5de055736c16a6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e105f5a5805493eb",
      "name": "H 1 2 3 1.1 120 180",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    }
  ]
}

