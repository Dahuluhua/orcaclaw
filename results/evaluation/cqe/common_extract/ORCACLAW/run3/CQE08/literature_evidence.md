## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_150800_eeb8840e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_150800_eeb8840e/answer.md
Question: ORCA nudged elastic band NEB calculation syntax, NEB-CI climbing image, Zoom-NEB, and OPTTS transition state optimization keyword syntax
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA nudged elastic band NEB calculation syntax, NEB-CI climbing image, Zoom-NEB, and OPTTS transition state optimization keyword syntax

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optts, optimization. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Configure an ORCA NEB calculation: The following keywords are available: ! NEB ... ! NEB-CI ... ! NEB-TS ... ! FAST-NEB-TS ... ! LOOSE-NEB-TS ... ! NEB-IDPP ... %neb ... Options for Free-End NEB ... Opt_Method ... Zoom ... IDPP ... SIDPP_HyperSearch ... Monitor_Internals
- [SyntaxCommand] ! ZOOM-NEB-TS: ! ZOOM-NEB-TS # NEB calculation plus zoomed NEB calculation plus subsequent TS optimization
- [SyntaxCommand] ! ZOOM-NEB-CI: ! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculation
- [SyntaxBlock] Zoom: Options Zoom Tol_Turn_On_Zoom 0.1 # use ZOOM-NEB(-CI/TS)
- [SyntaxCommand] ! TIGHT-NEB-TS: ! TIGHT-NEB-TS # NEB calculation with tighter convergence criteria plus subsequent TS optimization
- [SyntaxCommand] ! FAST-NEB-TS: ! FAST-NEB-TS # NEB calculation with one iteration only plus subsequent TS opt.
- [SyntaxCommand] ! ZOOM-NEB: ! ZOOM-NEB # NEB calculation plus zoomed NEB calculation
- [SyntaxCommand] ! NEB-CI: ! NEB-CI # Climbing Image NEB calculation

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (co
...CONTENT_TRUNCATED...
y / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! NEB-CI # Climbing Image NEB calculation

## [SyntaxCommand] ! ZOOM-NEB @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! ZOOM-NEB # NEB calculation plus zoomed NEB calculation

## [SyntaxCommand] ! ZOOM-NEB-CI @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
! ZOOM-NEB-CI # Climbing Image NEB plus zoomed climbing image NEB calculation

## [SyntaxOption] opt_method @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.2 Optimization and convergence of the NEB method / ORCA_manual_6_1_0
This can be achieved by using any of the three optimization methods implemented (keyword:*opt_method*): velocity projection optimization (VPO), fast inertial relxation engine (FIRE) and L-BFGS.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:a45bb3f7c1bdf7c6
- command:1ae2919ce3f92f91
- command:8e377e5c7a7819aa
- command:162e2101c74626e6
- command:f4b43616db318e79
- option:322e38129ce62c52
- command:a14624b12c186110: ! NEB | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- command:8067af91a7135baf: ! NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nebci, zoomneb, optts, optimization
- matched: nebci, neb, zoomneb
- missing: optts, optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:8e377e5c7a7819aa: ! NEB-CI
- command:a14624b12c186110: ! NEB
- command:162e2101c74626e6: ! ZOOM-NEB
- command:1ae2919ce3f92f91: !NEB-TS

Sources:
{
  "citations": [
    {
      "uid": "section:a45bb3f7c1bdf7c6"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "command:8e377e5c7a7819aa"
    },
    {
      "uid": "command:162e2101c74626e6"
    },
    {
      "uid": "command:f4b43616db318e79"
    },
    {
      "uid": "option:322e38129ce62c52"
    },
    {
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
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
      "nebci",
      "zoomneb",
      "optts",
      "optimization"
    ],
    "matched": [
      "nebci",
      "neb",
      "zoomneb"
    ],
    "missing": [
      "optts",
      "optimization"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "command:a14624b12c186110",
      "name": "! NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "neb"
      ]
    },
    {
      "uid": "command:162e2101c74626e6",
      "name": "! ZOOM-NEB",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "zoomneb"
      ]
    },
    {
      "uid": "command:1ae2919ce3f92f91",
      "name": "!NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_150810_eed19af4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_150810_eed19af4/answer.md
Question: ORCA OPTTS transition state optimization keyword: how to run transition state optimization and frequency calculation, and IRC intrinsic reaction coordinate calculation
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA OPTTS transition state optimization keyword: how to run transition state optimization and frequency calculation, and IRC intrinsic reaction coordinate calculation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: optimization. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
...and then switches over to the OptTS method to converge on the saddle point.

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:cc8c9437ff7c790b
- environmentvariable:eb15301d463a9ce2
- option:cc8c9437ff7c790b
- command:697dfe5b77277310
- command:a2bff38389188b52
- pattern:543247a706c548db
- option:f224497cdbac2de2: TS_Mode | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
- templatevar:cc8c9437ff7c790b: OptTS | TemplateVariable | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optts, irc, optimization
- matched: optts, irc
- missing: optimization
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- environmentvariable:eb15301d463a9ce2: IRC
- command:697dfe5b77277310: ! OptTS
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block

Sources:
{
  "citations": [
    {
      "uid": "concept:cc8c9437ff7c790b"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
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
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "option:f224497cdbac2de2",
      "name": "TS_Mode",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:cc8c9437ff7c790b",
      "name": "OptTS",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0"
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
      "irc",
      "optimization"
    ],
    "matched": [
      "optts",
      "irc"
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
      "uid": "environmentvariable:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "EnvironmentVariable",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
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
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_163419_794c67fa/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_163419_794c67fa/answer.md
Question: ORCA NEB-CI input: how to set number of images (N_Images), specify reactant as xyzfile and product via neb_end_xyzfile, and converge NEB tolerance
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NEB-CI input: how to set number of images (N_Images), specify reactant as xyzfile and product via neb_end_xyzfile, and converge NEB tolerance

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nimages, nebendxyzfile. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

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
- command:1ae2919ce3f92f91
- block:fc702cc468cfe658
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
- requested: nebci, nimages, nebendxyzfile, neb
- matched: nebci, neb
- missing: nimages, nebendxyzfile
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
      "uid": "command:1ae2919ce3f92f91"
    },
    {
      "uid": "block:fc702cc468cfe658"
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
      "nebci",
      "nimages",
      "nebendxyzfile",
      "neb"
    ],
    "matched": [
      "nebci",
      "neb"
    ],
    "missing": [
      "nimages",
      "nebendxyzfile"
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


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_163519_a1f87772/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_163519_a1f87772/answer.md
Question: ORCA %neb block full options: N_Images number of images, neb_end_xyzfile, tol for NEB convergence, image interpolation method
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %neb block full options: N_Images number of images, neb_end_xyzfile, tol for NEB convergence, image interpolation method

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: nimages. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] full @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.4 Accuracy / ORCA_manual_6_1_0
full

## [Conceptual context] .xyz file @ 4 Structure and Reactivity / 4.13 DOCKER_ Automated Docking Algorithm / 4.13.11 Keywords / ORCA_manual_6_1_0
GUEST | "filename.xyz" | An .xyz file (can be multistructure), from where the guest(s) will be read.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxOption] Charge_Total @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0
Charge_Total 0 # charge of the full system. Default 0.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:e9dc924f238fa6cc
- filetype:9254de0dd5f9b329
- pattern:2d4c4a5baf3f25ab
- block:fc702cc468cfe658
- option:30c7e5d9e80eef4e
- option:abe8bbc7dd909027
- option:2aee53defae5fdb7: Bond_Cutoff | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- option:736d430127c62038: AbortIf_FoundIntermediate | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, nimages, nebendxyzfile, full
- matched: nebendxyzfile, full, neb
- missing: nimages
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:fc702cc468cfe658: %neb
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- concept:e9dc924f238fa6cc: full
- option:abe8bbc7dd909027: Charge_Total

Sources:
{
  "citations": [
    {
      "uid": "concept:e9dc924f238fa6cc"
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
      "uid": "option:abe8bbc7dd909027"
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
      "neb",
      "nimages",
      "nebendxyzfile",
      "full"
    ],
    "matched": [
      "nebendxyzfile",
      "full",
      "neb"
    ],
    "missing": [
      "nimages"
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
      "uid": "concept:e9dc924f238fa6cc",
      "name": "full",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.4 Accuracy / ORCA_manual_6_1_0",
      "matched_literals": [
        "full"
      ]
    },
    {
      "uid": "option:abe8bbc7dd909027",
      "name": "Charge_Total",
      "kind": "SyntaxOption",
      "source": "6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_164510_1ee02b83/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_164510_1ee02b83/answer.md
Question: ORCA 6 %neb block keyword for number of images in nudged elastic band: Nimages, images, number of images
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 %neb block keyword for number of images in nudged elastic band: Nimages, images, number of images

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

- block:fc702cc468cfe658
- command:a14624b12c186110
- command:1ae2919ce3f92f91
- pattern:2d4c4a5baf3f25ab
- command:8067af91a7135baf
- pattern:b5299a4c2bdb9412
- usecase:69d11cb4c6bc6852: Run a free-end NEB calculation | UseCase | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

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

- command:a14624b12c186110: ! NEB
- block:fc702cc468cfe658: %neb
- command:1ae2919ce3f92f91: !NEB-TS

### Related alternatives

- pattern:2d4c4a5baf3f25ab: ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end
- command:8067af91a7135baf: ! NEB-TS
- pattern:b5299a4c2bdb9412: NEB reactant/product setup
- usecase:69d11cb4c6bc6852: Run a free-end NEB calculation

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
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_eviden
...CONTENT_TRUNCATED...
,
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0",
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
      "uid": "pattern:b5299a4c2bdb9412",
      "name": "NEB reactant/product setup",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:69d11cb4c6bc6852",
      "name": "Run a free-end NEB calculation",
      "kind": "UseCase",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_164521_90044a46/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_164521_90044a46/answer.md
Question: ORCA %neb Summary of Keywords 4.6.14 full list: Nimages, preopt_ends, neb_end_xyzfile, product, tol, climbing image options
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %neb Summary of Keywords 4.6.14 full list: Nimages, preopt_ends, neb_end_xyzfile, product, tol, climbing image options

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: preoptends, image. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] ! NEB-TS %neb product "product.xyz" end %tddft NRoots 1 IRoot 0 end @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
```\n! NEB-TS\n%neb\nproduct "product.xyz"\nend\n%tddft\nNRoots 1\nIRoot 0\nend\n```

## [SyntaxBlock] %neb @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
%neb

## [SyntaxOption] preopt_ends @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
This can also be achieved via the 'preopt_ends' keyword.

## [SyntaxOption] neb_end_xyzfile @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*).

## [SyntaxPattern] NEB reactant/product setup @ 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / ORCA_manual_6_1_0
The reactant energy minimum is inserted into the regular ORCA input file while the product should be in a separate .xyz file (keyword: *neb_end_xyzfile*). ... This can also be achieved via the 'preopt_ends' keyword.

## [SyntaxCommand] !NEB-TS @ 4 Structure and Reactivity / 4.5 Nudged Elastic Band Method / ORCA_manual_6_1_0
```\n!NEB-TS # or !NEB or !NEB-CI or !ZOOM-NEB-TS or !ZOOM-NEB-CI\nor !Fast-NEB-TS (corresponds to IDPP-TS defined in the NEB-TS␣\n,→manuscript)\nor !Loose-NEB-TS (corresponds to default NEB-TS in the NEB-TS manuscript)\n%neb\nneb_end_xyzfile "final.xyz"\nend\n```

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
- option:4c3b9847d4aa260b
- option:30c7e5d9e80eef4e
- pattern:b5299a4c2bdb9412
- command:1ae2919ce3f92f91
- option:2aee53defae5fdb7: Bond_Cutoff | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0
- option:736d430127c62038: AbortIf_FoundIntermediate | SyntaxOption | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.14 Summary of Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: neb, preoptends, nebendxyzfile, image
- matched: nebendxyzfile, neb
- missing: preoptends, image
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:fc702cc468cfe658: %neb
- option:30c7e5d9e80eef4e: neb_end_xyzfile
- option:4c3b9847d4aa260b: preopt_ends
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
      "uid": "option:4c3b9847d4aa260b"
    },
    {
      "uid": "option:30c7e5d9e80eef4e"
    },
    {
      "uid": "pattern:b5299a4c2bdb9412"
    },
    {
      "uid": "command:1ae2919ce3f92f91"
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
      "preoptends",
      "nebendxyzfile",
      "image"
    ],
    "matched": [
      "nebendxyzfile",
      "neb"
    ],
    "missing": [
      "preoptends",
      "image"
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
      "uid": "option:4c3b9847d4aa260b",
      "name": "preopt_ends",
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


## output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_180148_305fe867/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/evidence/kg_queries/20260910_180148_305fe867/answer.md
Question: ORCA IRC intrinsic reaction coordinate calculation syntax: IRC keyword, %irc block options, forward and reverse direction
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA IRC intrinsic reaction coordinate calculation syntax: IRC keyword, %irc block options, forward and reverse direction

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run an IRC calculation from a prepared geometry: The following keywords are available: ... The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```
- [SyntaxPattern] IRC trajectory XYZ files: A final trajectory (_IRC_Full_trj.xyz) is generated ... Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxPattern] ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... ```

## [SyntaxBlock] * xyz 0 2 @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 4
- item_count: 8
- evidence_path_count: 4
- section_group_count: 2

## Citations

- option:e33421cceed2e757
- section:63ebeb1aad73d7ba
- pattern:543247a706c548db
- command:eb15301d463a9ce2
- pattern:2013fe427bb3d0e8
- block:50f81d37a217c423
- command:2fa1bbc7a540665a: NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
- option:061c2a857804710b: Follow_CoordType | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0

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

- option:e33421cceed2e757: %irc

### Related alternatives

- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- command:eb15301d463a9ce2: IRC
- section:63ebeb1aad73d7ba: Same-section syntax evidence
- pattern:2013fe427bb3d0e8: ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC

Sources:
{
  "citations": [
    {
      "uid": "option:e33421cceed2e757"
    },
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "pattern:2013fe427bb3d0e8"
    },
    {
      "uid": "block:50f81d37a217c423"
    },
    {
      "uid": "command:2fa1bbc7a540665a",
      "name": "NEB-TS",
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
    "source_count": 4,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 2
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
      "uid": "option:e33421cceed2e757",
      "name": "%irc",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0",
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
      "uid": "command:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:63ebeb1aad73d7ba",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:2013fe427bb3d0e8",
      "name": "! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0"
    }
  ]
}

