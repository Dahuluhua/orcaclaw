## output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/evidence/kg_queries/20260913_054742_c710100e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/evidence/kg_queries/20260913_054742_c710100e/answer.md
Question: How to run a transition state optimization (OptTS) with numerical frequencies (NumFreq) and IRC in ORCA? What is the exact keyword syntax for OptTS, NumFreq, and IRC blocks including follow path and coordinate handling?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a transition state optimization (OptTS) with numerical frequencies (NumFreq) and IRC in ORCA? What is the exact keyword syntax for OptTS, NumFreq, and IRC blocks including follow path and coordinate handling?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run IRC together with transition-state and frequency keywords when needed: "The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] IRC trajectory XYZ files: A final trajectory (_IRC_Full_trj.xyz) is generated ... Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 9
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:63ebeb1aad73d7ba
- option:cc8c9437ff7c790b
- command:9ff7b1a7a67e18fb
- command:eb15301d463a9ce2
- command:697dfe5b77277310
- command:a2bff38389188b52
- command:2fa1bbc7a540665a: NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- chunk:55b538e92bfabbeb: Chunk 399 | Chunk | Chunk 399

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: optts, numfreq, irc
- matched: optts, numfreq, irc
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- command:9ff7b1a7a67e18fb: ! NumFreq
- command:eb15301d463a9ce2: IRC
- command:2fa1bbc7a540665a: NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "command:a2bff38389188b52"
    },
    {
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "chunk:55b538e92bfabbeb",
      "name": "Chunk 399",
      "kind": "Chunk",
      "source": "Chunk 399"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 9,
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
      "numfreq",
      "irc"
    ],
    "matched": [
      "optts",
      "numfreq",
      "irc"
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
      "uid": "command:9ff7b1a7a67e18fb",
      "name": "! NumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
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
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/evidence/kg_queries/20260913_061851_1fcb9d60/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260913_134656_d10c7eed/artifacts/evidence/kg_queries/20260913_061851_1fcb9d60/answer.md
Question: Exact %irc block keyword names for ORCA IRC: how to specify direction (forward/backward/both), MaxIter, initial Hessian reading, and the stepsize/FollowMode? Give the full valid %irc sub-keyword list.
Answer excerpt:
# ORCA manual KG answer

## Question

Exact %irc block keyword names for ORCA IRC: how to specify direction (forward/backward/both), MaxIter, initial Hessian reading, and the stepsize/FollowMode? Give the full valid %irc sub-keyword list.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: followmode. This is identity coverage, not a completeness/correctness decision.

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
calc_numfreq - computes the numeric Hessian
- [SyntaxOption] SD_Corr_ParabolicFit: SD_Corr_ParabolicFit true # Do a parabolic fit
...CONTENT_TRUNCATED...
ier: Monitor_In

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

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
- option:4508a9419f4e73e8
- pattern:543247a706c548db
- command:eb15301d463a9ce2
- pattern:2013fe427bb3d0e8: ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC | SyntaxPattern | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- pattern:18078816b26eb499: MaxIter in the %mdci block | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, maxiter, followmode
- matched: maxiter, irc
- missing: followmode
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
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
      "uid": "option:4508a9419f4e73e8"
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
      "irc",
      "maxiter",
      "followmode"
    ],
    "matched": [
      "maxiter",
      "irc"
    ],
    "missing": [
      "followmode"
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
      "uid": "section:ee61942766982988",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}

