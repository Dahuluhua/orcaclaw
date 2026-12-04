## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_201525_2b73c322/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_201525_2b73c322/answer.md
Question: How to run CCSD analytic frequencies with cc-pVDZ basis set in ORCA 6? Need the correct input block for CCSD + NumFreq or AnFreq frequency calculation.
Answer excerpt:
# ORCA manual KG answer

## Question

How to run CCSD analytic frequencies with cc-pVDZ basis set in ORCA 6? Need the correct input block for CCSD + NumFreq or AnFreq frequency calculation.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ccsd. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization ... ! NumFreq ... %freq PARTIAL_Hess {0 1 2}
- [SyntaxOption] %LJCoefficients: %LJCoefficients "temp.LJ" # file with the Lennard Jones coefficients for dispersion interaction obtained from last QM/MM run
- [SyntaxOption] %pointcharges: %pointcharges "temp.pc" # file with the point charges for electrostatic interaction obtained from last QM/MM run
- [SyntaxOption] PARTIAL_Hess: PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make the boundary to the MM-system
- [SyntaxCommand] ! NumFreq: ! NumFreq
- [SyntaxPattern] PHVA input example: ! NumFreq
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

## [SyntaxParameter] cc-pVDZ @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
! RI-MP2 cc-pVDZ cc-pVDZ/C CIM

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxCommand] ! AnFreq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxCommand] NEB-TS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxCommand] !IP-EOM-CCSD @ 5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.1 Core-Ionization / ORCA_manual_6_1_0
!IP-EOM-CCSD ExtremeSCF cc-pvdz

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:77734d9396e8ae28
- param:378c34e5f395706d
- command:9ff7b1a7a67e18fb
- command:35856428e565ed97
- command:2fa1bbc7a540665a
- command:a26bf3adf5f80c1a
- pattern:b97d3c84a163fa70: PHVA input example | SyntaxPattern | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- templatevar:e4e103cde3b327db: Run type NumFreq | TemplateVariable | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ccsd, ccpvdz, numfreq, anfreq
- matched: ccpvdz, numfreq, anfreq
- missing: ccsd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- param:378c34e5f395706d: cc-pVDZ
- command:35856428e565ed97: ! AnFreq
- command:2fa1bbc7a540665a: NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "section:77734d9396e8ae28"
    },
    {
      "uid": "param:378c34e5f395706d"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "command:35856428e565ed97"
    },
    {
      "uid": "command:2fa1bbc7a540665a"
    },
    {
      "uid": "command:a26bf3adf5f80c1a"
    },
    {
      "uid": "pattern:b97d3c84a163fa70",
      "name": "PHVA input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:e4e103cde3b327db",
      "name": "Run type NumFreq",
      "kind": "TemplateVariable",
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
      "ccsd",
      "ccpvdz",
      "numfreq",
      "anfreq"
    ],
    "matched": [
      "ccpvdz",
      "numfreq",
      "anfreq"
    ],
    "missing": [
      "ccsd"
    ],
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
      "uid": "param:378c34e5f395706d",
      "name": "cc-pVDZ",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccpvdz"
      ]
    },
    {
      "uid": "command:35856428e565ed97",
      "name": "! AnFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0",
      "matched_literals": [
        "anfreq"
      ]
    },
    {
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202809_e075fba7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202809_e075fba7/answer.md
Question: How to specify isotope mass for deuterium D in ORCA XYZ geometry coordinates? What is the correct syntax for isotopic substitution in atomic coordinates - is it a mass prefix or a different notation?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify isotope mass for deuterium D in ORCA XYZ geometry coordinates? What is the correct syntax for isotopic substitution in atomic coordinates - is it a mass prefix or a different notation?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## XYZ: [SyntaxPattern] * xyz charge multiplicity coordinate block @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
more usually enclosed within two "*" symbols ... * xyz 0 1 ... *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:86f6e4035967693d
- templatevar:d16fb36f0911f878: xyz | TemplateVariable | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0
- pattern:0ae5c6d3ff85f671: *xyz coordinate block | SyntaxPattern | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- block:82363d0e41b92717: *xyz | SyntaxBlock | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
- templatevar:fca934d0cabb8987: isotope_assignment | TemplateVariable | 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0
- workflow:28a9c641312bd236: use cartesian coordinates | WorkflowStep | 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
- usecase:51ebb5e98b194d2b: isotope shift predictions | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0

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

- templatevar:d16fb36f0911f878: xyz

### Related alternatives

- pattern:86f6e4035967693d: * xyz charge multiplicity coordinate block
- pattern:0ae5c6d3ff85f671: *xyz coordinate block
- block:82363d0e41b92717: *xyz
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment

Sources:
{
  "citations": [
    {
      "uid": "pattern:86f6e4035967693d"
    },
    {
      "uid": "templatevar:d16fb36f0911f878",
      "name": "xyz",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:0ae5c6d3ff85f671",
      "name": "*xyz coordinate block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:82363d0e41b92717",
      "name": "*xyz",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:fca934d0cabb8987",
      "name": "isotope_assignment",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:28a9c641312bd236",
      "name": "use cartesian coordinates",
      "kind": "WorkflowStep",
      "source": "1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0"
...CONTENT_TRUNCATED...
"boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "templatevar:d16fb36f0911f878",
      "name": "xyz",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0",
      "matched_literals": [
        "xyz"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:86f6e4035967693d",
      "name": "* xyz charge multiplicity coordinate block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:0ae5c6d3ff85f671",
      "name": "*xyz coordinate block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:82363d0e41b92717",
      "name": "*xyz",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202833_33b5d1cd/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202833_33b5d1cd/answer.md
Question: In ORCA, how do I specify isotope masses for atoms in a geometry? What is the exact format to give an atom an isotope mass in the * xyz coordinate block, for example deuterium mass 2? Is it a suffix on the element symbol, a separate column, or the element followed by the mass?
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA, how do I specify isotope masses for atoms in a geometry? What is the exact format to give an atom an isotope mass in the * xyz coordinate block, for example deuterium mass 2? Is it a suffix on the element symbol, a separate column, or the element followed by the mass?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] isotope shift prediction and custom mass adjustment: The key advantage is that the .hess file is a user-editable plain text file, which allows manual modifications, e.g., for isotope shift predictions or custom mass adjustments.
- [TemplateVariable] atomic masses: It gives users control over parameters such as atomic masses, which influence the predicted vibrational frequencies
- [TemplateVariable] .hess file: The program takes a ".hess" file as input

## [SyntaxPattern] Moessbauer quadrupole splitting parameter (proper coordinate system) @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
Moessbauer quadrupole splitting parameter (proper coordinate system)

## [SyntaxPattern] * xyz 1 2 ... * @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0
```
* xyz 1 2
C 0.0 0.0 0.0
O 0.0 0.0 1.1105
*
```

## [SyntaxPattern] *xyz coordinate syntax @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
Referenced in the discussion of coordinate input and file-open errors.

## [TemplateVariable] Coordinate block atoms @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
C 0 0 0 0.0000 0 0
C 1 0 0 1.2160 0 0
H 1 2 0 1.083 180 0
H 2 1 3 1.083 180 0

## [FileType] .hess file @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.2 Scaling factors for computed frequencies / ORCA_manual_6_1_0
After that, a .hess file can be found on disk. This file contains a line with the frequency scaling factor... then, running orca_vib is required: orca_vib myjob_scaled_freq.hess

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:9d029eb954b95995
- pattern:ae271edfca55923c
- pattern:7dde7225ce76c3d1
- pattern:7e139271de5b038e
- templatevar:23ae477e05fe4513
- filetype:bf1c3a15ac56c12d
- concept:f5d7aa3ba4929cc1: coordinate | Concept | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0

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
- pattern:7dde7225ce76c3d1: * xyz 1 2 ... *
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment
- templatevar:fca934d0cabb8987: isotope_assignment

Sources:
{
  "citations": [
    {
      "uid": "section:9d029eb954b95995"
    },
    {
      "uid": "pattern:ae271edfca55923c"
    },
    {
      "uid": "pattern:7dde7225ce76c3d1"
    },
    {
      "uid": "pattern:7e139271de5b038e"
    },
    {
      "uid": "templatevar:23ae477e05fe4513"
    },
    {
      "uid": "filetype:bf1c3a15ac56c12d"
    },
    {
      "uid": "concept:f5d7aa3ba4929cc1",
      "name": "coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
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
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "coordinate"
    ],
    "matched": [
      "coordinate"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "pattern:7dde7225ce76c3d1",
      "name": "* xyz 1 2 ... *",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.1 Reading coordinates from the input file / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:fca934d0cabb8987",
      "name": "isotope_assignment",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202909_7ba5b94a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_202909_7ba5b94a/answer.md
Question: ORCA element symbol isotope notation in xyz coordinate input - how to write a deuterium atom with mass 2 in coordinates? Is the syntax "H 2" or "H(2)" or "D" or a mass prefix before the element symbol?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA element symbol isotope notation in xyz coordinate input - how to write a deuterium atom with mass 2 in coordinates? Is the syntax "H 2" or "H(2)" or "D" or a mass prefix before the element symbol?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: h2. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The following file (let's call it *filename.json*) is a json file for H\_2 molecule with STO-...: The following file (let's call it *filename.json*) is a json file for H\_2 molecule with STO-...
- [SyntaxOption] ElementNumber: "ElementNumber": 1
- [SyntaxOption] Coefficients: "Coefficients": [0.1543289707029839,0.5353281424384732,0.44463454202535485]
- [SyntaxOption] Exponents: "Exponents": [3.42525091,0.62391373,0.1688554]
- [SyntaxOption] CoordinateUnits: "CoordinateUnits": "Angs"
- [SyntaxOption] Coords: "Coords": [0.0,0.0,0.0]
- [SyntaxCommand] orca_2json filename.json -gbw: running then the command orca_2json filename.json -gbw should create a gbw file that ORCA can read.
- [SyntaxParameter] filename.json: The following file (let's call it filename.json) is a json file for H_2 molecule with STO-3G basis set.

## [SyntaxPattern] Angular momentum h basis functions @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
Angular momentum h (l = 5) ... h^(0) = h_0 = ... h^(10) = h_-5 = ...

## [SyntaxPattern] *xyz -2 2 @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA
...CONTENT_TRUNCATED...
v\nStepEnd\nReadMOs(1);\nNewStep\n! B3LYP NoRI TZVP TightSCF\n%scf GuessMode CMatrix end\nStepEnd\nEndRun\n```

## [SyntaxPattern] H 1 2 3 1.1 120 180 @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
H 1 2 3 1.1 120 180

## [SyntaxPattern] H 1 2 0 1.10 120.0 0.00 @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0
H 1 2 0 1.10 120.0 0.00

## [ExampleTemplate] orca_2json JSON-to-GBW import command @ 9 Utilities and Visualization / 9.3 orca__2json / 9.3.4 Import JSON data into ORCA / ORCA_manual_6_1_0
The program is called as a standalone via command line. orca_2json BaseName.json -gbw ... running then the command orca_2json filename.json -gbw should create a gbw file that ORCA can read.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:1a5de055736c16a6
- pattern:687ed63c9bede0e0
- pattern:26387b6600f08cb4
- pattern:e105f5a5805493eb
- pattern:35f77d73128b98b2
- example:e2ccc9fa61b0f724
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0
- templatevar:54ffccd4689f65eb: <element> | TemplateVariable | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0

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
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment
- templatevar:54ffccd4689f65eb: <element>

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
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:54ffccd4689f65eb",
      "name": "<element>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0"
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
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:54ffccd4689f65eb",
      "name": "<element>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203047_af54cef7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203047_af54cef7/answer.md
Question: ORCA isotope mass specification in geometry - the correct syntax to give an atom a specific isotope mass such as deuterium. Does ORCA accept a mass number appended to the element symbol without parentheses, or a separate column with the mass value in the xyz coordinate line?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA isotope mass specification in geometry - the correct syntax to give an atom a specific isotope mass such as deuterium. Does ORCA accept a mass number appended to the element symbol without parentheses, or a separate column with the mass value in the xyz coordinate line?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] orca input redirection invocation @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [SyntaxParameter] ORCA input files @ 9 Utilities and Visualization / 9.2 Utility Programs / ORCA_manual_6_1_0
It is also able to generate ORCA input files

## [SyntaxPattern] NewStep ... Normal ORCA input commands ... StepEnd @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**

```
NewStep
…Normal ORCA input commands
StepEnd
```

## [SyntaxPattern] New_Command Normal ORCA input Step_End @ 8 Workflows and Automatization / 8.2 Compound / 8.2.3 Running calculations / ORCA_manual_6_1_0
New_Command Normal ORCA input Step_End

## [Program] ORCA @ 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
ORCA is available for Linux, MacOS, and Windows.

## [SyntaxCommand] Avogadro @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.4 Visualizing shielding tensors using orca__plot / ORCA_manual_6_1_0
These can be plotted for example using Avogadro...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:1b094ff99868b9bf
- param:a451408923a8f77e
- pattern:7c3d986c253e049e
- pattern:ee35166ce594c73f
- program:a753c3945400cd54
- command:cab3de0e838c17dd
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- command:38d8a29868fb9c1b: StepEnd | SyntaxCommand | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:1b094ff99868b9bf"
    },
    {
      "uid": "param:a451408923a8f77e"
    },
    {
      "uid": "pattern:7c3d986c253e049e"
    },
    {
      "uid": "pattern:ee35166ce594c73f"
    },
    {
      "uid": "program:a753c3945400cd54"
    },
    {
      "uid": "command:cab3de0e838c17dd"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:38d8a29868fb9c1b",
      "name": "StepEnd",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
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


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203105_6c77bc5d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203105_6c77bc5d/answer.md
Question: Isotope masses in ORCA: how are isotopic masses entered for atoms? Show the exact coordinate line syntax for specifying an atom isotope mass, e.g. whether the format is "H 2.0 0 0 0" or "H2 0 0 0" or via a %geom Isotope block. What does the ORCA manual say about "isotope" and "atomic mass"?
Answer excerpt:
# ORCA manual KG answer

## Question

Isotope masses in ORCA: how are isotopic masses entered for atoms? Show the exact coordinate line syntax for specifying an atom isotope mass, e.g. whether the format is "H 2.0 0 0 0" or "H2 0 0 0" or via a %geom Isotope block. What does the ORCA manual say about "isotope" and "atomic mass"?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: h2. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] isotope @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
isotope

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] command=os.getenv("ORCA_COMMAND"): qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxCommand] !Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a8b1c31fc8c4c565
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- command:6de15fe01fd9c723
- pattern:e8805ea217b62936
- option:d178923285d63e99
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- option:5e46804b01ff8e3b: Mass2016 | SyntaxOption | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: h2, geom, isotope
- matched: geom, isotope
- missing: h2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- concept:a8b1c31fc8c4c565: isotope
- command:6de15fe01fd9c723: !Mass2016
- section:fa28e27a49676496: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:a8b1c31fc8c4c565"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:5e46804b01ff8e3b",
      "name": "Mass2016",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0"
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
      "geom",
      "isotope"
    ],
    "matched": [
      "geom",
      "isotope"
    ],
    "missing": [
      "h2"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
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
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203250_5065abce/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203250_5065abce/answer.md
Question: Isotope Shifts section in ORCA manual - how to specify isotope masses for atoms in the coordinate input to compute isotope-shifted vibrational frequencies. Show the exact atom line format for deuterium.
Answer excerpt:
# ORCA manual KG answer

## Question

Isotope Shifts section in ORCA manual - how to specify isotope masses for atoms in the coordinate input to compute isotope-shifted vibrational frequencies. Show the exact atom line format for deuterium.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[Section] 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 | template=example_to_section | path: 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 -[DOCUMENTED_IN]-> $orca_hessian_file ... $hessian ... $vibrational_frequencies ... $normal_modes ... $atoms ... $actual_temperature ... $dipole_derivatives ... $ir_spectrum (SyntaxPattern) | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 | path: 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts /... | adaptive: fallback_same_section_support | same section: $orca_hessian_file ... $hessian ... $vibrational_frequencies ... $normal_modes ... $atoms ... $actual_temperature ... $dipole_derivatives ... $ir_spectrum (SyntaxPattern); " $vibrational_frequencies 12 ...the vibrational frequencies (in cm-1) as in the output $normal_modes 12 12 ... the vibrational normal modes in Cartesian displacements The atoms: label mass x y z !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Here we have changed 15.999 for oxygen into 18.0 in order to see the oxygen 18 effects !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! $atoms 4 C 12.0110 0.000000 0.000000 -1.149571 O 18.0000 -0.000000 -0.000000 1.149695 H 1.0080 -0.000000 1.750696 -2.275041 H 1.0080 -0.000000 -1.750696 -2.275041 $actual_temperature 0.000000 $dipole_derivatives 12 ... the dipole derivatives (Cartesian displacements) The IR spectrum wavenumber T (Concept)
...CONTENT_TRUNCATED...
cements The atoms: label mass x y z !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Here we have changed 15.999 for oxygen into 18.0 in order to see the oxygen 18 effects !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! $atoms 4 C 12.0110 0.000000 0.000000 -1.149571 O 18.0000 -0.000000 -0.000000 1.149695 H 1.0080 -0.000000 1.750696 -2.275041 H 1.0080 -0.000000 -1.750696 -2.275041 $actual_temperature 0.000000 $dipole_derivatives 12 ... the dipole derivatives (Cartesian displacements) The IR spectrum wavenumber T (Concept) | excerpt: 
[SyntaxPattern] $orca_hessian_file ... $hessian ... $vibrational_frequencies ... $normal_modes ... $atoms ... $actual_temperature ... $dipole_derivatives ... $ir_spectrum @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0 | template=generic_navigation | path: $orca_hessi

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 5
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:f02243a1cdca48ae
- pattern:0924596550513bdb
- concept:d080168f43e0df49: " $vibrational_frequencies 12 ...the vibrational frequencies (in cm-1) as in the output $normal_modes 12 12 ... the vibrational normal modes in Cartesian displa | Concept | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0
- chunk:77e4261b82ad2d38: Chunk 417 | Chunk | Chunk 417
- chunk:4452d6e773c4cf94: Chunk 438 | Chunk | Chunk 438
- section:d91065daafe4c0c1: 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.1 NMR Chemical Shifts > ORCA_manual_6_1_0
- command:6de15fe01fd9c723: !Mass2016 | SyntaxCommand | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- pattern:df12672cf0eed57b: ! STO-3G NumFreq | SyntaxPattern | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "section:f02243a1cdca48ae"
    },
    {
      "uid": "pattern:0924596550513bdb"
    },
    {
      "uid": "concept:d080168f43e0df49",
      "name": "\" $vibrational_frequencies 12 ...the vibrational frequencies (in cm-1) as in the output $normal_modes 12 12 ... the vibrational normal modes in Cartesian displa",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.8 Isotope Shifts / ORCA_manual_6_1_0"
    },
    {
      "uid": "chunk:77e4261b82ad2d38",
      "name": "Chunk 417",
      "kind": "Chunk",
      "source": "Chunk 417"
    },
    {
      "uid": "chunk:4452d6e773c4cf94",
      "name": "Chunk 438",
      "kind": "Chunk",
      "source": "Chunk 438"
    },
    {
      "uid": "section:d91065daafe4c0c1",
      "name": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.1 NMR Chemical Shifts > ORCA_manual_6_1_0"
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
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 5,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 5
  }
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203322_05c9ed85/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203322_05c9ed85/answer.md
Question: How to specify a specific isotope mass for an atom directly in the ORCA * xyz coordinate block (not via .hess file)? Is the isotope mass written as a suffix on the element symbol, or as an extra column? Show the exact syntax for deuterium in a geometry.
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify a specific isotope mass for an atom directly in the ORCA * xyz coordinate block (not via .hess file)? Is the isotope mass written as a suffix on the element symbol, or as an extra column? Show the exact syntax for deuterium in a geometry.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxPattern] Moessbauer quadrupole splitting parameter (proper coordinate system) @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0
Moessbauer quadrupole splitting parameter (proper coordinate system)

## [SyntaxBlock] *xyz @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
using the *xyz coordinate syntax

## [SyntaxPattern] *xyz coordinate syntax @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
Referenced in the discussion of coordinate input and file-open errors.

## [SyntaxBlock] * xyz @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.7 Implicit Solvation in Coupled-Cluster Methods / ORCA_manual_6_1_0
Code block: `* xyz 0 1 O ... H ... H ... *`

## [SyntaxPattern] * xyz charge multiplicity @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
coordinate input forms such as * xyz charge mult, *xyz, *xyzfile

## [SyntaxPattern] *xyz coordinate line @ 3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.3 Beyond the RI approximation_ DLPNO-NEVPT2 / ORCA_manual_6_1_0
*xyz 0 5 FeC72N2H100.xyz

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:ae271edfca55923c
- block:82363d0e41b92717
- pattern:7e139271de5b038e
- block:4b12deca195336e3
- pattern:58ef1fff1aab095f
- pattern:63fe59fef8a799df
- concept:f5d7aa3ba4929cc1: coordinate | Concept | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment | UseCase | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0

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
- block:82363d0e41b92717: *xyz
- usecase:cb8b756e8ae18005: isotope shift prediction and custom mass adjustment
- templatevar:fca934d0cabb8987: isotope_assignment

Sources:
{
  "citations": [
    {
      "uid": "pattern:ae271edfca55923c"
    },
    {
      "uid": "block:82363d0e41b92717"
    },
    {
      "uid": "pattern:7e139271de5b038e"
    },
    {
      "uid": "block:4b12deca195336e3"
    },
    {
      "uid": "pattern:58ef1fff1aab095f"
    },
    {
      "uid": "pattern:63fe59fef8a799df"
    },
    {
      "uid": "concept:f5d7aa3ba4929cc1",
      "name": "coordinate",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.1 Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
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
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "coordinate"
    ],
    "matched": [
      "coordinate"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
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
      "uid": "block:82363d0e41b92717",
      "name": "*xyz",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:cb8b756e8ae18005",
      "name": "isotope shift prediction and custom mass adjustment",
      "kind": "UseCase",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:fca934d0cabb8987",
      "name": "isotope_assignment",
      "kind": "TemplateVariable",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203632_70517c93/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203632_70517c93/answer.md
Question: ORCA input coordinate atom line format for isotopes - does ORCA use the notation where the isotope mass is appended to the element symbol like "H" followed by a number with an underscore or colon separator? What are valid element labels with isotope mass in ORCA geometry input?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA input coordinate atom line format for isotopes - does ORCA use the notation where the isotope mass is appended to the element symbol like "H" followed by a number with an underscore or colon separator? What are valid element labels with isotope mass in ORCA geometry input?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

基于当前知识图谱，我优先按受控路径、section 聚合和原文选段组织结果：
[UseCase] isotope shift prediction and custom mass adjustment @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.4 orca__vib / ORCA_manual_6_1_0 | template=head_only | Use orca_vib with manual edits to the .hess file to predict isotope shifts or apply custom atomic mass adjustments. | source excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It... | adaptive: fallback_evidence_neighbors | excerpt: orca\_vib is a small "standalone" program for performing vibrational analyses. It gives users control over parameters such as atomic masses, which influence...
[TemplateVariable] isotope_assignment @ 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.4 Keywords / ORCA_manual_6_1_0 | template=head_only | Isotopic mass or isotope specification applied to selected nuclei. | source excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common... | adaptive: fallback_evidence_neighbors | excerpt: All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax...
[Concept] most abundant isotope @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | template=head_only | Mass representation used by !Mass2016 for an element when available. | same section also has: most stable isotope (Concept) | source excerpt: Of course the calculated frequencies depend on the masses used for each... | adaptive: fallback_same_section_support | same section: most stable isotope (Concept) | excerpt: Of course the calculated frequencies depend on the masses used for each atom. While this can be influenced later through the orca\_vib routine (see Section...
[SyntaxCommand] orca @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0 | template=generic_content | path: orca -[ALIAS_OF]-> ORCA (Program) [bridge] ; ORCA -[REFINES]-> ADFT in ORCA (Concept) [bridge] | ORCA command-line executable used to run a calculation. | path: orca -[ALIAS_OF]-> ORCA (Program) [bridge] ; ORCA -[REFINES]-> ADFT in ORCA (Concept) [bridge] | source excerpt: After *setting up ORCA correctly*, you... | adaptive: expanded_to_second_hop | excerpt: After *setting up ORCA correctly*, you are ready to perform your first calculation with ORCA! Here, we will exemplarily compute the energy of a water...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- usecase:cb8b756e8ae18005
- templatevar:fca934d0cabb8987
- concept:bd14f625971b9c6b
- command:a753c3945400cd54
- program:a753c3945400cd54: ORCA | Program | 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
- recommendation:d6488d0964249e56: Call serial ORCA with full path | Recommendation | 2 Essential Calculation Elements / 2.5 Parallel and Multi-Process Runs / ORCA_manual_6_1_0
- concept:8edcbea14fbcbc2a: most stable isotope | Concept | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
- workflowstep:17463fb5cc0f52b7: For simplicity and consistency the input format is the same as that used in the *basis set fi... | WorkflowStep | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "usecase:cb8b756e8ae18005"
    },
    {
      "uid": "templatevar:fca934d0cabb8987"
    },
    {
      "uid": "concept:bd14f625971b9c6b"
    },
    {
      "uid": "command:a753c3945400cd54"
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
      "uid": "concept:8edcbea14fbcbc2a",
      "name": "most stable isotope",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflowstep:17463fb5cc0f52b7",
      "name": "For simplicity and consistency the input format is the same as that used in the *basis set fi...",
      "kind": "WorkflowStep",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0"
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


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203959_023c557a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_203959_023c557a/answer.md
Question: In the "Mass dependencies" section of the ORCA manual, how do you specify the isotope mass for individual atoms in the geometry input? What is the exact atom line syntax to give a hydrogen atom the mass of deuterium (2.014)?
Answer excerpt:
# ORCA manual KG answer

## Question

In the "Mass dependencies" section of the ORCA manual, how do you specify the isotope mass for individual atoms in the geometry input? What is the exact atom line syntax to give a hydrogen atom the mass of deuterium (2.014)?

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

## [SyntaxCommand] !Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
This can be achieved through the !Mass2016 keyword, which triggers Orca to use those atomic masses representing either the most abundant isotope or the most stable isotope (if all isotopes are unstable) of a certain element.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- pattern:1bba026a60dd5e39
- command:a753c3945400cd54
- param:a451408923a8f77e
- command:461aea817d0fac74
- pattern:da422b9d35790bf1
- command:6de15fe01fd9c723
- section:848837f86ae8a588: 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.7 Vibrational Frequencies > 4.7.1 Mass dependencies > ORCA_manual_6_1_0
- pattern:1b094ff99868b9bf: orca input redirection invocation | SyntaxPattern | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0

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
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "section:848837f86ae8a588",
      "name": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.7 Vibrational Frequencies > 4.7.1 Mass dependencies > ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1b094ff99868b9bf",
      "name": "orca input redirection invocation",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_204216_9d0a6927/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_and_d2o_20260911_041516_b4f30656/artifacts/evidence/kg_queries/20260910_204216_9d0a6927/answer.md
Question: ORCA element specification in geometry coordinates - what is the syntax for a custom atom or isotope where the element symbol is followed by a mass? Does ORCA accept "H" with a mass suffix to mean deuterium, and what exact characters separate the element from the mass (e.g. a period, comma, or nothing)?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA element specification in geometry coordinates - what is the syntax for a custom atom or isotope where the element symbol is followed by a mass? Does ORCA accept "H" with a mass suffix to mean deuterium, and what exact characters separate the element from the mass (e.g. a period, comma, or nothing)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] orca input redirection invocation @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [SyntaxParameter] ORCA input files @ 9 Utilities and Visualization / 9.2 Utility Programs / ORCA_manual_6_1_0
It is also able to generate ORCA input files

## [SyntaxPattern] NewStep ... Normal ORCA input commands ... StepEnd @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**

```
NewStep
…Normal ORCA input commands
StepEnd
```

## [SyntaxPattern] New_Command Normal ORCA input Step_End @ 8 Workflows and Automatization / 8.2 Compound / 8.2.3 Running calculations / ORCA_manual_6_1_0
New_Command Normal ORCA input Step_End

## [Program] ORCA @ 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
ORCA is available for Linux, MacOS, and Windows.

## [SyntaxCommand] Avogadro @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.4 Visualizing shielding tensors using orca__plot / ORCA_manual_6_1_0
These can be plotted for example using Avogadro...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:1b094ff99868b9bf
- param:a451408923a8f77e
- pattern:7c3d986c253e049e
- pattern:ee35166ce594c73f
- program:a753c3945400cd54
- command:cab3de0e838c17dd
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- problem:92cde0bb5bb05a35: Input geometry does not match current geometry | Problem | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:1b094ff99868b9bf"
    },
    {
      "uid": "param:a451408923a8f77e"
    },
    {
      "uid": "pattern:7c3d986c253e049e"
    },
    {
      "uid": "pattern:ee35166ce594c73f"
    },
    {
      "uid": "program:a753c3945400cd54"
    },
    {
      "uid": "command:cab3de0e838c17dd"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "problem:92cde0bb5bb05a35",
      "name": "Input geometry does not match current geometry",
      "kind": "Problem",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0"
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

