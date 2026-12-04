## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175719_dbbd58b0/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175719_dbbd58b0/answer.md
Question: How to compute NMR chemical shifts (shielding tensors) in ORCA 6.0 at HF level, with NMR block, reference for 19F and 1H shielding, and GIAO method?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shifts (shielding tensors) in ORCA 6.0 at HF level, with NMR block, reference for 19F and 1H shielding, and GIAO method?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: 19f. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] ori keyword @ 5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / 5.24.1 The g-Tensor / ORCA_manual_6_1_0
ori | gtensor_1el2el true/false GIAO | Print the 1- and 2-electron contributions to the g-tensor use the GIAO formalism (default) ; CenterOfElCharge Common gauge origin at center of electronic charge ; CenterOfNucCharge Common gauge origin at center of nuclear charge ; CenterOfSpinDens Common gauge origin at center of spin density

## [Conceptual context] 1h and 1p configurations @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
the final diagonalization space in MR-EOM-T|T*†* |SXD|U only includes the CAS configurations and 1h and 1p configurations

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] An alternative to changing the amount of HF exchange could be to simply construct a linear re...: An alternative to changing the amount of HF exchange could be to simply construct a linear re...

## [EnvironmentVariable] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

## [EnvironmentVariable] GIAO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
GIAO

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:894512d36a18cac1
- concept:f9eee72f3ec2264a
- section:25c3a6d6a3b59ba5
- environmentvariable:3acc04fb854f7a37
- command:6f2eb2e74e3c691b
- environmentvariable:9e9deabf6b67216c
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0
- command:885def0a5c7675fa: ! TightSCF NMR PBE def2-TZVP RI def2/J | SyntaxCommand | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, hf, 19f, 1h, giao
- matched: nmr, giao, hf, 1h
- missing: 19f
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6f2eb2e74e3c691b: !HF
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:9e9deabf6b67216c: GIAO
- concept:f9eee72f3ec2264a: 1h and 1p configurations

Sources:
{
  "citations": [
    {
      "uid": "concept:894512d36a18cac1"
    },
    {
      "uid": "concept:f9eee72f3ec2264a"
    },
    {
      "uid": "section:25c3a6d6a3b59ba5"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c"
    },
    {
      "uid": "pattern:83e529f215fa20ae",
      "name": "!TPSS pcSseg-3 autoaux tightscf NMR",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:885def0a5c7675fa",
      "name": "! TightSCF NMR PBE def2-TZVP RI def2/J",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0"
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
      "nmr",
      "hf",
      "19f",
      "1h",
      "giao"
    ],
    "matched": [
      "nmr",
      "giao",
      "hf",
      "1h"
    ],
...CONTENT_TRUNCATED...
res one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "giao"
      ]
    },
    {
      "uid": "concept:f9eee72f3ec2264a",
      "name": "1h and 1p configurations",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0",
      "matched_literals": [
        "1h"
      ]
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175730_3712ef54/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175730_3712ef54/answer.md
Question: NMR block syntax in ORCA for chemical shielding tensor calculation: %eprnmr Nuclei = all F {shift} or %eprnmr Nuclei = all H {} end, and how to specify reference compound nucleus and shielding. What are the exact NMR keywords?
Answer excerpt:
# ORCA manual KG answer

## Question

NMR block syntax in ORCA for chemical shielding tensor calculation: %eprnmr Nuclei = all F {shift} or %eprnmr Nuclei = all H {} end, and how to specify reference compound nucleus and shielding. What are the exact NMR keywords?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] turn off unwanted flags explicitly: if you turn on some flags for one calculation that you do not want for the next, you have to turn them off again yourself (for example the use of the RI approximation)!
- [SyntaxOption] gtensor: Code block line: "%eprnmr gtensor 1 end"
- [TemplateVariable] EPR/NMR block setting: Both code blocks contain %eprnmr gtensor 1 end.
- [SyntaxCommand] ! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts: Code block line: "! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts"
- [Templat
...CONTENT_TRUNCATED...
k] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## [SyntaxPattern] EPRNMR keyword list reference @ 5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / ORCA_manual_6_1_0
A complete list of possible keywords for the eprnmr module can be found in EPRNMR - keywords for magnetic properties.

## [SyntaxPattern] %eprnmr block @ 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
``` %eprnmr
Solver # Solver for magnetic response, see options at: %method Z_Solver
Tol # Convergence tolerance for magnetic response
MaxIter # Alias, see: %method Z_MaxIter
MaxDIIS # Alias, see: %method Z_MaxDIIS
LevelShift # Alias, see: %method Z_Shift
end ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- environmentvariable:3acc04fb854f7a37
- section:6df6572487b06af6
- block:6d223b66c3dccfe4
- pattern:0fb4f6ff9c64b73a
- pattern:9e7d4f6951f3b247
- param:6aaa76531559885f: $NEW_JOB | SyntaxParameter | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
- command:f65ab64c253ebed2: ! LSD DEF2-SVP TightSCF KeepInts | SyntaxCommand | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, eprnmr
- matched: eprnmr, nmr
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- section:6df6572487b06af6: Same-section syntax evidence
- pattern:0fb4f6ff9c64b73a: EPRNMR keyword list reference

Sources:
{
  "citations": [
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:0fb4f6ff9c64b73a"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:f65ab64c253ebed2",
      "name": "! LSD DEF2-SVP TightSCF KeepInts",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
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
      "nmr",
      "eprnmr"
    ],
    "matched": [
      "eprnmr",
      "nmr"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
      ]
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "section:6df6572487b06af6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:0fb4f6ff9c64b73a",
      "name": "EPRNMR keyword list reference",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175738_333ab88f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260911_015710_f7899934/artifacts/evidence/kg_queries/20260910_175738_333ab88f/answer.md
Question: ORCA NMR chemical shift calculation: how to specify Nuclei for fluorine and hydrogen, the "shift" keyword to convert shielding to chemical shift, and what reference shielding is used. What is the exact syntax for %eprnmr Nuclei = all F { shift, ... } end?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR chemical shift calculation: how to specify Nuclei for fluorine and hydrogen, the "shift" keyword to convert shielding to chemical shift, and what reference shielding is used. What is the exact syntax for %eprnmr Nuclei = all F { shift, ... } end?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

## [Conceptual context] Shift @ 2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.3 Level Shifting / ORCA_manual_6_1_0
more convenient:
Shift Shift 0.1 ErrOff 0.1 end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with multiple jobs to simplify series of closely related calculations on the same molecule, including different methods/basis sets, identical settings across molecules, geometry optimization followed by more accurate single points, and crude calculations to provide good starting orbitals.
- [SyntaxOption] gtensor: Co
...CONTENT_TRUNCATED...
-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [EnvironmentVariable] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [SyntaxPattern] Nuclei = all <element> { shift } @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
Nuclei = all C { shift }
Nuclei = all H { shift }

## [SyntaxPattern] %eprnmr block @ 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
``` %eprnmr
Solver # Solver for magnetic response, see options at: %method Z_Solver
Tol # Convergence tolerance for magnetic response
MaxIter # Alias, see: %method Z_MaxIter
MaxDIIS # Alias, see: %method Z_MaxDIIS
LevelShift # Alias, see: %method Z_Shift
end ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- concept:2ab64f4ee279e5ba
- section:6df6572487b06af6
- environmentvariable:3acc04fb854f7a37
- pattern:a13c4e8c99fc35d9
- pattern:9e7d4f6951f3b247
- block:6d223b66c3dccfe4: %eprnmr | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, eprnmr, shift
- matched: eprnmr, nmr, shift
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:3acc04fb854f7a37: NMR
- concept:2ab64f4ee279e5ba: Shift
- pattern:a13c4e8c99fc35d9: Nuclei = all <element> { shift }

Sources:
{
  "citations": [
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "concept:2ab64f4ee279e5ba"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "pattern:a13c4e8c99fc35d9"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:83e529f215fa20ae",
      "name": "!TPSS pcSseg-3 autoaux tightscf NMR",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0"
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
      "nmr",
      "eprnmr",
      "shift"
    ],
    "matched": [
      "eprnmr",
      "nmr",
      "shift"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
      ]
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "concept:2ab64f4ee279e5ba",
      "name": "Shift",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.6 Self-Consistent-Field (SCF) / 2.6.3 Level Shifting / ORCA_manual_6_1_0",
      "matched_literals": [
        "shift"
      ]
    },
    {
      "uid": "pattern:a13c4e8c99fc35d9",
      "name": "Nuclei = all <element> { shift }",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0"
    }
  ]
}

