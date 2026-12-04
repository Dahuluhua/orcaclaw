## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_130516_4cd5d7dc/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_130516_4cd5d7dc/answer.md
Question: How to set up a transition state optimization and IRC calculation in ORCA using MP2 with cc-pVTZ basis, including the correct input keywords (OptTS, IRC, %pal) and how thermochemistry (enthalpy, entropy, Gibbs free energy) is printed in output.
Answer excerpt:
# ORCA manual KG answer

## Question

How to set up a transition state optimization and IRC calculation in ORCA using MP2 with cc-pVTZ basis, including the correct input keywords (OptTS, IRC, %pal) and how thermochemistry (enthalpy, entropy, Gibbs free energy) is printed in output.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: mp2, pal. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC keyword @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
"The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords."

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.10 Some general observations / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For a detailed explanation of fragment selection, see the *Fragment Specification* section.: For a detailed explanation of fragment selection, see the *Fragment Specification* section.
- [SyntaxOption] FREEZECISTRANS: Similarly double bonds outside rings can also change their topology. Choose FREEZECISTRANS TRUE in order to freeze those dihedrals.
- [SyntaxOption] MAXCOORDNUMBER: For certain molecules, it might be interesting to limit the coordination number of certain atoms, in that case use MAXCOORDNUMBER.
- [SyntaxOption] MAXEN: By default conformers up to 12.0 kcal/mol from the global minimum are included, this can be changed by setting MAXEN.
- [SyntaxOption] ONIOM: Th
...CONTENT_TRUNCATED...
2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0
```\ncc-pVTZ:\nE(SCF) = -113.911870901\nE(corr) = -0.421354947\n```

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxPattern] %PAL NPROCS 32 END @ 4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.10 Some general observations / ORCA_manual_6_1_0
We recommend at least %PAL NPROCS 32 END, to have 8 workers with 4 cores each.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:6608978c61df0ded
- section:68fe7118f0ed493c
- pattern:a6d95435f67b292b
- option:cc8c9437ff7c790b
- command:eb15301d463a9ce2
- pattern:93a5af74209617fd
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, mp2, ccpvtz, optts, pal
- matched: ccpvtz, optts, irc
- missing: mp2, pal
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- pattern:a6d95435f67b292b: cc-pVTZ:
- concept:6608978c61df0ded: IRC keyword
- pattern:93a5af74209617fd: %PAL NPROCS 32 END

Sources:
{
  "citations": [
    {
      "uid": "concept:6608978c61df0ded"
    },
    {
      "uid": "section:68fe7118f0ed493c"
    },
    {
      "uid": "pattern:a6d95435f67b292b"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "pattern:93a5af74209617fd"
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
      "mp2",
      "ccpvtz",
      "optts",
      "pal"
    ],
    "matched": [
      "ccpvtz",
      "optts",
      "irc"
    ],
    "missing": [
      "mp2",
      "pal"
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
      "uid": "pattern:a6d95435f67b292b",
      "name": "cc-pVTZ:",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.2 Orbital Basis Sets / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccpvtz"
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
      "uid": "pattern:93a5af74209617fd",
      "name": "%PAL NPROCS 32 END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.11 GOAT_ global geometry optimization and ensemble generator / 4.11.10 Some general observations / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_132647_bc232968/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_132647_bc232968/answer.md
Question: What is the correct ORCA %geom input syntax to compute the initial Hessian numerically before a transition state optimization, specifically the InHess keyword values (Almloef, Calc, Read, etc.)?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the correct ORCA %geom input syntax to compute the initial Hessian numerically before a transition state optimization, specifically the InHess keyword values (Almloef, Calc, Read, etc.)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] InHess @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0
InHess READ

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 0.000000 * @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0
```
! opt
%geom inhess read
inhessname "h2o.hess"
PrintInternalHess true
end
*xyz 0 1
O 0.000000 0.000000 0.000000
H 0.968700 0.000000 0.000000
H -0.233013 0.940258 0.000000
*
```

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] InHess @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0
The different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel in redundant internal coordinates... For minimizations we recommend the Almloef Hessian, which is the default for minimizations. ... Read may be used to input an exact Hessian or one that has been calculated at a lower level of theory... From version 2.5.30 on this option is also available in redundant internal coordinates.

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] InHessName @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0
InHessName "basename.carthess"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:c097b698dda06ba0
- pattern:47456cce42a26868
- block:7423ba74f93a4aac
- option:c097b698dda06ba0
- pattern:e8805ea217b62936
- option:887067b0471df025
- option:d178923285d63e99: constraints | SyntaxOption | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, inhess
- matched: geom, inhess
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7423ba74f93a4aac: % geom
- concept:c097b698dda06ba0: InHess
- pattern:47456cce42a26868: ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern

Sources:
{
  "citations": [
    {
      "uid": "concept:c097b698dda06ba0"
    },
    {
      "uid": "pattern:47456cce42a26868"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:c097b698dda06ba0"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:887067b0471df025"
    },
    {
      "uid": "option:d178923285d63e99",
      "name": "constraints",
      "kind": "SyntaxOption",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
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
      "geom",
      "inhess"
    ],
    "matched": [
      "geom",
      "inhess"
    ],
    "missing": [],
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
      "uid": "concept:c097b698dda06ba0",
      "name": "InHess",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0",
      "matched_literals": [
        "inhess"
      ]
    },
    {
      "uid": "pattern:47456cce42a26868",
      "name": "! opt %geom inhess read inhessname \"h2o.hess\" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_132728_3974b335/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_132728_3974b335/answer.md
Question: How to compute the initial Hessian numerically for a transition state optimization in ORCA without using analytic Hessians? What is the correct keyword to make OptTS use a numerically computed Hessian at the start, and is Calc_Hess only for analytic Hessians?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute the initial Hessian numerically for a transition state optimization in ORCA without using analytic Hessians? What is the correct keyword to make OptTS use a numerically computed Hessian at the start, and is Calc_Hess only for analytic Hessians?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: correct. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Transition-state search setup: If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS ... You need a good guess of the TS structure. Relaxed surface scans can help in almost all cases ... For TS optimization ... an exact Hessian, a Hybrid Hessian or a modification of selected second derivatives is necessary ...
- [SyntaxOption] Calc_Hess: Calc_Hess true # calculation of the exact Hessian before the first optimization step
- [SyntaxOption] Recalc_Hess: Recalc_Hess 5 # calculate the Hessian at the beginning
and recalculate it after 5,10,15,... steps
- [SyntaxOption] Hybrid_Hess: Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian with
exact calculation for atoms 0, 1, 5 and 6
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trust radius update
- [SyntaxOption] TS_Mod

## [SyntaxCommand
...CONTENT_TRUNCATED...
Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
Calc_Hess true # calculation of the exact Hessian before the first optimization step

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxPattern] %geom / Calc_Hess true / end @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` %geom Calc_Hess true # calculation of the exact Hessian before the first optimization step
```

## [SyntaxParameter] NewECP @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0
you must use NewECP or DelECP

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:1dad1ec6e0b15ccb
- command:697dfe5b77277310
- option:25cb21a483cece3e
- option:cc8c9437ff7c790b
- pattern:364d82d47c9aa9af
- param:4d8438369e61874c
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optts, calchess, correct
- matched: optts, calchess
- missing: correct
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- option:25cb21a483cece3e: Calc_Hess
- pattern:364d82d47c9aa9af: %geom / Calc_Hess true / end
- param:4d8438369e61874c: NewECP

Sources:
{
  "citations": [
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "option:25cb21a483cece3e"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "pattern:364d82d47c9aa9af"
    },
    {
      "uid": "param:4d8438369e61874c"
    },
    {
      "uid": "command:a2bff38389188b52",
      "name": "! B3LYP SV(P) TightSCF SlowConv OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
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
      "optts",
      "calchess",
      "correct"
    ],
    "matched": [
      "optts",
      "calchess"
    ],
    "missing": [
      "correct"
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
      "uid": "option:25cb21a483cece3e",
      "name": "Calc_Hess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "calchess"
      ]
    },
    {
      "uid": "pattern:364d82d47c9aa9af",
      "name": "%geom / Calc_Hess true / end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:4d8438369e61874c",
      "name": "NewECP",
      "kind": "SyntaxParameter",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.6 Assigning or Adding Basis Functions to an Element / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_140517_5e2487e3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_140517_5e2487e3/answer.md
Question: How to constrain two bond lengths to be equal to each other in an ORCA geometry optimization, using the %geom Constraints block? What is the syntax for a constraint that enforces two distances to be equal, and how to combine with OptTS?
Answer excerpt:
# ORCA manual KG answer

## Question

How to constrain two bond lengths to be equal to each other in an ORCA geometry optimization, using the %geom Constraints block? What is the syntax for a constraint that enforces two distances to be equal, and how to combine with OptTS?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] constraints @ 3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0
Use all kinds of geometry optimizations with all kinds of constraints, TS optimization, relaxed surface scans, and the ScanTS feature.

## [Conceptual context] holonomic constraints @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.7 Scientific Background / ORCA_manual_6_1_0
a well established sub-formalism for holonomic constraints, namely the method of Lagrange multipliers

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] QM/MM optimization through the pDynamo interface: After successful completion of the ORCA optimization run, the information will be relayed back the pDynamo library, which will report the total QM/MM energy of the system.
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] "1UAO.pdb": system = pMoleculeScripts.PDBFile_ToSystem("1UAO.pdb", modelNumber=1, useComponentLibrary=True)
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:d178923285d63e99
- concept:2aa17acfd6643f41
- section:fa28e27a49676496
- block:7423ba74f93a4aac
- option:cc8c9437ff7c790b
- block:8b756fe2db814cfd
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geom, optts, constraints
- matched: optts, constraints, geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- block:8b756fe2db814cfd: %geom
- concept:d178923285d63e99: constraints
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "concept:d178923285d63e99"
    },
    {
      "uid": "concept:2aa17acfd6643f41"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "block:8b756fe2db814cfd"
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
      "geom",
      "optts",
      "constraints"
    ],
    "matched": [
      "optts",
      "constraints",
      "geom"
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
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
      ]
    },
    {
      "uid": "concept:d178923285d63e99",
      "name": "constraints",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0",
      "matched_literals": [
        "constraints"
      ]
    },
    {
      "uid": "block:7423ba74f93a4aac",
      "name": "% geom",
      "kind": "SyntaxBlock",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_140600_de687294/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_140600_de687294/answer.md
Question: What is the exact ORCA input syntax for a relaxed surface scan along a bond distance, including the Scan block with multiple coordinated distances, and the ScanTS keyword for transition state scanning?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact ORCA input syntax for a relaxed surface scan along a bond distance, including the Scan block with multiple coordinated distances, and the ScanTS keyword for transition state scanning?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Find a transition state from a good TS guess: “If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS …”
- [SyntaxOption] fullScan: fullScan true # do not abort the scan with !ScanTS
- [SyntaxOption] Trust: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius 0.3 and use trust radius update
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxOption] Hybrid_Hess: Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian with
exact calculation for atoms 0, 1, 5 and 6
- [SyntaxOption] TS_Active_Atoms: "See keywords TS_Active_Atoms and TS_Active_Atoms_Factor in the keywords list below."
- [SyntaxCommand] ! ScanTS: ! ScanTS

## [SyntaxCommand] ! ScanTS @ 4 Structure and Reactivity / 4.3 Transit
...CONTENT_TRUNCATED...
ion in one calculation. After the relaxed surface scan the algorithm chooses the optimized structure of the scan with highest energy as initial guess structure and the two neighbouring structures for the calculation of the second derivative ... Before the first step of the subsequent TS optimization the energies and gradients for all three structures are calculated.

## [SyntaxCommand] ScanTS @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxPattern] %geom / fullScan true pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom fullScan true # do not abort the scan with !ScanTS end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:1dad1ec6e0b15ccb
- command:8e79bed4cd426b55
- templatevar:53aefec08170b2eb
- pattern:0cda14db83a56e72
- command:e5263b7c3a09eddd
- pattern:5e18260bb3ca631e
- command:697dfe5b77277310: ! OptTS | SyntaxCommand | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- pattern:10e7915995543b0d: %geom / fullScan true / end | SyntaxPattern | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: scants, scan
- matched: scants, scan
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:8e79bed4cd426b55: ! ScanTS
- templatevar:53aefec08170b2eb: Scan
- section:1dad1ec6e0b15ccb: Same-section syntax evidence
- command:697dfe5b77277310: ! OptTS

Sources:
{
  "citations": [
    {
      "uid": "section:1dad1ec6e0b15ccb"
    },
    {
      "uid": "command:8e79bed4cd426b55"
    },
    {
      "uid": "templatevar:53aefec08170b2eb"
    },
    {
      "uid": "pattern:0cda14db83a56e72"
    },
    {
      "uid": "command:e5263b7c3a09eddd"
    },
    {
      "uid": "pattern:5e18260bb3ca631e"
    },
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:10e7915995543b0d",
      "name": "%geom / fullScan true / end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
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
      "scants",
      "scan"
    ],
    "matched": [
      "scants",
      "scan"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:8e79bed4cd426b55",
      "name": "! ScanTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0",
      "matched_literals": [
        "scants"
      ]
    },
    {
      "uid": "templatevar:53aefec08170b2eb",
      "name": "Scan",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
      ]
    },
    {
      "uid": "section:1dad1ec6e0b15ccb",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:697dfe5b77277310",
      "name": "! OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_143053_9e07295a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_methyl_chloride_sn2_20260910_210508_25586cb4/artifacts/evidence/kg_queries/20260910_143053_9e07295a/answer.md
Question: What is the correct ORCA input for an IRC calculation starting from a transition state, including the %irc block options (MaxIter, InitHess, direction forward and reverse) and whether it needs a precomputed Hessian file?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the correct ORCA input for an IRC calculation starting from a transition state, including the %irc block options (MaxIter, InitHess, direction forward and reverse) and whether it needs a precomputed Hessian file?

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
- [SyntaxOption] SD_Corr_ParabolicFit: SD_Corr_ParabolicFit true #
...CONTENT_TRUNCATED...
ngth
- [SyntaxParameter] Hess_Filename: Hess_Filename "h2o.hess" # input Hes

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxParameter] Hess_Filename @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
Hess_Filename "h2o.hess" # input Hessian for initial displacement, must be used
together with InitHess = read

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
- param:9519aac67a36a2dc
- command:eb15301d463a9ce2: IRC | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- pattern:18078816b26eb499: MaxIter in the %mdci block | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, maxiter, inithess
- matched: maxiter, irc
- missing: inithess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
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
      "uid": "option:4508a9419f4e73e8"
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
      "inithess"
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
      "uid": "param:9519aac67a36a2dc",
      "name": "Hess_Filename",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}

