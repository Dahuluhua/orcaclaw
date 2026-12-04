## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104933_52be65af/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104933_52be65af/answer.md
Question: How to set up a Nudged Elastic Band (NEB) calculation in ORCA, including the %NEB block, number of images, and NEB-TS detection of the highest energy image?
Answer excerpt:
# ORCA manual KG answer

## Question

How to set up a Nudged Elastic Band (NEB) calculation in ORCA, including the %NEB block, number of images, and NEB-TS detection of the highest energy image?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxCommand] ! LOOSE-NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! LOOSE-NEB-TS # NEB calculation with default convergence criteria from NEB-TS

## [UseCase] Find a transition state with NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
The most common use of the NEB method is to find the highest energy saddle point on the potential energy surface specifying the transition state ... Another method for finding a first-order saddle point is the NEB-TS ... Next a TS optimization is performed on the CI from the NEB run.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- command:1ae2919ce3f92f91
- pattern:2d4c4a5baf3f25ab
- block:fc702cc468cfe658
- command:8067af91a7135baf
- command:bf96732ee3f6dfdd
- usecase:7bf3bc0f935c7dd4
- command:fea43b6af1584d3f: ! NEB-IDPP | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- option:2aee53defae5fdb7: Bond_Cutoff | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: neb, nebts
- matched: neb, nebts
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- command:1ae2919ce3f92f91: !NEB-TS

### Related alternatives

- command:8067af91a7135baf: ! NEB-TS
- block:fc702cc468cfe658: %neb
- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end
- command:bf96732ee3f6dfdd: ! LOOSE-NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "pattern:2d4c4a5baf3f25ab"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "command:bf96732ee3f6dfdd"
    },
    {
      "uid": "usecase:7bf3bc0f935c7dd4"
    },
    {
      "uid": "command:fea43b6af1584d3f",
      "name": "! NEB-IDPP",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:2aee53defae5fdb7",
      "name": "Bond_Cutoff",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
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
    "section_group_count": 3
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "neb",
      "nebts"
    ],
    "matched": [
      "neb",
      "nebts"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb",
        "nebts"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebts"
      ]
    },
    {
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:2d4c4a5baf3f25ab",
      "name": "! NEB-TS %neb product \"product.xyz\" end %tddft NRoots 1 IRoot 0 end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:bf96732ee3f6dfdd",
      "name": "! LOOSE-NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104934_d1491b11/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104934_d1491b11/answer.md
Question: ORCA OPTTS transition state optimization and IRC intrinsic reaction coordinate calculation syntax and keywords
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA OPTTS transition state optimization and IRC intrinsic reaction coordinate calculation syntax and keywords

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Transition-state search setup: If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS ... You need a good guess of the TS structure. Relaxed surface scans can help in almost all cases ... For TS optimization ... an exact Hessian, a Hybrid Hessian or a modification of selected second derivatives is necessary ...
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxOption] Calc_Hess: Calc_Hess true # calculation of the exact Hessian before the first optimization step
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trus
...CONTENT_TRUNCATED...
eactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] NEB-TS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:eb15301d463a9ce2
- section:1dad1ec6e0b15ccb
- command:697dfe5b77277310
- command:2fa1bbc7a540665a
- command:a2bff38389188b52
- option:cc8c9437ff7c790b
- option:f224497cdbac2de2: TS_Mode | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- pattern:1d23398e2e43d496: NEB-TS minimal input pattern | SyntaxPattern | 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: optts, irc
- matched: optts, irc
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:697dfe5b77277310: ! OptTS
- environmentvariable:eb15301d463a9ce2: IRC
- command:2fa1bbc7a540665a: NEB-TS
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "command:2fa1bbc7a540665a"
    },
    {
      "uid": "command:a2bff38389188b52"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "option:f224497cdbac2de2",
      "name": "TS_Mode",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1d23398e2e43d496",
      "name": "NEB-TS minimal input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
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
      "optts",
      "irc"
    ],
    "matched": [
      "optts",
      "irc"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "optts"
      ]
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:a2bff38389188b52",
      "name": "! B3LYP SV(P) TightSCF SlowConv OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104944_851e44ac/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104944_851e44ac/answer.md
Question: ORCA %neb block options: NImages, number of images, neb_end_xyzfile, driven path, climbing image, spring constant, and how NEB-TS automatically performs TS optimization and IRC from the climbing image
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %neb block options: NImages, number of images, neb_end_xyzfile, driven path, climbing image, spring constant, and how NEB-TS automatically performs TS optimization and IRC from the climbing image

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nimages, nebendxyzfile, ts. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] final.xyz @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
neb_end_xyzfile "final.xyz"

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Prepare NEB endpoints before running the path optimization: The reactant and product configurations should be optimized a priori by relaxing to energy minima on the PES... This can also be achieved via the 'preopt_ends' keyword.
- [SyntaxOption] neb_end_xyzfile: the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).
- [SyntaxOption] free_end_type: Three different variants of the free-end NEB method (keywords: free_end, free_end_type) are included in ORCA: where (i) ... (ii) ... (iii) ...
- [SyntaxOption] tangent: The tangent to the path at each image, τˆi , can be estimated in two ways (keyword: tangent), either by t
...CONTENT_TRUNCATED...
s can also be achieved via the 'preopt_ends' keyword.

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 11
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- filetype:1e34af58489369da
- filetype:9254de0dd5f9b329
- section:aa320a254e3bbc07
- block:fc702cc468cfe658
- option:30c7e5d9e80eef4e
- command:1ae2919ce3f92f91
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block | SyntaxPattern | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
- section:005e7a0f221a4dde: 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.12 FAST-NEB-TS and LOOSE-NEB-TS / ORCA_manual_6_1_0 | Section | 4 Structure and Reactivity > 4.6 Nudged Elastic Band Method > 4.6.12 FAST-NEB-TS and LOOSE-NEB-TS > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nimages, nebendxyzfile, nebts, ts
- matched: nebts, neb
- missing: nimages, nebendxyzfile, ts
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:1ae2919ce3f92f91: !NEB-TS
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- block:fc702cc468cfe658: %neb
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block

Sources:
{
  "citations": [
    {
      "uid": "filetype:1e34af58489369da"
    },
    {
      "uid": "filetype:9254de0dd5f9b329"
    },
    {
      "uid": "section:aa320a254e3bbc07"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:005e7a0f221a4dde",
      "name": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.12 FAST-NEB-TS and LOOSE-NEB-TS / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "4 Structure and Reactivity > 4.6 Nudged Elastic Band Method > 4.6.12 FAST-NEB-TS and LOOSE-NEB-TS > ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 11,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "neb",
      "nimages",
      "nebendxyzfile",
      "nebts",
      "ts"
    ],
    "matched": [
      "nebts",
      "neb"
    ],
    "missing": [
      "nimages",
      "nebendxyzfile",
      "ts"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb",
        "nebts"
      ]
    },
    {
      "uid": "option:30c7e5d9e80eef4e",
      "name": "neb_end_xyzfile",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104945_29404e56/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_104945_29404e56/answer.md
Question: ORCA transition state thermochemistry: how to obtain delta G, delta H, delta S of activation from a TS frequency calculation and reactant frequency calculation (NumFreq, AnFreq)
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA transition state thermochemistry: how to obtain delta G, delta H, delta S of activation from a TS frequency calculation and reactant frequency calculation (NumFreq, AnFreq)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ts. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run IRC together with transition-state and frequency keywords when needed: "The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... ```
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxCommand] ! AnFreq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxCommand] NEB-TS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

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

## [SyntaxBlock] * xyz 0 2 @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- section:63ebeb1aad73d7ba
- command:9ff7b1a7a67e18fb
- command:35856428e565ed97
- command:2fa1bbc7a540665a
- pattern:b97d3c84a163fa70
- block:50f81d37a217c423
- command:e5263b7c3a09eddd: ScanTS | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- option:e33421cceed2e757: %irc | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ts, numfreq, anfreq
- matched: numfreq, anfreq
- missing: ts
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- command:35856428e565ed97: ! AnFreq
- command:2fa1bbc7a540665a: NEB-TS
- section:63ebeb1aad73d7ba: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:63ebeb1aad73d7ba"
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
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "block:50f81d37a217c423"
    },
    {
      "uid": "command:e5263b7c3a09eddd",
      "name": "ScanTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e33421cceed2e757",
      "name": "%irc",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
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
    "section_group_count": 3
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ts",
      "numfreq",
      "anfreq"
    ],
    "matched": [
      "numfreq",
      "anfreq"
    ],
    "missing": [
      "ts"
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
    },
    {
      "uid": "section:63ebeb1aad73d7ba",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_105154_6a0005c5/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_105154_6a0005c5/answer.md
Question: ORCA PBE0 D3BJ def2-TZVP RIJCOSX def2/J keyword line syntax and D3 dispersion correction
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA PBE0 D3BJ def2-TZVP RIJCOSX def2/J keyword line syntax and D3 dispersion correction

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pbe0, d3bj. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] !PBE0 DEF2-SVP %TDDFT NROOTS 5 IROOT 2 NACME TRUE ETF TRUE END * xyz 0 1 O 0.000000000 0.000000000 0.611403292 C 0.000000000 0.000000000 -0.613232096 H 0.931880792 0.000000000 -1.200880848 H -0.931880792 0.000000000 -1.200880848 * @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
```
!PBE0 DEF2-SVP
%TDDFT NROOTS 5
IROOT 2
NACME TRUE
ETF TRUE
END
* xyz 0 1
O 0.000000000 0.000000000 0.611403292
C 0.000000000 0.000000000 -0.613232096
H 0.931880792 0.000000000 -1.200880848
H -0.931880792 0.000000000 -1.200880848
*

## [SyntaxCommand] !PBE0 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
!PBE0 DEF2-SVP TIGHTSCF

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

## [SyntaxCommand] !RIJCOSX @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / 2.8.4 RIJCOSX / ORCA_manual_6_1_0
The RIJCOSX approximation can be invoked by the !RIJCOSX keyword:

## [SyntaxOption] def2/J @ 2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0
Split-RI-J using the def2/J auxiliary basis is the default for non-hybrid DFT. RIJCOSX using the def2/J auxiliary basis is the default for hybrid DFT.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflowstep:b2d3c4ea27519be2
- pattern:553b51c5c5ed814c
- command:82b9c8f2e6db93d8
- command:cca72a980e7b8602
- command:3c6b93b685f76706
- option:e745466301ea0ab4
- command:2d6d3a9d30bda3a5: ! RIJCOSX | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: pbe0, d3bj, def2tzvp, rijcosx, def2j
- matched: def2tzvp, def2j, rijcosx
- missing: pbe0, d3bj
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- option:e745466301ea0ab4: def2/J
- command:2d6d3a9d30bda3a5: ! RIJCOSX
- command:82b9c8f2e6db93d8: !PBE0

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:b2d3c4ea27519be2"
    },
    {
      "uid": "pattern:553b51c5c5ed814c"
    },
    {
      "uid": "command:82b9c8f2e6db93d8"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "command:3c6b93b685f76706"
    },
    {
      "uid": "option:e745466301ea0ab4"
    },
    {
      "uid": "command:2d6d3a9d30bda3a5",
      "name": "! RIJCOSX",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:d7c95dd61cc35884",
      "name": "Basis",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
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
      "pbe0",
      "d3bj",
      "def2tzvp",
      "rijcosx",
      "def2j"
    ],
    "matched": [
      "def2tzvp",
      "def2j",
      "rijcosx"
    ],
    "missing": [
      "pbe0",
      "d3bj"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:cca72a980e7b8602",
      "name": "! def2-TZVP",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2tzvp"
      ]
    },
    {
      "uid": "option:e745466301ea0ab4",
      "name": "def2/J",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.8 Resolution-of-the-Identity (RI) / ORCA_manual_6_1_0",
      "matched_literals": [
        "def2j"
      ]
    },
    {
      "uid": "command:2d6d3a9d30bda3a5",
      "name": "! RIJCOSX",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0",
      "matched_literals": [
        "rijcosx"
      ]
    },
    {
      "uid": "command:82b9c8f2e6db93d8",
      "name": "!PBE0",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_112706_d6915b42/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_112706_d6915b42/answer.md
Question: ORCA NEB number of images keyword NImages and how to set the number of intermediate images between reactant and product in the %neb block
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NEB number of images keyword NImages and how to set the number of intermediate images between reactant and product in the %neb block

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: images. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run an ORCA NEB calculation: ! NEB # NEB calculation
%neb
Product "product.xyz" # product structure. Input is mandatory.
NImages 8 # default 8.
Interpolation IDPP # Method to generate the images based on the reactant, product (and potentially TS guess)
- [SyntaxBlock] Zoom: Options Zoom Tol_Turn_On_Zoom 0.1 # use ZOOM-NEB(-CI/TS)
- [SyntaxCommand] ! TIGHT-NEB-TS: ! TIGHT-NEB-TS # NEB calculation with tighter convergence criteria plus subsequent TS optimization
- [SyntaxCommand] ! ZOOM-NEB-TS: ! ZOOM-NEB-TS # NEB calculation plus zoomed NEB calculation plus subsequent TS optimization
- [SyntaxCommand] ! NEB-IDPP: ! NEB-IDPP # IDPP (Initial Path) NEB calculation - for estimation of path length
- [SyntaxCommand] ! FAST-NEB-TS: ! FAST-NEB-TS # NEB calculation with one iteration only plus subsequent TS opt.
- [SyntaxCommand] ! LOOSE-NEB-TS: ! LOOSE-NEB-TS # NEB calculation with default convergence criteria from NEB-TS
- [SyntaxCommand] ! ZOOM-NEB-CI: ! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculatio

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] NImages @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
NImages 8 # default 8. Number of images without fixed endpoints, for free_end total number of images

## [UseCase] Run a free-end NEB calculation @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
In the free-end NEB method, the endpoint images are optimized simultaneously along with the intermediate images

## [SyntaxCommand] ! NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB # NEB calculation

## [SyntaxOption] PLOT @ 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0
In combination with PLOT keyword, the corresponding zeeman_energy_xxx.png images will be produced.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:a45bb3f7c1bdf7c6
- block:fc702cc468cfe658
- option:2c52715bc0e198e8
- usecase:69d11cb4c6bc6852
- command:a14624b12c186110
- option:32fa6e1b78a9d402
- pattern:b5299a4c2bdb9412: NEB reactant/product setup | SyntaxPattern | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
- option:025f0ba81c73b555: ZEEM | SyntaxOption | 5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nimages, images
- matched: nimages, neb
- missing: images
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:a14624b12c186110: ! NEB
- option:2c52715bc0e198e8: NImages
- option:32fa6e1b78a9d402: PLOT
- section:a45bb3f7c1bdf7c6: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:2c52715bc0e198e8"
    },
    {
      "uid": "usecase:69d11cb4c6bc6852"
    },
    {
      "uid": "command:a14624b12c186110"
    },
    {
      "uid": "option:32fa6e1b78a9d402"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:025f0ba81c73b555",
      "name": "ZEEM",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "neb",
      "nimages",
      "images"
    ],
    "matched": [
      "nimages",
      "neb"
    ],
    "missing": [
      "images"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "option:2c52715bc0e198e8",
      "name": "NImages",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "nimages"
      ]
    },
    {
      "uid": "option:32fa6e1b78a9d402",
      "name": "PLOT",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.34 Interface to SINGLE__ANISO Module / 5.34.3 Reference List of CASSCF_ANISO Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:a45bb3f7c1bdf7c6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_112707_36f98a74/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/evidence/kg_queries/20260910_112707_36f98a74/answer.md
Question: Does ORCA NEB-TS automatically run a transition state optimization and IRC after finding the climbing image, and what are the NEB-TS specific options for number of images and convergence
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA NEB-TS automatically run a transition state optimization and IRC after finding the climbing image, and what are the NEB-TS specific options for number of images and convergence

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: specific. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC keyword @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
"The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run IRC together with transition-state and frequency keywords when needed: "The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] IRC trajectory XYZ files: A final trajectory (_IRC_Full_trj.xyz) is generated ... Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxCommand] NEB-TS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxBlock] * xyz 0 2 @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- concept:6608978c61df0ded
- section:63ebeb1aad73d7ba
- command:8067af91a7135baf
- option:e33421cceed2e757
- command:2fa1bbc7a540665a
- block:50f81d37a217c423
- command:e5263b7c3a09eddd: ScanTS | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- command:1ae2919ce3f92f91: !NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nebts, irc, specific
- matched: nebts, irc
- missing: specific
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:8067af91a7135baf: ! NEB-TS
- concept:6608978c61df0ded: IRC keyword
- command:2fa1bbc7a540665a: NEB-TS
- section:63ebeb1aad73d7ba: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:6608978c61df0ded"
    },
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "option:e33421cceed2e757"
    },
    {
      "uid": "command:2fa1bbc7a540665a"
    },
    {
      "uid": "block:50f81d37a217c423"
    },
    {
      "uid": "command:e5263b7c3a09eddd",
      "name": "ScanTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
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
    "section_group_count": 3
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nebts",
      "irc",
      "specific"
    ],
    "matched": [
      "nebts",
      "irc"
    ],
    "missing": [
      "specific"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebts"
      ]
    },
    {
      "uid": "concept:6608978c61df0ded",
      "name": "IRC keyword",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:63ebeb1aad73d7ba",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}

