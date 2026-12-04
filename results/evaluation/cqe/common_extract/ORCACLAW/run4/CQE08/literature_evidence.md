## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065101_efd3f837/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065101_efd3f837/answer.md
Question: NEB and NEB-TS syntax in ORCA 6.0: how to specify the number of images, NEB_End_XYZFile for reactant and product, and the CI-NEB climbing image refinement. Exact %NEB block keywords.
Answer excerpt:
# ORCA manual KG answer

## Question

NEB and NEB-TS syntax in ORCA 6.0: how to specify the number of images, NEB_End_XYZFile for reactant and product, and the CI-NEB climbing image refinement. Exact %NEB block keywords.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nebendxyzfile. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] EW-CI-NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.11 NEB-TS / ORCA_manual_6_1_0
In NEB-TS, the EW-CI-NEB method is used to partially converge to the MEP and hence saddle point...

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] NEB-TS minimal input pattern @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxCommand] ! NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
! NEB-TS

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:c31501b0f4522beb
- filetype:9254de0dd5f9b329
- pattern:1d23398e2e43d496
- block:fc702cc468cfe658
- command:8067af91a7135baf
- option:30c7e5d9e80eef4e
- command:1ae2919ce3f92f91: !NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
- usecase:7bf3bc0f935c7dd4: Find a transition state with NEB-TS | UseCase | 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nebts, nebendxyzfile, cineb
- matched: neb, nebts, cineb
- missing: nebendxyzfile
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:1ae2919ce3f92f91: !NEB-TS
- concept:c31501b0f4522beb: EW-CI-NEB
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- block:fc702cc468cfe658: %neb

Sources:
{
  "citations": [
    {
      "uid": "concept:c31501b0f4522beb"
    },
    {
      "uid": "filetype:9254de0dd5f9b329"
    },
    {
      "uid": "pattern:1d23398e2e43d496"
    },
    {
      "uid": "block:fc702cc468cfe658"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:7bf3bc0f935c7dd4",
      "name": "Find a transition state with NEB-TS",
      "kind": "UseCase",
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "neb",
      "nebts",
      "nebendxyzfile",
      "cineb"
    ],
    "matched": [
      "neb",
      "nebts",
      "cineb"
    ],
    "missing": [
      "nebendxyzfile"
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
      "uid": "concept:c31501b0f4522beb",
      "name": "EW-CI-NEB",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.11 NEB-TS / ORCA_manual_6_1_0",
      "matched_literals": [
        "cineb"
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
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065103_5b5f29f7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065103_5b5f29f7/answer.md
Question: OPTTS (transition state optimization) and IRC in ORCA 6.0: how to perform a TS optimization with numerical frequencies and TightOpt, and how to run an IRC starting from a transition state. Exact keywords and %irc block.
Answer excerpt:
# ORCA manual KG answer

## Question

OPTTS (transition state optimization) and IRC in ORCA 6.0: how to perform a TS optimization with numerical frequencies and TightOpt, and how to run an IRC starting from a transition state. Exact keywords and %irc block.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TIGHTOPT @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0
TIGHTOPT

## [Conceptual context] SLOPPYOPT @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.8 Exploring geometrical diversity_ the GOAT-DIVERSITY option / ORCA_manual_6_1_0
SLOPPYOPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Scale_Init_Displ 0.1 # step size for initial displacement from TS.: Scale_Init_Displ 0.1 # step size for initial displacement from TS.
- [SyntaxOption] Monitor_Internals: Monitor_Internals # Up to three internal coordinates can be defined
{B 0 1} # for which the values are printed during the IRC run.
{B 1 5} # Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
- [SyntaxOption] Interpolate_only: Interpolate_only true # Only allow interpolation for parabolic fit, not
extrapolation
- [SyntaxOption] Adapt_Scale_Displ: Adapt_Scale_Displ
...CONTENT_TRUNCATED...
␣
,→a.u.
- [SyntaxOption] Follow_CoordType: Follow_CoordType cartesian # default and only option

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:4a495c21dbfb5dac
- environmentvariable:a70e77855a9127ad
- section:ee61942766982988
- option:cc8c9437ff7c790b
- command:eb15301d463a9ce2
- command:697dfe5b77277310
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block | SyntaxPattern | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: optts, irc, ts, tightopt
- matched: tightopt, optts, irc, ts
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- command:eb15301d463a9ce2: IRC
- environmentvariable:4a495c21dbfb5dac: TIGHTOPT
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:4a495c21dbfb5dac"
    },
    {
      "uid": "environmentvariable:a70e77855a9127ad"
    },
    {
      "uid": "section:ee61942766982988"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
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
      "optts",
      "irc",
      "ts",
      "tightopt"
    ],
    "matched": [
      "tightopt",
      "optts",
      "irc",
      "ts"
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
      "uid": "command:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "environmentvariable:4a495c21dbfb5dac",
      "name": "TIGHTOPT",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.3 The final ensemble / ORCA_manual_6_1_0",
      "matched_literals": [
        "tightopt"
      ]
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065144_c33641bf/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_065144_c33641bf/answer.md
Question: ORCA frequency calculation to obtain thermochemistry: how to get enthalpy, entropy and Gibbs free energy corrections (NumFreq), and the printlevel for vibrational frequencies needed for IRC and TS verification
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA frequency calculation to obtain thermochemistry: how to get enthalpy, entropy and Gibbs free energy corrections (NumFreq), and the printlevel for vibrational frequencies needed for IRC and TS verification

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] transition state (TS) @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
A method determining the IRC is thus useful to determine whether a transition state is directly connected to a given reactant and/or a product.

## [Conceptual context] Intrinsic Reaction Coordinate (IRC) @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
The Intrinsic Reaction Coordinate (IRC) is a special form of a minimum energy path, connecting a transition state (TS) with its downhill-nearest intermediates. A method determining the IRC is thus useful to determine whether a transition state is directly connected to a given reactant and/or a product.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run IRC together with transition-state and frequency keywords when needed: "The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."
- [SyntaxOption] %irc: if no Hessian is defin
...CONTENT_TRUNCATED...
, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... ```
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [EnvironmentVariable] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

## [SyntaxCommand] NEB-TS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:33f8957ab598c14e
- concept:d171c177960a818c
- section:63ebeb1aad73d7ba
- command:9ff7b1a7a67e18fb
- environmentvariable:eb15301d463a9ce2
- command:2fa1bbc7a540665a
- pattern:b97d3c84a163fa70: PHVA input example | SyntaxPattern | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- templatevar:e4e103cde3b327db: Run type NumFreq | TemplateVariable | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: numfreq, irc, ts
- matched: numfreq, irc, ts
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- environmentvariable:eb15301d463a9ce2: IRC
- concept:33f8957ab598c14e: transition state (TS)
- command:2fa1bbc7a540665a: NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "concept:33f8957ab598c14e"
    },
    {
      "uid": "concept:d171c177960a818c"
    },
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "command:2fa1bbc7a540665a"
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
      "numfreq",
      "irc",
      "ts"
    ],
    "matched": [
      "numfreq",
      "irc",
      "ts"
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
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "concept:33f8957ab598c14e",
      "name": "transition state (TS)",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "ts"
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


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_082520_a964e3a3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_082520_a964e3a3/answer.md
Question: ORCA NEB-TS %neb block: keyword to set the number of images (NImages) and to specify the climbing image. Also whether NEB-TS needs a frequency/NumFreq companion and what files it writes for the highest energy image or transition state guess.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NEB-TS %neb block: keyword to set the number of images (NImages) and to specify the climbing image. Also whether NEB-TS needs a frequency/NumFreq companion and what files it writes for the highest energy image or transition state guess.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nimages, numfreq. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run an ORCA NEB calculation: ! NEB # NEB calculation
%neb
Product "product.xyz" # product structure. Input is mandatory.
NImages 8 # default 8.
Interpolation IDPP # Method to generate the images based on the reactant, product (and potentially TS guess)
- [SyntaxCommand] ! TIGHT-NEB-TS: ! TIGHT-NEB-TS # NEB calculation with tighter convergence criteria plus subsequent TS optimization
- [SyntaxCommand] ! ZOOM-NEB-TS: ! ZOOM-NEB-TS # NEB calculation plus zoomed NEB calculation plus subsequent TS optimization
- [SyntaxCommand] ! FAST-NEB-TS: ! FAST-NEB-TS # NEB calculation with one iteration only plus subsequent TS opt.
- [SyntaxCommand] ! LOOSE-NEB-TS: ! LOOSE-NEB-TS # NEB calculation with default convergence criteria from NEB-TS
- [SyntaxBlock] Zoom: Options Zoom Tol_Turn_On_Zoom 0.1 # use ZOOM-NEB(-CI/TS)
- [SyntaxCommand] ! NEB-IDPP: ! NEB-IDPP # IDPP (Initial Path) NEB calculation - for estimation of path length
- [SyntaxCommand] ! ZOOM-NEB-CI: ! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculatio

## [SyntaxCommand] ! NEB-TS @ 4 Structure and
...CONTENT_TRUNCATED...
n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## [SyntaxCommand] ! LOOSE-NEB-TS @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! LOOSE-NEB-TS # NEB calculation with default convergence criteria from NEB-TS

## [UseCase] Find a transition state with NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
The most common use of the NEB method is to find the highest energy saddle point on the potential energy surface specifying the transition state ... Another method for finding a first-order saddle point is the NEB-TS ... Next a TS optimization is performed on the CI from the NEB run.

## [SyntaxCommand] ! NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB # NEB calculation

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:a45bb3f7c1bdf7c6
- command:8067af91a7135baf
- command:1ae2919ce3f92f91
- command:bf96732ee3f6dfdd
- usecase:7bf3bc0f935c7dd4
- command:a14624b12c186110
- command:fea43b6af1584d3f: ! NEB-IDPP | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- pattern:b5299a4c2bdb9412: NEB reactant/product setup | SyntaxPattern | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nebts, neb, nimages, numfreq
- matched: nebts, neb
- missing: nimages, numfreq
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:8067af91a7135baf: ! NEB-TS
- command:1ae2919ce3f92f91: !NEB-TS
- command:a14624b12c186110: ! NEB
- command:bf96732ee3f6dfdd: ! LOOSE-NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "command:8067af91a7135baf"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "command:bf96732ee3f6dfdd"
    },
    {
      "uid": "usecase:7bf3bc0f935c7dd4"
    },
    {
      "uid": "command:a14624b12c186110"
    },
    {
      "uid": "command:fea43b6af1584d3f",
      "name": "! NEB-IDPP",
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
      "nebts",
      "neb",
      "nimages",
      "numfreq"
    ],
    "matched": [
      "nebts",
      "neb"
    ],
    "missing": [
      "nimages",
      "numfreq"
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
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0",
      "matched_literals": [
        "nebts",
        "neb"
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
      "uid": "command:bf96732ee3f6dfdd",
      "name": "! LOOSE-NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_235305_e9f92743/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_235305_e9f92743/answer.md
Question: How to run a transition state optimization (OptTS) and Intrinsic Reaction Coordinate (IRC) calculation in ORCA 6.0? Show the input block syntax for OptTS, and for IRC, and how to request thermochemistry with frequencies.
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a transition state optimization (OptTS) and Intrinsic Reaction Coordinate (IRC) calculation in ORCA 6.0? Show the input block syntax for OptTS, and for IRC, and how to request thermochemistry with frequencies.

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

- [workflow] Find a transition state from a good TS guess: “If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS …”
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trust radius update
- [SyntaxOption] Hybrid_Hess: Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian with
exact calculation for atoms 0, 1, 5 and 6
- [SyntaxOption] TS_Active_Atoms: "See keywords TS_Active_Atom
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


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_235320_1952ab9c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260912_235320_1952ab9c/answer.md
Question: ORCA 6 Intrinsic Reaction Coordinate IRC input block syntax, and the Freq keyword for thermochemistry output giving Gibbs free energy, enthalpy, entropy.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 Intrinsic Reaction Coordinate IRC input block syntax, and the Freq keyword for thermochemistry output giving Gibbs free energy, enthalpy, entropy.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
FREQ

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure an ORCA IRC run: ! IRC\n%irc\n...\nNOTE  \n• For direction=down (downhill) no initial displacement is necessary, and thus no Hessian is needed.
- [SyntaxOption] Monitor_Internals: Monitor_Internals # Up to three internal coordinates can be defined
{B 0 1} # for which the values are printed during the IRC run.
{B 1 5} # Possible are (B)onds, (A)ngles, (D)ihedrals and (I)mpropers
- [SyntaxOption] Follow_CoordType: Follow_CoordType cartesian # default and only option
- [SyntaxOption] InitHess: InitHess read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
computes a new one
read - reads the Hessian that is defined via Hess_Filename
calc_anfreq - computes the analytic Hessian
calc_numfre
...CONTENT_TRUNCATED...
nding an optimal␣
,→correction
step length
- [TemplateVariable] Monitor_Internals coordinate specifier: Monitor_In

## [SyntaxPattern] ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... ```

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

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

- environmentvariable:b0038f6cab2d16eb
- environmentvariable:eb15301d463a9ce2
- section:ee61942766982988
- pattern:2013fe427bb3d0e8
- pattern:543247a706c548db
- pattern:a2daa09f2efbd213
- option:ed148755b49baf22: TightSCF | SyntaxOption | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
- option:97aa020ad93cc633: SOSCF | SyntaxOption | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: irc, freq
- matched: freq, irc
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:b0038f6cab2d16eb: FREQ
- environmentvariable:eb15301d463a9ce2: IRC
- pattern:2013fe427bb3d0e8: ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:b0038f6cab2d16eb"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "section:ee61942766982988"
    },
    {
      "uid": "pattern:2013fe427bb3d0e8"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "pattern:a2daa09f2efbd213"
    },
    {
      "uid": "option:ed148755b49baf22",
      "name": "TightSCF",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:97aa020ad93cc633",
      "name": "SOSCF",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0"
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
      "irc",
      "freq"
    ],
    "matched": [
      "freq",
      "irc"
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
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "pattern:2013fe427bb3d0e8",
      "name": "! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260913_014743_35faed06/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/evidence/kg_queries/20260913_014743_35faed06/answer.md
Question: ORCA 6 IRC %irc block InitHess option syntax — what are valid values (read, calc_numfreq, calc_anfreq) and how does Mode work? Also what causes a segfault when InitHess calc_anfreq is used without an existing hessian file?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 IRC %irc block InitHess option syntax — what are valid values (read, calc_numfreq, calc_anfreq) and how does Mode work? Also what causes a segfault when InitHess calc_anfreq is used without an existing hessian file?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: calcnumfreq, calcanfreq. This is identity coverage, not a completeness/correctness decision.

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
- [SyntaxOption] SD_Corr_ParabolicFit: SD_Corr_Par
...CONTENT_TRUNCATED...
no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxOption] InitHess @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
InitHess read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
computes a new one
read - reads the Hessian that is defined via Hess_Filename
calc_anfreq - computes the analytic Hessian
calc_numfreq - computes the numeric Hessian

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxParameter] Hess_Filename @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
Hess_Filename "h2o.hess" # input Hessian for initial displacement, must be used
together with InitHess = read

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- environmentvariable:eb15301d463a9ce2
- section:ee61942766982988
- option:e33421cceed2e757
- option:bcf3d52e8732e098
- pattern:543247a706c548db
- param:9519aac67a36a2dc
- command:eb15301d463a9ce2: IRC | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- option:061c2a857804710b: Follow_CoordType | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, inithess, calcnumfreq, calcanfreq
- matched: inithess, irc
- missing: calcnumfreq, calcanfreq
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:bcf3d52e8732e098: InitHess
- environmentvariable:eb15301d463a9ce2: IRC
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- param:9519aac67a36a2dc: Hess_Filename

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
      "uid": "option:bcf3d52e8732e098"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "param:9519aac67a36a2dc"
    },
    {
      "uid": "command:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:061c2a857804710b",
      "name": "Follow_CoordType",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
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
      "irc",
      "inithess",
      "calcnumfreq",
      "calcanfreq"
    ],
    "matched": [
      "inithess",
      "irc"
    ],
    "missing": [
      "calcnumfreq",
      "calcanfreq"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:bcf3d52e8732e098",
      "name": "InitHess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "inithess"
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
      "uid": "param:9519aac67a36a2dc",
      "name": "Hess_Filename",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}

