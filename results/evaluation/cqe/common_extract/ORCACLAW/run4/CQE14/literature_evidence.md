## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180641_5d2de1bd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180641_5d2de1bd/answer.md
Question: How to run a CCSD numerical frequency (vibrational) calculation in ORCA, including NumFreq and isotope/mass specification for deuterium?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a CCSD numerical frequency (vibrational) calculation in ORCA, including NumFreq and isotope/mass specification for deuterium?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.
- Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is considered in open-shell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false end

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CCSD @ 10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0
CCSD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization ... ! NumFreq ... %freq PARTIAL_Hess {0 1 2}
- [SyntaxOption] %LJCoefficients: %LJCoefficients "temp.LJ" # file with the Lennard Jones coefficients for dispersion interaction obtained from last QM/MM run
- [SyntaxOption] %pointcharges: %pointcharges "temp.pc" # file with the point charges for electrostatic interaction obtained from last QM/MM run
- [S
...CONTENT_TRUNCATED...
y / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq
%LJCoefficients "temp.LJ" # file with the Lennard Jones
coefficients for dispersion interaction
obtained from last QM/MM run
%pointcharges "temp.pc" # file with the point charges for
electrostatic interaction
obtained from last QM/MM run

%freq
PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make
the boundary to the MM-system
end
end

## [SyntaxPattern] Numerical second-derivative evaluation for E/E and E/A pairs @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.4 Hybrid Hessian / ORCA_manual_6_1_0
In a second step the second derivative elements between pairs E/E and E/A are calculated numerically as in a numerical frequency calculation:

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:df91918d7629f8ca
- usecase:ce7c7c3092ce4305
- environmentvariable:78ff2ba93196ee8e
- section:77734d9396e8ae28
- command:9ff7b1a7a67e18fb
- pattern:cc3edf606feb3cf2
- pattern:b97d3c84a163fa70
- pattern:faf2e0f9d6405c26

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.
- Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is considered in open-shell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false end

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: ccsd, numfreq
- matched: numfreq, ccsd
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- environmentvariable:78ff2ba93196ee8e: CCSD
- section:77734d9396e8ae28: Same-section syntax evidence
- pattern:cc3edf606feb3cf2: ! AUTOCI-CCSD NumFreq

Sources:
{
  "citations": [
    {
      "uid": "concept:df91918d7629f8ca"
    },
    {
      "uid": "usecase:ce7c7c3092ce4305"
    },
    {
      "uid": "environmentvariable:78ff2ba93196ee8e"
    },
    {
      "uid": "section:77734d9396e8ae28"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "pattern:cc3edf606feb3cf2"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "pattern:faf2e0f9d6405c26"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:df91918d7629f8ca",
      "statement": "Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.",
      "name": "open-shell DLPNO-CCSD(T)",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "version_fields": []
    },
    {
      "uid": "usecase:ce7c7c3092ce4305",
      "statement": "Since ORCA 4.2, an additional term, called \"4th-order doubles-triples correction\" is considered in open-shell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false end",
      "name": "Reproduce older open-shell CCSD(T) results",
      "kind": "UseCase",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Mode
...CONTENT_TRUNCATED...
"numfreq"
    ],
    "matched": [
      "numfreq",
      "ccsd"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:9ff7b1a7a67e18fb",
      "name": "! NumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
      ]
    },
    {
      "uid": "environmentvariable:78ff2ba93196ee8e",
      "name": "CCSD",
      "kind": "EnvironmentVariable",
      "source": "10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccsd"
      ]
    },
    {
      "uid": "section:77734d9396e8ae28",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:cc3edf606feb3cf2",
      "name": "! AUTOCI-CCSD NumFreq",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180711_a1fe62bf/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180711_a1fe62bf/answer.md
Question: How to specify atomic masses or isotopes (e.g. deuterium mass 2.014) for a specific atom in ORCA geometry input for frequency calculations?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify atomic masses or isotopes (e.g. deuterium mass 2.014) for a specific atom in ORCA geometry input for frequency calculations?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[WorkflowStep] Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes i... @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0 | template=content_local_enrichment | path: Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes i... -[USES_OPTION]-> Mass2016 (SyntaxOption) ; Mass2016 -[SUPPORTS]-> Masses used to compute the inertia tensor (Concept) [bridge] | Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes i... | path: Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes i...... | adaptive: expanded_to_second_hop | same section: Mass2016 (SyntaxOption) | excerpt: In the ORCA program package, the calculation of frequencies through the numerical or analytical Hessian is done via the orca\_numfreq module and the...
[SyntaxOption] Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0 | template=generic_content | path: Mass2016 -[SUPPORTS]-> Masses used to compute the inertia tensor (Concept) [bridge] ; Masses used to compute the inertia tensor -[REFINES]-> - The masses used to compute the inertia tensor are independent of the chosen isotopes! (WorkflowStep) | Use the latest (2016) atomic masses of the most abundant or most stable isotopes instead of atomic weights. | path: Mass2016 -[SUPPORTS]-> Masses used to compute the inertia tensor (Concept) [bridge] ; Masses used to... | adaptive: expanded_to_second_hop | same section: Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes i... (Workflo
...CONTENT_TRUNCATED...
t: In the ORCA program package, the calculation of frequencies through the numerical or analytical Hessian is done via the orca\_numfreq module and the...
[WorkflowStep] - The masses used to compute the inertia tensor are independent of the chosen isotopes! @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0 | template=content_local_enrichment | path: - The masses used to compute the inertia tensor are independent of the chosen isotopes! -[REFINES]-> Masses used to compute the inertia tensor (Concept) ; Masses used to compute the inertia tensor -[SUPPORTS]-> Mass2016 (SyntaxOption) [bridge] | - The masses used to compute the inertia tensor are independent of the chosen isotopes! | path: - The masses used to compute the inertia tensor are independent of the chosen isotopes! -[REFINES]-> Masses used to... | adaptive: expanded_to_second_hop | same section: Masses used to compute the inertia tensor (Concept) | excerpt: Spin-rotation constant calculations are implemented using perturbation-dependent atomic orbitals following [698]. As given in eq. 34 of that reference, the...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:cf65bf3782e6cd1b
- option:5e46804b01ff8e3b
- workflowstep:5cfd9e8a3cd065da
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- concept:8f8ff9514f915b71: Masses used to compute the inertia tensor | Concept | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0
- concept:fc2ccb65641d7219: atomic masses | Concept | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:cf65bf3782e6cd1b"
    },
    {
      "uid": "option:5e46804b01ff8e3b"
    },
    {
      "uid": "workflowstep:5cfd9e8a3cd065da"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:8f8ff9514f915b71",
      "name": "Masses used to compute the inertia tensor",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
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
    },
    {
      "uid": "concept:fc2ccb65641d7219",
      "name": "atomic masses",
      "kind": "Concept",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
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


## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180722_d3a1d3cb/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180722_d3a1d3cb/answer.md
Question: How to specify a non-default isotope mass for an individual atom in the ORCA coordinate input block (geometry)? Is it the "M" mass column or isotope tag in the xyz block?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify a non-default isotope mass for an individual atom in the ORCA coordinate input block (geometry)? Is it the "M" mass column or isotope tag in the xyz block?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxPattern] *xyz coordinate block @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n*xyz 0 1\nO ...\n*\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxPattern] ORCA coordinate input block @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
* xyz 0 1 ... *

## [SyntaxPattern] * xyz <charge> <multiplicity> @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.5 An Orbital Selection Scheme for More Efficient Calculations of Excitation Spectra with MR-EOM / ORCA_manual_6_1_0
* xyz 0 1

## [SyntaxPattern] ORCA coordinate input block with no space variant @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
*xyz 0 2 ... *

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxPattern] * xyz -2 1 @ 5 Spectroscopy and Properties / 5.1. Population Analysis 717 / ORCA_manual_6_1_0
* xyz -2 1

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:0ae5c6d3ff85f671
- pattern:da422b9d35790bf1
- pattern:231c36d914b2321e
- pattern:85e90e8974e0699b
- pattern:1bba026a60dd5e39
- pattern:6b6d9a704226c1d2
- option:cfcd208495d565ef: 0 | SyntaxOption | 5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.3 Fitting of Experimental Spectra / ORCA_manual_6_1_0
- block:4a44f654f9e726ad: *XYZ 0 1 | SyntaxBlock | 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: xyz
- matched: xyz
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- pattern:0ae5c6d3ff85f671: *xyz coordinate block

### Related alternatives

- pattern:da422b9d35790bf1: ORCA coordinate input block
- pattern:231c36d914b2321e: * xyz <charge> <multiplicity>
- pattern:85e90e8974e0699b: ORCA coordinate input block with no space variant
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern

Sources:
{
  "citations": [
    {
      "uid": "pattern:0ae5c6d3ff85f671"
    },
    {
      "uid": "pattern:da422b9d35790bf1"
    },
    {
      "uid": "pattern:231c36d914b2321e"
    },
    {
      "uid": "pattern:85e90e8974e0699b"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "pattern:6b6d9a704226c1d2"
    },
    {
      "uid": "option:cfcd208495d565ef",
      "name": "0",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.3 Fitting of Experimental Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:4a44f654f9e726ad",
      "name": "*XYZ 0 1",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0"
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
      "xyz"
    ],
    "matched": [
      "xyz"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
...CONTENT_TRUNCATED...
/ 5.23 Spin-rotation Constants / ORCA_manual_6_1_0",
      "matched_literals": [
        "xyz"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:da422b9d35790bf1",
      "name": "ORCA coordinate input block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:231c36d914b2321e",
      "name": "* xyz <charge> <multiplicity>",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.5 An Orbital Selection Scheme for More Efficient Calculations of Excitation Spectra with MR-EOM / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:85e90e8974e0699b",
      "name": "ORCA coordinate input block with no space variant",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180735_51d6a22b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180735_51d6a22b/answer.md
Question: ORCA isotope mass specification in geometry: syntax for setting a custom atomic mass for a specific atom in the coordinate block, e.g. "M" keyword, "isotope", or element symbol with mass number such as H(2) or D.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA isotope mass specification in geometry: syntax for setting a custom atomic mass for a specific atom in the coordinate block, e.g. "M" keyword, "isotope", or element symbol with mass number such as H(2) or D.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: h2, coordinate. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] DCD-CAS(2) @ 3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0
The basic usage is very simple: One just needs a %casscf block and the simple input keyword !DCD-CAS(2).

## [Conceptual context] isotope @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
isotope

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Avoid large CASCI spaces in DCD-CAS(2) calculations: Note that the computational cost of a DCD-CAS(2) calculation scales as roughly the 3rd power of the size of the CASCI space. This makes calculations with active spaces containing more than a few hundred CSFs very expensive!
- [SyntaxCommand] !DCD-CAS(2): The basic usage is very simple: One just needs a %casscf block and the simple input keyword !DCD-CAS(2) .
- [SyntaxParameter] Li 0.0 0.0 0.0: Li 0.0 0.0 0.0
- [SyntaxParameter] F 0.0 0.0 5.5: F 0.0 0.0 5.5
- [SyntaxCommand] ! def2-TZVP DCD-CAS(2): ```\n! def2-TZVP DCD-CAS(2)\n```
- [TemplateVariable] LiF: The
...CONTENT_TRUNCATED...
AS(2): ! def2-TZVP DCD-CAS(2)

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxPattern] ORCA coordinate input block @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
* xyz 0 1 ... *

## [SyntaxCommand] !DCD-CAS(2) @ 3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0
The basic usage is very simple: One just needs a %casscf block and the simple input keyword !DCD-CAS(2) .

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:3bebcf723556d473
- concept:a8b1c31fc8c4c565
- section:dc8f797ce654febf
- pattern:1bba026a60dd5e39
- pattern:da422b9d35790bf1
- command:7ef9c01754e3f838
- option:ea600dad82babaed: LFTCase | SyntaxOption | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.16 1- and 2-shell Abinitio Ligand Field Theory (AILFT) / ORCA_manual_6_1_0
- templatevar:3bebcf723556d473: DCD-CAS(2) | TemplateVariable | 3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: h2, isotope, coordinate
- matched: isotope
- missing: h2, coordinate
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:a8b1c31fc8c4c565: isotope
- command:7ef9c01754e3f838: !DCD-CAS(2)
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern
- section:dc8f797ce654febf: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:3bebcf723556d473"
    },
    {
      "uid": "concept:a8b1c31fc8c4c565"
    },
    {
      "uid": "section:dc8f797ce654febf"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "pattern:da422b9d35790bf1"
    },
    {
      "uid": "command:7ef9c01754e3f838"
    },
    {
      "uid": "option:ea600dad82babaed",
      "name": "LFTCase",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.16 1- and 2-shell Abinitio Ligand Field Theory (AILFT) / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:3bebcf723556d473",
      "name": "DCD-CAS(2)",
      "kind": "TemplateVariable",
      "source": "3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0"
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
      "h2",
      "isotope",
      "coordinate"
    ],
    "matched": [
      "isotope"
    ],
    "missing": [
      "h2",
      "coordinate"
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
      "uid": "command:7ef9c01754e3f838",
      "name": "!DCD-CAS(2)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:dc8f797ce654febf",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.22 Dynamic Correlation Dressed CAS / 3.22.3 Simple example / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180743_e0e7488b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180743_e0e7488b/answer.md
Question: Vibrational Spectroscopy Isotope Shifts: how are isotope masses specified for atoms in ORCA input (the isotope flag, mass keyword, or element isotope tag), and how is the isotopic shift calculated?
Answer excerpt:
# ORCA manual KG answer

## Question

Vibrational Spectroscopy Isotope Shifts: how are isotope masses specified for atoms in ORCA input (the isotope flag, mass keyword, or element isotope tag), and how is the isotopic shift calculated?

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
- [SyntaxOption] MDCI_DTRIPLET_CORR_ENERGY: MDCI_DTRIPLET_CORR_ENERGY Correlation energy from triplet electron pairs (only for closed-shell) (double excitations)
- [SyntaxOption] MDCI_SSINGLET_CORR_ENERGY: MDCI_SSINGLET_CORR_ENERGY Correlation energy from singlet electron pairs (only for closed-shell) (single excitations)
- [SyntaxOption] MDCI_STRIPLET_CORR_ENERGY: MDCI_STRIPLET_CORR_ENERGY Correlation energy from triplet electron pairs (only for closed-shell) (single excitations)
- [SyntaxOption] MDCI_DSINGLET_CORR_ENERGY: MDCI_DSINGLET_CORR_ENERGY Correlation energy from singlet electron pairs (only for closed-shell)(double excitations)
- [SyntaxOption] CAS_CUSTOM_CD_SPECTRUM_IN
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


## output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180807_b00faeba/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/evidence/kg_queries/20260910_180807_b00faeba/answer.md
Question: How to set the atomic mass of an individual atom for a frequency calculation in ORCA - the exact input format such as "O 0 0 0 M=16.0" or a fifth mass column, or the %atoms / $atoms block with isotope mass, or Isotopes list in %freq block.
Answer excerpt:
# ORCA manual KG answer

## Question

How to set the atomic mass of an individual atom for a frequency calculation in ORCA - the exact input format such as "O 0 0 0 M=16.0" or a fifth mass column, or the %atoms / $atoms block with isotope mass, or Isotopes list in %freq block.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] atoms @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
atoms

## [Conceptual context] FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
FREQ

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Simulate isotopic labeling effects on resonant Raman spectra: The section says there is no need to recalculate the Hessian again; instead, modify the masses in the Hessian files and rerun ESD using the modified Hessian files.
- [SyntaxOption] RRINTES: the actual Raman Intensity collected with any polarization at 90 degrees, the I(π/2; ∥ s + ⊥s , ⊥i ) [608], can be obtained by setting RRINTES to TRUE under %ESD.
- [SyntaxBlock] $atoms: This can be done by editing the $atoms section of the input file or directly in the Hessian file itself.
- [TemplateVariable] la
...CONTENT_TRUNCATED...
ual_6_1_0
This can be done by editing the $atoms section of the input file or directly in the Hessian file itself.

## [SyntaxPattern] PHVA input example @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq
%LJCoefficients "temp.LJ" # file with the Lennard Jones
coefficients for dispersion interaction
obtained from last QM/MM run
%pointcharges "temp.pc" # file with the point charges for
electrostatic interaction
obtained from last QM/MM run

%freq
PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make
the boundary to the MM-system
end
end

## [SyntaxPattern] ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905 @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.7 Animation of Vibrational Modes / ORCA_manual_6_1_0
TABLE[calculation on H2CO:] :: ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:2bb8d809d871a7c1
- environmentvariable:b0038f6cab2d16eb
- section:941b71211fae175d
- block:7f51000b6e0d0d90
- pattern:b97d3c84a163fa70
- pattern:a2daa09f2efbd213
- option:2bb8d809d871a7c1: Atoms | SyntaxOption | 9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0
- param:3b31d7cdffaa10d8: number of atoms | SyntaxParameter | 2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: atoms, freq
- matched: freq, atoms
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:b0038f6cab2d16eb: FREQ
- concept:2bb8d809d871a7c1: atoms
- pattern:b97d3c84a163fa70: PHVA input example
- block:7f51000b6e0d0d90: $atoms

Sources:
{
  "citations": [
    {
      "uid": "concept:2bb8d809d871a7c1"
    },
    {
      "uid": "environmentvariable:b0038f6cab2d16eb"
    },
    {
      "uid": "section:941b71211fae175d"
    },
    {
      "uid": "block:7f51000b6e0d0d90"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "pattern:a2daa09f2efbd213"
    },
    {
      "uid": "option:2bb8d809d871a7c1",
      "name": "Atoms",
      "kind": "SyntaxOption",
      "source": "9 Utilities and Visualization / 9.1 Orbital and Density Plots / 9.1.1 Contour Plots / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:3b31d7cdffaa10d8",
      "name": "number of atoms",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / ORCA_manual_6_1_0"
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
      "atoms",
      "freq"
    ],
    "matched": [
      "freq",
      "atoms"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:b0038f6cab2d16eb",
      "name": "FREQ",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "concept:2bb8d809d871a7c1",
      "name": "atoms",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "atoms"
      ]
    },
    {
      "uid": "pattern:b97d3c84a163fa70",
      "name": "PHVA input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7f51000b6e0d0d90",
      "name": "$atoms",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    }
  ]
}

