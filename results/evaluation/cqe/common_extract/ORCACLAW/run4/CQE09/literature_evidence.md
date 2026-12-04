## output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_172402_80a91b68/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_172402_80a91b68/answer.md
Question: How to run a transition state optimization with numerical frequencies and an IRC calculation at MP2 level in ORCA (OptTS, NumFreq, IRC keywords)?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a transition state optimization with numerical frequencies and an IRC calculation at MP2 level in ORCA (OptTS, NumFreq, IRC keywords)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NumFreq @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
you have to switch on NumFreq for the MP2-Hessian

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run IRC together with transition-state and frequency keywords when needed: "The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] IRC trajectory XYZ files: A final trajectory (_IRC_Full_trj.xyz) is generated ... Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:3bef005fc446492f
- section:63ebeb1aad73d7ba
- command:eb15301d463a9ce2
- option:cc8c9437ff7c790b
- command:697dfe5b77277310
- command:a2bff38389188b52
- command:2fa1bbc7a540665a: NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- option:2b1e231ce85a01b9: StoreDLPNOData | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: irc, mp2, optts, numfreq
- matched: optts, numfreq, irc, mp2
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- command:eb15301d463a9ce2: IRC
- concept:3bef005fc446492f: NumFreq
- command:2fa1bbc7a540665a: NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "concept:3bef005fc446492f"
    },
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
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
      "uid": "option:2b1e231ce85a01b9",
      "name": "StoreDLPNOData",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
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
      "mp2",
      "optts",
      "numfreq"
    ],
    "matched": [
      "optts",
      "numfreq",
      "irc",
      "mp2"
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
      "uid": "concept:3bef005fc446492f",
      "name": "NumFreq",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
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


## output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_184252_c0e393f9/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_184252_c0e393f9/answer.md
Question: How to specify the IRC calculation to reuse the transition state Hessian and initial imaginary mode direction, including the %irc block options (Restart, mode, maxiter, stepsize) in ORCA 6?
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify the IRC calculation to reuse the transition state Hessian and initial imaginary mode direction, including the %irc block options (Restart, mode, maxiter, stepsize) in ORCA 6?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use the same method and basis set for IRC as for optimization and frequency calculation: "The same method and basis set as used for optimization and frequency calculation should be used for the IRC run."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... ```
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [TemplateVariable] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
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

- section:63ebeb1aad73d7ba
- templatevar:e33421cceed2e757
- pattern:543247a706c548db
- option:e33421cceed2e757
- command:eb15301d463a9ce2
- block:50f81d37a217c423
- environmentvariable:eb15301d463a9ce2: IRC | EnvironmentVariable | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
- concept:6608978c61df0ded: IRC keyword | Concept | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: irc
- matched: irc
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- environmentvariable:eb15301d463a9ce2: IRC

### Related alternatives

- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- concept:6608978c61df0ded: IRC keyword
- usecase:40af3633650603cf: Configure an ORCA IRC run
- workflow:b44c6f094c39f642: Run IRC together with transition-state and frequency keywords when needed

Sources:
{
  "citations": [
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "templatevar:e33421cceed2e757"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "option:e33421cceed2e757"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "block:50f81d37a217c423"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:6608978c61df0ded",
      "name": "IRC keyword",
      "kind": "Concept",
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "irc"
    ],
    "matched": [
      "irc"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:6608978c61df0ded",
      "name": "IRC keyword",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:40af3633650603cf",
      "name": "Configure an ORCA IRC run",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:b44c6f094c39f642",
      "name": "Run IRC together with transition-state and frequency keywords when needed",
      "kind": "WorkflowStep",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_184323_2f904a71/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_20260911_012312_a4dcfe77/artifacts/evidence/kg_queries/20260910_184323_2f904a71/answer.md
Question: What are the exact %irc block options for controlling the initial Hessian (recompute vs reuse), the number of IRC steps, and the step size in ORCA 6? Specifically the correct spelling of InitHess, MaxIter, and stepsize options.
Answer excerpt:
# ORCA manual KG answer

## Question

What are the exact %irc block options for controlling the initial Hessian (recompute vs reuse), the number of IRC steps, and the step size in ORCA 6? Specifically the correct spelling of InitHess, MaxIter, and stepsize options.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## %irc: [WorkflowStep] - In its default settings the IRC code checks whether a Hessian was computed before the IRC run. @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- In its default settings the IRC code checks whether a Hessian was computed before the IRC run.

No direct graph match was found for: InitHess, MaxIter

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflowstep:c0c1e40fddc57eef
- option:4508a9419f4e73e8: MaxIter | SyntaxOption | 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
- environmentvariable:eb15301d463a9ce2: IRC | EnvironmentVariable | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
- environmentvariable:bcc7858ffd2a2bb3: STEPSIZE | EnvironmentVariable | 5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.2 Computing magnetic relaxation times using Orca__Magrelax. / ORCA_manual_6_1_0
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block | SyntaxPattern | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
- param:1d35ea0ec40ccd9e: 2.000000 150.000000 1.000000 | SyntaxParameter | 5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.2 Computing magnetic relaxation times using Orca__Magrelax. / ORCA_manual_6_1_0
- option:e33421cceed2e757: %irc | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- section:63ebeb1aad73d7ba: Same-section syntax evidence | Section | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, inithess, maxiter, stepsize
- matched: stepsize, maxiter, irc
- missing: inithess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
- environmentvariable:eb15301d463a9ce2: IRC
- environmentvariable:bcc7858ffd2a2bb3: STEPSIZE
- workflowstep:c0c1e40fddc57eef: - In its default settings the IRC code checks whether a Hessian was computed before the IRC run.

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:c0c1e40fddc57eef"
    },
    {
      "uid": "option:4508a9419f4e73e8",
      "name": "MaxIter",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:bcc7858ffd2a2bb3",
      "name": "STEPSIZE",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.2 Computing magnetic relaxation times using Orca__Magrelax. / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:1d35ea0ec40ccd9e",
      "name": "2.000000 150.000000 1.000000",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.2 Computing magnetic relaxation times using Orca__Magrelax. / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e33421cceed2e757",
      "name": "%irc",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivi
...CONTENT_TRUNCATED...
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
      "uid": "environmentvariable:bcc7858ffd2a2bb3",
      "name": "STEPSIZE",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.32 Magnetic Relaxation / 5.32.2 Computing magnetic relaxation times using Orca__Magrelax. / ORCA_manual_6_1_0",
      "matched_literals": [
        "stepsize"
      ]
    },
    {
      "uid": "workflowstep:c0c1e40fddc57eef",
      "name": "- In its default settings the IRC code checks whether a Hessian was computed before the IRC run.",
      "kind": "WorkflowStep",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}

