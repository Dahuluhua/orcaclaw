## output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112741_ded37880/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112741_ded37880/answer.md
Question: How to run numerical vibrational frequency calculation at CCSD level in ORCA 6, including the Freq and NumFreq keywords and isotope substitution
Answer excerpt:
# ORCA manual KG answer

## Question

How to run numerical vibrational frequency calculation at CCSD level in ORCA 6, including the Freq and NumFreq keywords and isotope substitution

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] AUTOCI-CCSD @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0
AUTOCI-CCSD

## [Conceptual context] CCSD @ 10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0
CCSD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization ... ! NumFreq ... %freq PARTIAL_Hess {0 1 2}
- [SyntaxOption] %LJCoefficients: %LJCoefficients "temp.LJ" # file with the Lennard Jones coefficients for dispersion interaction obtained from last QM/MM run
- [SyntaxOption] %pointcharges: %pointcharges "temp.pc" # file with the point charges for electrostatic interaction obtained from last QM/MM run
- [SyntaxOption] PARTIAL_Hess: PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make the boundary to the MM-system
- [SyntaxCommand] ! NumFreq: ! NumFreq
- [SyntaxPattern] PHVA input example: ! NumFreq
%LJCoefficients "temp.LJ" # file with the
...CONTENT_TRUNCATED...
tructure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxPattern] ! AUTOCI-CCSD NumFreq @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0
! AUTOCI-CCSD NumFreq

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:3ac7150de5712660
- environmentvariable:78ff2ba93196ee8e
- section:77734d9396e8ae28
- command:9ff7b1a7a67e18fb
- pattern:cc3edf606feb3cf2
- pattern:b97d3c84a163fa70
- templatevar:e4e103cde3b327db: Run type NumFreq | TemplateVariable | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- pattern:df12672cf0eed57b: ! STO-3G NumFreq | SyntaxPattern | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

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
- pattern:cc3edf606feb3cf2: ! AUTOCI-CCSD NumFreq
- section:77734d9396e8ae28: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:3ac7150de5712660"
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
      "uid": "templatevar:e4e103cde3b327db",
      "name": "Run type NumFreq",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:df12672cf0eed57b",
      "name": "! STO-3G NumFreq",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ccsd",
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
      "uid": "pattern:cc3edf606feb3cf2",
      "name": "! AUTOCI-CCSD NumFreq",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:77734d9396e8ae28",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112750_5e7f9d18/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112750_5e7f9d18/answer.md
Question: ORCA isotope mass substitution in %geom or atom block for vibrational frequency: specifying atomic mass for deuterium; how to set isotope masses
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA isotope mass substitution in %geom or atom block for vibrational frequency: specifying atomic mass for deuterium; how to set isotope masses

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: atom. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Boys-Bernardi counterpoise correction workflow @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
The original Boys and Bernardi formula... Thus, you need to do a total the following series of calculations: - 1. optimize the geometry... - 2. delete fragment A (B)... - 3. Now, the final calculation consists of calculating the energies of A and B at the dimer geometry but with the dimer basis set.

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] optimizehydrogens @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0
%geom optimizehydrogens true

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxPattern] BB-CP atom ghost notation @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
This trick consists of putting a ":" after the symbol of the atom.

## [SyntaxPattern] %GEOM EnforceStrictConvergence FALSE END @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
setting %GEOM EnforceStrictConvergence FALSE END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:b8e7059eb89158a3
- block:8b756fe2db814cfd
- option:7abbac042d82a2d3
- block:7423ba74f93a4aac
- pattern:7c5c16bdfb59791c
- pattern:7152aa45b38c7172
- param:6aaa76531559885f: $NEW_JOB | SyntaxParameter | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
- pattern:fc9b8d3e61ef5a6d: %DOCKER overrides %GEOM bias | SyntaxPattern | 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.8 Adding a bond bias to the docking process / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, atom
- matched: geom
- missing: atom
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:8b756fe2db814cfd: %geom
- option:7abbac042d82a2d3: optimizehydrogens
- pattern:b8e7059eb89158a3: Boys-Bernardi counterpoise correction workflow
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "pattern:b8e7059eb89158a3"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:7abbac042d82a2d3"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "pattern:7c5c16bdfb59791c"
    },
    {
      "uid": "pattern:7152aa45b38c7172"
    },
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:fc9b8d3e61ef5a6d",
      "name": "%DOCKER overrides %GEOM bias",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.8 Adding a bond bias to the docking process / ORCA_manual_6_1_0"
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
      "geom",
      "atom"
    ],
    "matched": [
      "geom"
    ],
    "missing": [
      "atom"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
    {
      "uid": "option:7abbac042d82a2d3",
      "name": "optimizehydrogens",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.3 Coordinate Systems for Optimizations / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b8e7059eb89158a3",
      "name": "Boys-Bernardi counterpoise correction workflow",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112757_03859b00/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112757_03859b00/answer.md
Question: ORCA mass dependencies vibrational frequency: how to specify isotope mass for specific atoms in the geometry input, e.g. atomic mass weight column
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA mass dependencies vibrational frequency: how to specify isotope mass for specific atoms in the geometry input, e.g. atomic mass weight column

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Concept] 4.7.1 Mass dependencies @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=content_local_enrichment | path: 4.7.1 Mass dependencies -[ALIAS_OF]-> Mass dependencies (Concept) ; Mass dependencies -[ASSOCIATED_WITH]-> orca_vib (Module) | 4.7.1 Mass dependencies | path: 4.7.1 Mass dependencies -[ALIAS_OF]-> Mass dependencies (Concept) ; Mass dependencies -[ASSOCIATED_WITH]-> orca_vib (Module) | same section also has: Mass dependencies (Concept) |... | adaptive: expanded_to_second_hop | same section: Mass dependencies (Concept) | excerpt: Of course the calculated frequencies depend on the masses used for each atom. While this can be influenced later through the orca\_vib routine (see Section...
[Concept] Mass dependencies @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=content_local_enrichment | path: Mass dependencies -[ALIAS_OF]-> 4.7.1 Mass dependencies (Concept) | Calculated vibrational frequencies depend on the masses used for each atom. | path: Mass dependencies -[ALIAS_OF]-> 4.7.1 Mass dependencies (Concept) | same section also has: 4.7.1 Mass dependencies (Concept) | source... | adaptive: fallback_same_section_support | same section: 4.7.1 Mass dependencies (Concept) | excerpt: Of course the calculated frequencies depend on the masses used for each atom. While this can be influenced later through the orca\_vib routine (see Section...
[Concept] Mass dependencies @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=content_local_enrichment | path: Mass dependencies -[ASSOCIATED_WITH]-> orca_
...CONTENT_TRUNCATED...
rpt: Of course the calculated frequencies depend on the masses used for each atom. While this can be influenced later through the orca\_vib routine (see Section...
[Concept] Vibrational Frequencies @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.14 Troublesome Geometry Optimizations / ORCA_manual_6_1_0 | template=content_cross_section_bridge | path: Vibrational Frequencies -[SUPPORTS]-> Saddle point on the geometry space (Problem) [bridge] ; Saddle point on the geometry space -[SOLVED_BY]-> If that is the case, you are probably on a saddle point and not even a minimum, so results sh... (Recommendation) [bridge] | The frequency output section listing vibrational modes and marking imaginary modes. | path: Vibrational Frequencies -[SUPPORTS]-> Saddle point on the geometry space (Problem) [bridge] ; Saddle point on the geometry... | adaptive: expanded_to_second_hop | excerpt: While some issues during optimization jobs give errors that have been covered above, there are problems that may arise which do not produce error messages or...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:dc2e07886299b759
- concept:bae6decf895df9a4
- concept:df5a2d6660ae0574
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- problem:80408057927cf6f5: Saddle point on the geometry space | Problem | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
- concept:5d69bd20993d46b0: frequencies | Concept | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.7 When to Change from the Default Grids_ / ORCA_manual_6_1_0
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "concept:dc2e07886299b759"
    },
    {
      "uid": "concept:bae6decf895df9a4"
    },
    {
      "uid": "concept:df5a2d6660ae0574"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "problem:80408057927cf6f5",
      "name": "Saddle point on the geometry space",
      "kind": "Problem",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:5d69bd20993d46b0",
      "name": "frequencies",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.7 When to Change from the Default Grids_ / ORCA_manual_6_1_0"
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


## output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112807_57322534/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112807_57322534/answer.md
Question: ORCA geometry input atom line with explicit atomic mass for isotope: syntax with mass as extra column in the coordinate section
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA geometry input atom line with explicit atomic mass for isotope: syntax with mass as extra column in the coordinate section

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxCommand] orca @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [SyntaxParameter] ORCA input files @ 9 Utilities and Visualization / 9.2 Utility Programs / ORCA_manual_6_1_0
It is also able to generate ORCA input files

## [SyntaxCommand] orca_asa @ 5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / 5.16.1 General Description of the Program / ORCA_manual_6_1_0
The program orca_asa is interfaced to ORCA and inherits its input style.

## [SyntaxPattern] ORCA coordinate input block @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
* xyz 0 1 ... *

## [SyntaxCommand] Avogadro @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.4 Visualizing shielding tensors using orca__plot / ORCA_manual_6_1_0
These can be plotted for example using Avogadro...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:1bba026a60dd5e39
- command:a753c3945400cd54
- param:a451408923a8f77e
- command:461aea817d0fac74
- pattern:da422b9d35790bf1
- command:cab3de0e838c17dd
- pattern:1b094ff99868b9bf: orca input redirection invocation | SyntaxPattern | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- pattern:b6a6415e622b9aff: Cartesian coordinate input | SyntaxPattern | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "command:a753c3945400cd54"
    },
    {
      "uid": "param:a451408923a8f77e"
    },
    {
      "uid": "command:461aea817d0fac74"
    },
    {
      "uid": "pattern:da422b9d35790bf1"
    },
    {
      "uid": "command:cab3de0e838c17dd"
    },
    {
      "uid": "pattern:1b094ff99868b9bf",
      "name": "orca input redirection invocation",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b6a6415e622b9aff",
      "name": "Cartesian coordinate input",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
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


## output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112814_f72c30a1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_192713_020fba46/artifacts/evidence/kg_queries/20260911_112814_f72c30a1/answer.md
Question: ORCA isotope mass specification in geometry: using a mass value as the fifth field in an XYZ atom line
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA isotope mass specification in geometry: using a mass value as the fifth field in an XYZ atom line

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] *xyz coordinate block @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n*xyz 0 1\nO ...\n*\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxPattern] ORCA coordinate input block @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
* xyz 0 1 ... *

## [SyntaxPattern] * xyz <charge> <multiplicity> @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.5 An Orbital Selection Scheme for More Efficient Calculations of Excitation Spectra with MR-EOM / ORCA_manual_6_1_0
* xyz 0 1

## [SyntaxPattern] * xyz charge multiplicity coordinate block @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
more usually enclosed within two "*" symbols ... * xyz 0 1 ... *

## [SyntaxBlock] *XYZ 0 1 @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
An example, using Hartee-Fock theory and a def2-SVP basis set for the neutral, singlet dihydrogen molecule looks like this:

``` 
! HF DEF2-SVP
*XYZ 0 1
H 0 0 0
H 0.74 0 0
*
```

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
- pattern:86f6e4035967693d
- block:4a44f654f9e726ad
- pattern:6b6d9a704226c1d2
- pattern:6a43104de5966c68: O -0.00000000 -0.00000000 1.13863731 M=16.999131 | SyntaxPattern | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- option:cfcd208495d565ef: 0 | SyntaxOption | 5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.3 Fitting of Experimental Spectra / ORCA_manual_6_1_0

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

- pattern:231c36d914b2321e: * xyz <charge> <multiplicity>
- pattern:da422b9d35790bf1: ORCA coordinate input block
- pattern:86f6e4035967693d: * xyz charge multiplicity coordinate block
- block:4a44f654f9e726ad: *XYZ 0 1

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
      "uid": "pattern:86f6e4035967693d"
    },
    {
      "uid": "block:4a44f654f9e726ad"
    },
    {
      "uid": "pattern:6b6d9a704226c1d2"
    },
    {
      "uid": "pattern:6a43104de5966c68",
      "name": "O -0.00000000 -0.00000000 1.13863731 M=16.999131",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:cfcd208495d565ef",
      "name": "0",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.3 Fitting of Experimental Spectra / ORCA_manual_6_1_0"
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
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. Th
...CONTENT_TRUNCATED...
"uid": "pattern:0ae5c6d3ff85f671",
      "name": "*xyz coordinate block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0",
      "matched_literals": [
        "xyz"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:231c36d914b2321e",
      "name": "* xyz <charge> <multiplicity>",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.5 An Orbital Selection Scheme for More Efficient Calculations of Excitation Spectra with MR-EOM / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:da422b9d35790bf1",
      "name": "ORCA coordinate input block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:86f6e4035967693d",
      "name": "* xyz charge multiplicity coordinate block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:4a44f654f9e726ad",
      "name": "*XYZ 0 1",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0"
    }
  ]
}

