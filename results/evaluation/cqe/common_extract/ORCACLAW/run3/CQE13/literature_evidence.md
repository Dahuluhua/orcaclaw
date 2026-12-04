## output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154825_cde3ac19/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154825_cde3ac19/answer.md
Question: How to compute NMR chemical shielding constants (1H and 19F) at HF level with NMR property keywords in ORCA 6? What is the syntax for the %eprnmr block or NMR shielding calculation and how to request chemical shifts?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shielding constants (1H and 19F) at HF level with NMR property keywords in ORCA 6? What is the syntax for the %eprnmr block or NMR shielding calculation and how to request chemical shifts?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: 19f. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

## [Conceptual context] 1h and 1p configurations @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
the final diagonalization space in MR-EOM-T|T*†* |SXD|U only includes the CAS configurations and 1h and 1p configurations

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with multiple jobs to simplify series of closely related calculations on the same molecule, including different methods/basis sets, identical settings across molecules, geometry optimization followed by more accurate single points, an
...CONTENT_TRUNCATED...
ck line: "%eprnmr gtensor 1 end"
- [TemplateVariable] EPR/NMR block setting: Both code blocks contain %eprnmr gtensor 1 end.
- [SyntaxCommand] ! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts: Code block line: "! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts"
- [SyntaxCommand] ! LSD DEF2-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [EnvironmentVariable] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [SyntaxCommand] !HF @ 2 Essential Calculation Elements / 2.3 Basic Calculation Settings / 2.3.2 Method Classes / ORCA_manual_6_1_0
This choice is controlled via the simple input, e.g. !HF

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- concept:f9eee72f3ec2264a
- section:6df6572487b06af6
- environmentvariable:3acc04fb854f7a37
- command:6f2eb2e74e3c691b
- block:6d223b66c3dccfe4
- pattern:9e7d4f6951f3b247: %eprnmr block | SyntaxPattern | 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, 1h, 19f, hf, eprnmr
- matched: eprnmr, nmr, hf, 1h
- missing: 19f
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- command:6f2eb2e74e3c691b: !HF
- environmentvariable:3acc04fb854f7a37: NMR
- concept:f9eee72f3ec2264a: 1h and 1p configurations

Sources:
{
  "citations": [
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "concept:f9eee72f3ec2264a"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "command:6f2eb2e74e3c691b"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247",
      "name": "%eprnmr block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nmr",
      "1h",
      "19f",
      "hf",
      "eprnmr"
    ],
    "matched": [
      "eprnmr",
      "nmr",
      "hf",
      "1h"
    ],
    "missing": [
      "19f"
    ],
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


## output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154902_2cde5ddc/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154902_2cde5ddc/answer.md
Question: Exact ORCA simple input keyword to request NMR shielding constants (GIAO). Does the NMR keyword print isotropic shielding and chemical shifts? How to specify the reference for chemical shift conversion (e.g. TMS for 1H, CFCl3 for 19F)? What is the shielding output section name?
Answer excerpt:
# ORCA manual KG answer

## Question

Exact ORCA simple input keyword to request NMR shielding constants (GIAO). Does the NMR keyword print isotropic shielding and chemical shifts? How to specify the reference for chemical shift conversion (e.g. TMS for 1H, CFCl3 for 19F)? What is the shielding output section name?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: cfcl3. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TMS @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
TMS

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! B3LYP def2-TZVP TightSCF * int 0 1 %eprnmr Ori = GIAO Nuclei = all C { shift } Nuclei = all H { shift } end @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
! B3LYP def2-TZVP TightSCF
* int 0 1
C 0 0 0 0 0 0
C 1 0 0 1.35 0 0
H 1 2 0 1.1 120 0
H 1 2 3 1.1 120 180
H 2 1 3 1.1 120 0
H 2 1 3 1.1 120 180
*
%eprnmr
Ori = GIAO
Nuclei = all C { shift }
Nuclei = all H { shift }
end

## [EnvironmentVariable] GIAO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
GIAO

## [Concept] 1h and 1p configurations @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
the final diagonalization space in MR-EOM-T|T*†* |SXD|U only includes the CAS configurations and 1h and 1p configurations

## [Concept] Reference standard molecule @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
a standard molecule for the type of nucleus of interest has to be chosen. In experiment, NMR chemical shifts are usually determined relative to a standard, for example either CH4 or TMS for proton shifts.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:77ac309c0e78ae7e
- environmentvariable:3acc04fb854f7a37
- pattern:497d684f7a0a5986
- environmentvariable:9e9deabf6b67216c
- concept:f9eee72f3ec2264a
- concept:9c4a38b57fe7ab7a
- section:f39f83425836d666: 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.3 Simulating NMR Spectra > ORCA_manual_6_1_0
- section:d91065daafe4c0c1: 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.1 NMR Chemical Shifts > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, giao, tms, 1h, cfcl3
- matched: tms, nmr, giao, 1h
- missing: cfcl3
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:77ac309c0e78ae7e: TMS
- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:9e9deabf6b67216c: GIAO
- concept:f9eee72f3ec2264a: 1h and 1p configurations

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:77ac309c0e78ae7e"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "pattern:497d684f7a0a5986"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c"
    },
    {
      "uid": "concept:f9eee72f3ec2264a"
    },
    {
      "uid": "concept:9c4a38b57fe7ab7a"
    },
    {
      "uid": "section:f39f83425836d666",
      "name": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.3 Simulating NMR Spectra > ORCA_manual_6_1_0"
    },
    {
      "uid": "section:d91065daafe4c0c1",
      "name": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.1 NMR Chemical Shifts > ORCA_manual_6_1_0"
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
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_ident
...CONTENT_TRUNCATED...
ery requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:77ac309c0e78ae7e",
      "name": "TMS",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "matched_literals": [
        "tms"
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


## output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154913_7be25e68/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_154913_7be25e68/answer.md
Question: In the %eprnmr block, how do I specify a numerical reference isotropic shielding for the shift command, e.g. Nuclei = all H { shift, <value> } or a shift reference? What are the exact keywords for converting shielding to chemical shift with an explicit reference value?
Answer excerpt:
# ORCA manual KG answer

## Question

In the %eprnmr block, how do I specify a numerical reference isotropic shielding for the shift command, e.g. Nuclei = all H { shift, <value> } or a shift reference? What are the exact keywords for converting shielding to chemical shift with an explicit reference value?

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
- [SyntaxOptio
...CONTENT_TRUNCATED...
KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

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

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:6c6f033906cd6478
- concept:2ab64f4ee279e5ba
- section:6df6572487b06af6
- block:6d223b66c3dccfe4
- pattern:a13c4e8c99fc35d9
- pattern:9e7d4f6951f3b247
- pattern:0fb4f6ff9c64b73a: EPRNMR keyword list reference | SyntaxPattern | 5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / ORCA_manual_6_1_0
- option:709b38b27304df62: Nuclei | SyntaxOption | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: eprnmr, shift
- matched: eprnmr, shift
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- concept:2ab64f4ee279e5ba: Shift
- pattern:a13c4e8c99fc35d9: Nuclei = all <element> { shift }
- section:6df6572487b06af6: Same-section syntax evidence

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
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:a13c4e8c99fc35d9"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247"
    },
    {
      "uid": "pattern:0fb4f6ff9c64b73a",
      "name": "EPRNMR keyword list reference",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:709b38b27304df62",
      "name": "Nuclei",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0"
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
      "eprnmr",
      "shift"
    ],
    "matched": [
      "eprnmr",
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
    },
    {
      "uid": "section:6df6572487b06af6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_155028_c574122f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_pentafluorobenzene_20260910_234810_1495c773/artifacts/evidence/kg_queries/20260910_155028_c574122f/answer.md
Question: How does ORCA handle geometry in a $new_job compound job: does the second job inherit the optimized geometry from the first Opt job automatically if the coordinate block is omitted? What is the correct syntax to run Opt then a property (NMR) single point on the optimized geometry in one input file?
Answer excerpt:
# ORCA manual KG answer

## Question

How does ORCA handle geometry in a $new_job compound job: does the second job inherit the optimized geometry from the first Opt job automatically if the coordinate block is omitted? What is the correct syntax to run Opt then a property (NMR) single point on the optimized geometry in one input file?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: coordinate. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] New_Job feature @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.3 New Job / ORCA_manual_6_1_0
One of the features of ORCA that will be deprecated in the future and should not be used any more is the *'New_Job'* feature.

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Prepare triplet reference geometry and Hessian for phosphorescence: both a GSHESSIAN and a TSHESSIAN must be provided. The triplet Hessian can be computed analytically from the spin-adapted triplets ... Alternatively, one can use methods like VG, AHAS, etc., to approximate the triplet geometry and Hessian.
- [SyntaxCommand] ESD(PHOSP): To enable this, ESD(PHOSP) must be selected in the main input
- [SyntaxParameter] $NEW_JOB: You may use the $NEW_JOB option, just changing the IROOT, to write everything in
...CONTENT_TRUNCATED...
w\_job feature

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxPattern] Convenient input example @ 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.7 Thresholds / ORCA_manual_6_1_0
! Def2-SVP Def2-SV/C RI-MP2 CCSD(T)
%base "1"
%mp2 density relaxed
donatorbs true
end
* int 0 1
C 0 0 0 0.000000 0.000 0.000
O 1 0 0 1.128 0.000 0.000
*
$new_job
! aug-SVP MRACPF
! moread
%moinp "1.mp2nat"
%casscf nel 10
norb 8
mult 1
nroots 1
shiftup 2
shiftdn 2
end
%mrci tsel 1e-8
tpre 1e-6
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:0d445d484bb56d04
- environmentvariable:3acc04fb854f7a37
- section:32ad4b3c73b2bba0
- templatevar:6aaa76531559885f
- option:4fd82e1e4943608b
- pattern:d9fb61fffc2b58e9
- param:6aaa76531559885f: $NEW_JOB | SyntaxParameter | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
- pattern:83e529f215fa20ae: !TPSS pcSseg-3 autoaux tightscf NMR | SyntaxPattern | 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.3 Simulating NMR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: newjob, nmr, coordinate
- matched: nmr, newjob
- missing: coordinate
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:6aaa76531559885f: $NEW_JOB
- environmentvariable:3acc04fb854f7a37: NMR
- pattern:d9fb61fffc2b58e9: Convenient input example
- option:4fd82e1e4943608b: NMRShielding

Sources:
{
  "citations": [
    {
      "uid": "concept:0d445d484bb56d04"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "section:32ad4b3c73b2bba0"
    },
    {
      "uid": "templatevar:6aaa76531559885f"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "pattern:d9fb61fffc2b58e9"
    },
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "newjob",
      "nmr",
      "coordinate"
    ],
    "matched": [
      "nmr",
      "newjob"
    ],
    "missing": [
      "coordinate"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:6aaa76531559885f",
      "name": "$NEW_JOB",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0",
      "matched_literals": [
        "newjob"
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
      "uid": "pattern:d9fb61fffc2b58e9",
      "name": "Convenient input example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.7 Thresholds / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    }
  ]
}

