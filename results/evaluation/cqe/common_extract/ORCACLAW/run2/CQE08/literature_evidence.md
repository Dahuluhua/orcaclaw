## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125844_f106d55e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125844_f106d55e/answer.md
Question: Nudged Elastic Band NEB-TS syntax in ORCA 6.0, image generation, NEB-CI climbing image, and how to obtain forces/interpolate images
Answer excerpt:
# ORCA manual KG answer

## Question

Nudged Elastic Band NEB-TS syntax in ORCA 6.0, image generation, NEB-CI climbing image, and how to obtain forces/interpolate images

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Review NEB output and restart files: Output files: - Configuration and trajectory files: - basename_initial_path_trj.xyz ... - basename_MEP.allxyz: Restart file that includes the configuration of each image from the last iteration of an NEB or NEB-CI iteration ... - basename.log: A general log file containing essential information regarding the run e.g., energy, forces and step size.
- [SyntaxCommand] ! ZOOM-NEB-CI: ! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculation
- [SyntaxCommand] ! NEB-CI: ! NEB-CI # Climbing Image NEB calculation
- [SyntaxCommand] ! TIGHT-NEB-TS: ! TIGHT-NEB-TS # NEB calculation with tighter convergence criteria plus subsequent TS optimization
- [SyntaxCommand] ! ZOOM-NEB-TS: ! ZOOM-NEB-TS # NEB calculation plus zoom
...CONTENT_TRUNCATED...
S and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxCommand] ! NEB-CI @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB-CI # Climbing Image NEB calculation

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
- section:a45bb3f7c1bdf7c6
- command:8067af91a7135baf
- command:8e377e5c7a7819aa
- command:bf96732ee3f6dfdd
- usecase:7bf3bc0f935c7dd4
- command:fea43b6af1584d3f: ! NEB-IDPP | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- command:a14624b12c186110: ! NEB | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: nebts, nebci
- matched: nebts, nebci
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- command:1ae2919ce3f92f91: !NEB-TS

### Related alternatives

- command:8067af91a7135baf: ! NEB-TS
- command:8e377e5c7a7819aa: ! NEB-CI
- section:a45bb3f7c1bdf7c6: Same-section syntax evidence
- command:bf96732ee3f6dfdd: ! LOOSE-NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "command:8e377e5c7a7819aa"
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
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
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
      "nebts",
      "nebci"
    ],
    "matched": [
      "nebts",
      "nebci"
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
        "nebts",
        "nebci"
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
      "uid": "command:8e377e5c7a7819aa",
      "name": "! NEB-CI",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebci"
      ]
    },
    {
      "uid": "section:a45bb3f7c1bdf7c6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:bf96732ee3f6dfdd",
      "name": "! LOOSE-NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125846_b99f46d4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125846_b99f46d4/answer.md
Question: OPTTS transition state optimization and IRC intrinsic reaction coordinate syntax in ORCA 6.0
Answer excerpt:
# ORCA manual KG answer

## Question

OPTTS transition state optimization and IRC intrinsic reaction coordinate syntax in ORCA 6.0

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
start with trust radius 0.3 and use trust radius update
-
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


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125853_014c3b60/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125853_014c3b60/answer.md
Question: NEB number of images, NEB_End_XYZFile, neb product initial path, how to supply reactant xyzfile and product xyzfile for NEB-TS, NImages keyword
Answer excerpt:
# ORCA manual KG answer

## Question

NEB number of images, NEB_End_XYZFile, neb product initial path, how to supply reactant xyzfile and product xyzfile for NEB-TS, NImages keyword

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nebendxyzfile, nimages. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] final.xyz @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
neb_end_xyzfile "final.xyz"

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- filetype:1e34af58489369da
- filetype:9254de0dd5f9b329
- pattern:2d4c4a5baf3f25ab
- block:fc702cc468cfe658
- option:30c7e5d9e80eef4e
- command:8067af91a7135baf
- command:a14624b12c186110: ! NEB | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- pattern:b5299a4c2bdb9412: NEB reactant/product setup | SyntaxPattern | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nebendxyzfile, nebts, nimages
- matched: neb, nebts
- missing: nebendxyzfile, nimages
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:a14624b12c186110: ! NEB
- command:8067af91a7135baf: ! NEB-TS
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end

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
      "uid": "pattern:2d4c4a5baf3f25ab"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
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
      "neb",
      "nebendxyzfile",
      "nebts",
      "nimages"
    ],
    "matched": [
      "neb",
      "nebts"
    ],
    "missing": [
      "nebendxyzfile",
      "nimages"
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
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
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
      "uid": "pattern:2d4c4a5baf3f25ab",
      "name": "! NEB-TS %neb product \"product.xyz\" end %tddft NRoots 1 IRoot 0 end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125903_1b95b58c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125903_1b95b58c/answer.md
Question: NImages number of images NEB keyword, and how IRC keyword block %irc is specified in ORCA, including InitHess, MaxIter, endpoints
Answer excerpt:
# ORCA manual KG answer

## Question

NImages number of images NEB keyword, and how IRC keyword block %irc is specified in ORCA, including InitHess, MaxIter, endpoints

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: inithess. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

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

## [SyntaxOption] NImages @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
NImages 8 # default 8. Number of images without fixed endpoints, for free_end total number of images

## [SyntaxCommand] ! NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB # NEB calculation

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxPattern] MaxIter in the %mdci block @ 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0
setting MaxIter in the %mdci block to a larger value

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:eb15301d463a9ce2
- section:a45bb3f7c1bdf7c6
- option:2c52715bc0e198e8
- command:a14624b12c186110
- option:4508a9419f4e73e8
- pattern:18078816b26eb499
- pattern:b5299a4c2bdb9412: NEB reactant/product setup | SyntaxPattern | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
- usecase:c6256a83b2fde459: for i from 0 to maxIter do | UseCase | 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.12 GoTo / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nimages, neb, irc, inithess, maxiter
- matched: maxiter, neb, nimages, irc
- missing: inithess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
- command:a14624b12c186110: ! NEB
- option:2c52715bc0e198e8: NImages
- environmentvariable:eb15301d463a9ce2: IRC

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "option:2c52715bc0e198e8"
    },
    {
      "uid": "command:a14624b12c186110"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "pattern:18078816b26eb499"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:c6256a83b2fde459",
      "name": "for i from 0 to maxIter do",
      "kind": "UseCase",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.12 GoTo / ORCA_manual_6_1_0"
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
      "nimages",
      "neb",
      "irc",
      "inithess",
      "maxiter"
    ],
    "matched": [
      "maxiter",
      "neb",
      "nimages",
      "irc"
    ],
    "missing": [
      "inithess"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
      ]
    },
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
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125905_e010c36c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_125905_e010c36c/answer.md
Question: def2-TZVP basis, D3BJ dispersion, PBE0 functional, D3 correction syntax in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

def2-TZVP basis, D3BJ dispersion, PBE0 functional, D3 correction syntax in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: pbe0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword. @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword.: For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword.
- [SyntaxOption] AuxC: AuxC "def2-TZVP/C" # Auxiliary basis set for correlated calculations, e.g. RI-MP2
- [SyntaxOption] Basis: Basis "def2-TZVP" # The orbital expansion basis set
- [SyntaxOption] DecontractBas: DecontractBas false # if chosen "true" the program will decontract the orbital basis set
- [SyntaxOption] DecontractAuxJK: DecontractAuxJK false # if "true" - decontract the AuxJK basis set
- [SyntaxOption] DecontractAuxC: DecontractAuxC false # if "true" - decontract the AuxC basis set
- [SyntaxCommand] ! def2-TZVP def2/J: ! def2-TZVP def2/J
- [TemplateVariable] orbital-basis-keyword: the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword

## [SyntaxCommand] ! def2-TZVP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
! def2-TZVP

## [SyntaxOption] D3 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-B2PLYP D3 NormalPNO def2-TZVP def2-TZVP/C Opt

## [SyntaxCommand] !D3 @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0
The D3 correction can be invoked by the !D3 keyword that will automatically make use of the default Becke-Johnson damping and is thus equivalent to !D3BJ.

## [SyntaxCommand] !B2PLYP D3 @ 3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0
!B2PLYP D3

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- workflowstep:b2d3c4ea27519be2
- section:e7dbdfbd587cb179
- command:cca72a980e7b8602
- option:e531252758544024
- command:ad1ad5415c6ac2f5
- command:fee0d36b8a9cf9aa
- command:13c6ef13133d3396: ! def2-TZVP def2-TZVP/C SmallPrint Opt | SyntaxCommand | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0
- option:d7c95dd61cc35884: Basis | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: def2tzvp, d3bj, pbe0, d3
- matched: d3bj, d3, def2tzvp
- missing: pbe0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:cca72a980e7b8602: ! def2-TZVP
- option:e531252758544024: D3
- command:fee0d36b8a9cf9aa: !B2PLYP D3
- section:e7dbdfbd587cb179: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:b2d3c4ea27519be2"
    },
    {
      "uid": "section:e7dbdfbd587cb179"
    },
    {
      "uid": "command:cca72a980e7b8602"
    },
    {
      "uid": "option:e531252758544024"
    },
    {
      "uid": "command:ad1ad5415c6ac2f5"
    },
    {
      "uid": "command:fee0d36b8a9cf9aa"
    },
    {
      "uid": "command:13c6ef13133d3396",
      "name": "! def2-TZVP def2-TZVP/C SmallPrint Opt",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.12 Example_ Geometry Optimization / ORCA_manual_6_1_0"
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
      "def2tzvp",
      "d3bj",
      "pbe0",
      "d3"
    ],
    "matched": [
      "d3bj",
      "d3",
      "def2tzvp"
    ],
    "missing": [
      "pbe0"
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
      "uid": "option:e531252758544024",
      "name": "D3",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "d3bj",
        "d3"
      ]
    },
    {
      "uid": "command:fee0d36b8a9cf9aa",
      "name": "!B2PLYP D3",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.5 Dispersion Corrections / 3.5.1 Grimme's DFT-D3 and DFT-D4 / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:e7dbdfbd587cb179",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_134742_850b7924/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_134742_850b7924/answer.md
Question: NEB reactant xyzfile inline and product neb_end_xyzfile exact keyword spelling and NImages Interpolation IDPP for NEB-CI in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

NEB reactant xyzfile inline and product neb_end_xyzfile exact keyword spelling and NImages Interpolation IDPP for NEB-CI in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nebendxyzfile, nimages, idpp. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] final.xyz @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
neb_end_xyzfile "final.xyz"

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run an ORCA NEB calculation: ! NEB # NEB calculation
%neb
Product "product.xyz" # product structure. Input is mandatory.
NImages 8 # default 8.
Interpolation IDPP # Method to generate the images based on the reactant, product (and potentially TS guess)
- [SyntaxCommand] ! NEB-IDPP: ! NEB-IDPP # IDPP (Initial Path) NEB calculation - for estimation of path length
- [SyntaxCommand] ! ZOOM-NEB-CI: ! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculation
- [SyntaxCommand] ! NEB-CI: ! NEB-CI # Climbing Image NEB calculation
- [SyntaxBlock] Zoom: Options Zoom Tol_Turn_On_Zoom 0.1 # use ZOOM-NEB(-CI/TS)
- [SyntaxCommand] ! TIGHT-NEB-TS: ! TIGHT-NEB-TS # NEB calculation with tighter convergence criteria plus subsequent TS optimization
- [SyntaxCommand] ! ZOOM-NEB-TS: ! ZOOM-NEB-TS # NEB calculation plus zoomed NEB calculation plus subsequent TS optimization
- [SyntaxCommand] ! FAST-NEB-TS: ! FAST-NEB-TS # NEB calculation with one iteration only plus subsequent TS opt.

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxCommand] ! NEB-CI @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB-CI # Climbing Image NEB calculation

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- filetype:1e34af58489369da
- filetype:9254de0dd5f9b329
- section:a45bb3f7c1bdf7c6
- block:fc702cc468cfe658
- option:30c7e5d9e80eef4e
- command:8e377e5c7a7819aa
- command:a14624b12c186110: ! NEB | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- pattern:b5299a4c2bdb9412: NEB reactant/product setup | SyntaxPattern | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nebendxyzfile, nimages, idpp, nebci
- matched: nebci, neb
- missing: nebendxyzfile, nimages, idpp
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:a14624b12c186110: ! NEB
- command:8e377e5c7a7819aa: ! NEB-CI
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- section:a45bb3f7c1bdf7c6: Same-section syntax evidence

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
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "command:8e377e5c7a7819aa"
    },
    {
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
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
      "neb",
      "nebendxyzfile",
      "nimages",
      "idpp",
      "nebci"
    ],
    "matched": [
      "nebci",
      "neb"
    ],
    "missing": [
      "nebendxyzfile",
      "nimages",
      "idpp"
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
      "uid": "command:8e377e5c7a7819aa",
      "name": "! NEB-CI",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebci"
      ]
    },
    {
      "uid": "option:30c7e5d9e80eef4e",
      "name": "neb_end_xyzfile",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:a45bb3f7c1bdf7c6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_165329_41f10ecc/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/evidence/kg_queries/20260910_165329_41f10ecc/answer.md
Question: IRC intrinsic reaction coordinate input syntax keywords in ORCA: %irc block, InitHess, MaxIter, both directions, how to start IRC from a transition state
Answer excerpt:
# ORCA manual KG answer

## Question

IRC intrinsic reaction coordinate input syntax keywords in ORCA: %irc block, InitHess, MaxIter, both directions, how to start IRC from a transition state

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: inithess. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure an ORCA IRC run: ! IRC\n%irc\n...\nNOTE  \n• For direction=down (downhill) no initial displacement is necessary, and thus no Hessian is needed.
- [SyntaxOption] InitHess: InitHess read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
computes a new one
read - reads the Hessian that is defined via Hess_Filename
calc_anfreq - computes the analytic Hessian
calc_numfreq - computes the numeric Hessian
- [SyntaxOption] Monitor_Internals: Monitor_Internals # Up to three internal coordinates can be defined
{B 0 1} # for which the values are printed during the IRC run.
{B 1 5} # Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
- [SyntaxOption] Direction: Direction both # both - default
forward
backward
down
- [SyntaxOption] Follow_CoordType: Follow_CoordType cartesian # default and only option
- [SyntaxOption] SD_Corr_ParabolicFit: SD_Corr_ParabolicFit true # Do a parabolic fit for finding an optimal␣
,→correction
step length
...CONTENT_TRUNCATED...
o.hess" # input Hes

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxPattern] %casscf / CI-specific settings / ci / end @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
%casscf
...
CI specific settings
ci
MaxIter 64
...
end
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:eb15301d463a9ce2
- section:ee61942766982988
- option:e33421cceed2e757
- option:4508a9419f4e73e8
- pattern:543247a706c548db
- pattern:3607c7f9a47558f9
- command:eb15301d463a9ce2: IRC | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- pattern:18078816b26eb499: MaxIter in the %mdci block | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, inithess, maxiter
- matched: maxiter, irc
- missing: inithess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
- environmentvariable:eb15301d463a9ce2: IRC
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- pattern:3607c7f9a47558f9: %casscf / CI-specific settings / ci / end

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "section:ee61942766982988"
    },
    {
      "uid": "option:e33421cceed2e757"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "pattern:3607c7f9a47558f9"
    },
    {
      "uid": "command:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:18078816b26eb499",
      "name": "MaxIter in the %mdci block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0"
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
      "irc",
      "inithess",
      "maxiter"
    ],
    "matched": [
      "maxiter",
      "irc"
    ],
    "missing": [
      "inithess"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0",
      "matched_literals": [
        "maxiter"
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
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:3607c7f9a47558f9",
      "name": "%casscf / CI-specific settings / ci / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}

