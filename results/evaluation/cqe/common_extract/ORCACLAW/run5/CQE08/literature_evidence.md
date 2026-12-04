## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192554_09ea0bd8/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192554_09ea0bd8/answer.md
Question: NEB (nudged elastic band) input syntax in ORCA 6: how to define reactant, product, number of images, climbing image NEB, and optimization of the band
Answer excerpt:
# ORCA manual KG answer

## Question

NEB (nudged elastic band) input syntax in ORCA 6: how to define reactant, product, number of images, climbing image NEB, and optimization of the band

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxCommand] ! NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB # NEB calculation

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxOption] Bond_Cutoff @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
Bond_Cutoff 1.2 # Factor to multiply sum of covalent radii of two atoms by. If the distance is smaller than the result, the atoms are considered bonded.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- block:fc702cc468cfe658
- command:a14624b12c186110
- command:1ae2919ce3f92f91
- pattern:2d4c4a5baf3f25ab
- command:8067af91a7135baf
- option:2aee53defae5fdb7
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: neb
- matched: neb
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:fc702cc468cfe658: %neb
- command:a14624b12c186110: ! NEB
- command:1ae2919ce3f92f91: !NEB-TS

### Related alternatives

- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end
- command:8067af91a7135baf: ! NEB-TS
- block:7c287728bad99d4d: %TDDFT
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END

Sources:
{
  "citations": [
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "command:a14624b12c186110"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "pattern:2d4c4a5baf3f25ab"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "option:2aee53defae5fdb7"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:d9407f54fc198673",
      "name": "%TDDFT / NROOTS 5 / IROOT 3 / END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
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
      "neb"
    ],
    "matched": [
      "neb"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify ans
...CONTENT_TRUNCATED...
4 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:2d4c4a5baf3f25ab",
      "name": "! NEB-TS %neb product \"product.xyz\" end %tddft NRoots 1 IRoot 0 end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:d9407f54fc198673",
      "name": "%TDDFT / NROOTS 5 / IROOT 3 / END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192556_28c65bc1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192556_28c65bc1/answer.md
Question: OPTTS transition state optimization and IRC intrinsic reaction coordinate input syntax in ORCA 6
Answer excerpt:
# ORCA manual KG answer

## Question

OPTTS transition state optimization and IRC intrinsic reaction coordinate input syntax in ORCA 6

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
start with trust radius 0.3 and use trust radius updat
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


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192605_ded49eea/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192605_ded49eea/answer.md
Question: NEB number of images NEB_End_XYZFile NEB_TS_XYZFile parameter and %neb block keywords for number of images and climbing image
Answer excerpt:
# ORCA manual KG answer

## Question

NEB number of images NEB_End_XYZFile NEB_TS_XYZFile parameter and %neb block keywords for number of images and climbing image

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] final.xyz @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
neb_end_xyzfile "final.xyz"

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a free-end NEB calculation: In the free-end NEB method, the endpoint images are optimized simultaneously along with the intermediate images
- [SyntaxOption] tangent: The tangent to the path at each image, τˆi , can be estimated in two ways (keyword: tangent), either by the original method or by the more numerically stable improved estimate (default option).
- [SyntaxOption] free_end_ec: the 'reactant' and 'product' endpont images, can be restrained to move along two different energy contours, E0 (given by keyword: free_end_ec) and E1 (given by keyword: free_end_ec_end)
- [SyntaxOption] neb_end_xyzfile: the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).
- [SyntaxOption] free_end: In the free-end NEB method, the endpoint images are optimized simultaneously along with the intermediate images... (keywords: free_end, free_end_type)
- [SyntaxOption] preopt_ends: This can also be achieved via the 'preopt_ends' keyword.
- [TemplateVariable] free_end_kappa: The stiffness of the harmonic restraint is g

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxOption] NEB_TS_XYZFile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.4 Generation of the initial path / ORCA_manual_6_1_0
using the 'NEB\_TS\_XYZFile' keyword.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- filetype:1e34af58489369da
- filetype:9254de0dd5f9b329
- section:aa320a254e3bbc07
- block:fc702cc468cfe658
- option:30c7e5d9e80eef4e
- option:23dc78e5fc8e4fc4
- command:1ae2919ce3f92f91: !NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
- option:2aee53defae5fdb7: Bond_Cutoff | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: neb, nebendxyzfile, nebtsxyzfile
- matched: nebendxyzfile, nebtsxyzfile, neb
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:30c7e5d9e80eef4e: neb_end_xyzfile
- block:fc702cc468cfe658: %neb
- option:23dc78e5fc8e4fc4: NEB_TS_XYZFile
- section:aa320a254e3bbc07: Same-section syntax evidence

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
      "uid": "option:23dc78e5fc8e4fc4"
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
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
      "neb",
      "nebendxyzfile",
      "nebtsxyzfile"
    ],
    "matched": [
      "nebendxyzfile",
      "nebtsxyzfile",
      "neb"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:30c7e5d9e80eef4e",
      "name": "neb_end_xyzfile",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebendxyzfile"
      ]
    },
    {
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "option:23dc78e5fc8e4fc4",
      "name": "NEB_TS_XYZFile",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.4 Generation of the initial path / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebtsxyzfile"
      ]
    },
    {
      "uid": "section:aa320a254e3bbc07",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192620_419d7adb/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_192620_419d7adb/answer.md
Question: NEB %neb block NImages number of images between endpoints keyword to generate initial band
Answer excerpt:
# ORCA manual KG answer

## Question

NEB %neb block NImages number of images between endpoints keyword to generate initial band

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: endpoints. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] NImages @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
NImages 8 # default 8. Number of images without fixed endpoints, for free_end total number of images

## [SyntaxCommand] ! NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB # NEB calculation

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxPattern] NEB reactant/product setup @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
The reactant energy minimum is inserted into the regular ORCA input file while the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*). ... This can also be achieved via the 'preopt_ends' keyword.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- pattern:2d4c4a5baf3f25ab
- block:fc702cc468cfe658
- option:2c52715bc0e198e8
- command:a14624b12c186110
- command:8067af91a7135baf
- pattern:b5299a4c2bdb9412
- usecase:69d11cb4c6bc6852: Run a free-end NEB calculation | UseCase | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nimages, endpoints
- matched: nimages, neb
- missing: endpoints
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:a14624b12c186110: ! NEB
- option:2c52715bc0e198e8: NImages
- block:fc702cc468cfe658: %neb
- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end

Sources:
{
  "citations": [
    {
      "uid": "pattern:2d4c4a5baf3f25ab"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:2c52715bc0e198e8"
    },
    {
      "uid": "command:a14624b12c186110"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412"
    },
    {
      "uid": "usecase:69d11cb4c6bc6852",
      "name": "Run a free-end NEB calculation",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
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
      "endpoints"
    ],
    "matched": [
      "nimages",
      "neb"
    ],
    "missing": [
      "endpoints"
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
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "pattern:2d4c4a5baf3f25ab",
      "name": "! NEB-TS %neb product \"product.xyz\" end %tddft NRoots 1 IRoot 0 end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_201141_2bee5bba/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_201141_2bee5bba/answer.md
Question: How to set up a Nudged Elastic Band (NEB) calculation in ORCA 6.0: NEB and NEB-CI keywords, reactants/products blocks, number of images, and how to write the %NEB block with %neb end including NImages
Answer excerpt:
# ORCA manual KG answer

## Question

How to set up a Nudged Elastic Band (NEB) calculation in ORCA 6.0: NEB and NEB-CI keywords, reactants/products blocks, number of images, and how to write the %NEB block with %neb end including NImages

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nimages, reactants, products. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## [SyntaxCommand] ! NEB-CI @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB-CI # Climbing Image NEB calculation

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxOption] Bond_Cutoff @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
Bond_Cutoff 1.2 # Factor to multiply sum of covalent radii of two atoms by. If the distance is smaller than the result, the atoms are considered bonded.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:2d4c4a5baf3f25ab
- block:fc702cc468cfe658
- command:1ae2919ce3f92f91
- command:8e377e5c7a7819aa
- command:8067af91a7135baf
- option:2aee53defae5fdb7
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nebci, nimages, reactants, products
- matched: nebci, neb
- missing: nimages, reactants, products
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:fc702cc468cfe658: %neb
- command:8e377e5c7a7819aa: ! NEB-CI
- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end
- command:1ae2919ce3f92f91: !NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "pattern:2d4c4a5baf3f25ab"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "command:8e377e5c7a7819aa"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "option:2aee53defae5fdb7"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:d9407f54fc198673",
      "name": "%TDDFT / NROOTS 5 / IROOT 3 / END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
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
      "nebci",
      "nimages",
      "reactants",
      "products"
    ],
    "matched": [
      "nebci",
      "neb"
    ],
    "missing": [
      "nimages",
      "reactants",
      "products"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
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
      "uid": "pattern:2d4c4a5baf3f25ab",
      "name": "! NEB-TS %neb product \"product.xyz\" end %tddft NRoots 1 IRoot 0 end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_201150_0d385d50/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_201150_0d385d50/answer.md
Question: ORCA NEB input block keywords: NImages, neb_end_xyzfile, neb_start_xyzfile, EndImages, Tol, MaxIter, Output_xyzfile, and how the reactant geometry block and product/end xyz file are specified in a NEB-CI calculation
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NEB input block keywords: NImages, neb_end_xyzfile, neb_start_xyzfile, EndImages, Tol, MaxIter, Output_xyzfile, and how the reactant geometry block and product/end xyz file are specified in a NEB-CI calculation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nebstartxyzfile, endimages. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] final.xyz @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
neb_end_xyzfile "final.xyz"

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] NImages @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
NImages 8 # default 8. Number of images without fixed endpoints, for free_end total number of images

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxPattern] NEB reactant/product setup @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
The reactant energy minimum is inserted into the regular ORCA input file while the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*). ... This can also be achieved via the 'preopt_ends' keyword.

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
- block:fc702cc468cfe658
- option:2c52715bc0e198e8
- option:30c7e5d9e80eef4e
- pattern:b5299a4c2bdb9412
- option:2aee53defae5fdb7: Bond_Cutoff | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- option:736d430127c62038: AbortIf_FoundIntermediate | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nimages, nebendxyzfile, nebstartxyzfile, endimages
- matched: nebendxyzfile, neb, nimages
- missing: nebstartxyzfile, endimages
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:fc702cc468cfe658: %neb
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- option:2c52715bc0e198e8: NImages
- pattern:b5299a4c2bdb9412: NEB reactant/product setup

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
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "option:2c52715bc0e198e8"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412"
    },
    {
      "uid": "option:2aee53defae5fdb7",
      "name": "Bond_Cutoff",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:736d430127c62038",
      "name": "AbortIf_FoundIntermediate",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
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
      "nimages",
      "nebendxyzfile",
      "nebstartxyzfile",
      "endimages"
    ],
    "matched": [
      "nebendxyzfile",
      "neb",
      "nimages"
    ],
    "missing": [
      "nebstartxyzfile",
      "endimages"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:fc702cc468cfe658",
      "name": "%neb",
      "kind": "SyntaxBlock",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "option:30c7e5d9e80eef4e",
      "name": "neb_end_xyzfile",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebendxyzfile"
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
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_204207_40319780/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_204207_40319780/answer.md
Question: OPTTS transition state optimization keyword, and how to request a frequency calculation after transition state optimization to obtain thermodynamic quantities (Gibbs free energy, enthalpy, entropy) with NumFreq, and Hessian restart
Answer excerpt:
# ORCA manual KG answer

## Question

OPTTS transition state optimization keyword, and how to request a frequency calculation after transition state optimization to obtain thermodynamic quantities (Gibbs free energy, enthalpy, entropy) with NumFreq, and Hessian restart

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optimization. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] transition state geometry optimization @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
Table 4.5: %geom block input keywords and options for transition state geometry optimization.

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
coefficien
...CONTENT_TRUNCATED...
d Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:378ac105ce1c3dbf
- section:77734d9396e8ae28
- option:cc8c9437ff7c790b
- command:9ff7b1a7a67e18fb
- command:2fa1bbc7a540665a
- pattern:b97d3c84a163fa70
- option:322e38129ce62c52: opt_method | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.2 Optimization and convergence of the NEB method / ORCA_manual_6_1_0
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optts, numfreq, optimization
- matched: optts, numfreq
- missing: optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- command:9ff7b1a7a67e18fb: ! NumFreq
- command:2fa1bbc7a540665a: NEB-TS
- option:322e38129ce62c52: opt_method

Sources:
{
  "citations": [
    {
      "uid": "concept:378ac105ce1c3dbf"
    },
    {
      "uid": "section:77734d9396e8ae28"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "command:2fa1bbc7a540665a"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "option:322e38129ce62c52",
      "name": "opt_method",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.2 Optimization and convergence of the NEB method / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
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
      "optts",
      "numfreq",
      "optimization"
    ],
    "matched": [
      "optts",
      "numfreq"
    ],
    "missing": [
      "optimization"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:cc8c9437ff7c790b",
      "name": "OptTS",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "optts"
      ]
    },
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
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:322e38129ce62c52",
      "name": "opt_method",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.2 Optimization and convergence of the NEB method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_210444_00f71e02/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_210444_00f71e02/answer.md
Question: ORCA transition state optimization initial Hessian: InHess, Calc_Hess, Recalc_Hess keywords in %geom block, and how to specify maxiter in %geom for OptTS
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA transition state optimization initial Hessian: InHess, Calc_Hess, Recalc_Hess keywords in %geom block, and how to specify maxiter in %geom for OptTS

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Find a transition state from a good TS guess: “If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS …”
- [SyntaxOption] Recalc_Hess: Recalc_Hess 5 # calculate the Hessian at the beginning
and recalculate it after 5,10,15,... steps
- [SyntaxOption] Calc_Hess: Calc_Hess true # calculation of the exact Hessian before the first optimization step
- [SyntaxOption] fullScan: fullScan true # do not abort the scan with !ScanTS
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trust radius update
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxCommand] ! OptTS: ``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with t

## [SyntaxOption] Calc_Hess @ 4 Structure and Reactivity / 4.3 T
...CONTENT_TRUNCATED...
4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
Recalc_Hess 5 # calculate the Hessian at the beginning
and recalculate it after 5,10,15,... steps

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxPattern] %geom / Calc_Hess true / end @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` %geom Calc_Hess true # calculation of the exact Hessian before the first optimization step
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- section:1dad1ec6e0b15ccb
- option:25cb21a483cece3e
- option:e48a0e83fd19d913
- block:8b756fe2db814cfd
- option:cc8c9437ff7c790b
- pattern:364d82d47c9aa9af
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: inhess, calchess, recalchess, geom, optts
- matched: optts, recalchess, calchess, geom, inhess
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- option:e48a0e83fd19d913: Recalc_Hess
- option:25cb21a483cece3e: Calc_Hess
- block:8b756fe2db814cfd: %geom

Sources:
{
  "citations": [
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "option:25cb21a483cece3e"
    },
    {
      "uid": "option:e48a0e83fd19d913"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "pattern:364d82d47c9aa9af"
    },
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:a2bff38389188b52",
      "name": "! B3LYP SV(P) TightSCF SlowConv OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "inhess",
      "calchess",
      "recalchess",
      "geom",
      "optts"
    ],
    "matched": [
      "optts",
      "recalchess",
      "calchess",
      "geom",
      "inhess"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:cc8c9437ff7c790b",
      "name": "OptTS",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "optts"
      ]
    },
    {
      "uid": "option:e48a0e83fd19d913",
      "name": "Recalc_Hess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "recalchess"
      ]
    },
    {
      "uid": "option:25cb21a483cece3e",
      "name": "Calc_Hess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "calchess"
      ]
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_212346_4d63aa20/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/evidence/kg_queries/20260910_212346_4d63aa20/answer.md
Question: ORCA IRC intrinsic reaction coordinate calculation: required %irc block keywords, how to provide the transition state Hessian, IRC on a transition state with an imaginary mode, and whether InHess or a .hess file is required to define the reaction direction
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA IRC intrinsic reaction coordinate calculation: required %irc block keywords, how to provide the transition state Hessian, IRC on a transition state with an imaginary mode, and whether InHess or a .hess file is required to define the reaction direction

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure an ORCA IRC run: ! IRC\n%irc\n...\nNOTE  \n• For direction=down (downhill) no initial displacement is necessary, and thus no Hessian is needed.
- [SyntaxOption] Monitor_Internals: Monitor_Internals # Up to three internal coordinates can be defined
{B 0 1} # for which the values are printed during the IRC run.
{B 1 5} # Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
- [SyntaxOption] Direction: Direction both # both - default
forward
backward
down
- [SyntaxOption] Follow_CoordType: Follow_CoordType cartesian # default and only option
- [SyntaxOption] InitHess: InitHess read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
computes a new one
read - reads the Hessian that is defined via Hess_Filename
calc_anfreq - computes the analytic Hessian
calc_numfreq - co
...CONTENT_TRUNCATED...
zations we recommend the Almloef Hessian, which is the default for minimizations. ... Read may be used to input an exact Hessian or one that has been calculated at a lower level of theory... From version 2.5.30 on this option is also available in redundant internal coordinates.

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:eb15301d463a9ce2
- section:ee61942766982988
- option:e33421cceed2e757
- option:c097b698dda06ba0
- pattern:543247a706c548db
- command:eb15301d463a9ce2
- pattern:2013fe427bb3d0e8: ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC | SyntaxPattern | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- pattern:47456cce42a26868: ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: irc, inhess
- matched: irc, inhess
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:c097b698dda06ba0: InHess
- environmentvariable:eb15301d463a9ce2: IRC
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- section:ee61942766982988: Same-section syntax evidence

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
      "uid": "option:c097b698dda06ba0"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "pattern:2013fe427bb3d0e8",
      "name": "! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:47456cce42a26868",
      "name": "! opt %geom inhess read inhessname \"h2o.hess\" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0"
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
      "irc",
      "inhess"
    ],
    "matched": [
      "irc",
      "inhess"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:c097b698dda06ba0",
      "name": "InHess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0",
      "matched_literals": [
        "inhess"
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
      "uid": "section:ee61942766982988",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}

