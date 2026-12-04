## output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193309_3a998c24/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193309_3a998c24/answer.md
Question: How to run a transition state optimization (OptTS) followed by IRC, and compute thermodynamic properties (ΔG, ΔH, ΔS) including frequencies at MP2 level in ORCA 6.0?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a transition state optimization (OptTS) followed by IRC, and compute thermodynamic properties (ΔG, ΔH, ΔS) including frequencies at MP2 level in ORCA 6.0?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] transition state (TS) @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
A method determining the IRC is thus useful to determine whether a transition state is directly connected to a given reactant and/or a product.

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:33f8957ab598c14e
- environmentvariable:eb15301d463a9ce2
- option:cc8c9437ff7c790b
- block:54614854aa1415c0
- command:697dfe5b77277310
- command:a2bff38389188b52
- pattern:2b5e677687c1790a: MP2 densities and natural orbitals block | SyntaxPattern | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
- pattern:4b4ae33d29bb735f: %mp2 MaxCore 100 / end | SyntaxPattern | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: optts, irc, mp2
- matched: optts, irc, mp2
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- block:54614854aa1415c0: %mp2
- environmentvariable:eb15301d463a9ce2: IRC
- command:697dfe5b77277310: ! OptTS

Sources:
{
  "citations": [
    {
      "uid": "concept:33f8957ab598c14e"
    },
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "command:a2bff38389188b52"
    },
    {
      "uid": "pattern:2b5e677687c1790a",
      "name": "MP2 densities and natural orbitals block",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:4b4ae33d29bb735f",
      "name": "%mp2 MaxCore 100 / end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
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
      "mp2"
    ],
    "matched": [
      "optts",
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
      "uid": "block:54614854aa1415c0",
      "name": "%mp2",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0",
      "matched_literals": [
        "mp2"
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
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193324_c454f9b2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193324_c454f9b2/answer.md
Question: IRC intrinsic reaction coordinate block syntax in ORCA 6.0: %irc input keywords like MaxIter, InitHess, and how to run IRC after a TS optimization
Answer excerpt:
# ORCA manual KG answer

## Question

IRC intrinsic reaction coordinate block syntax in ORCA 6.0: %irc input keywords like MaxIter, InitHess, and how to run IRC after a TS optimization

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: inithess, coordinate. This is identity coverage, not a completeness/correctness decision.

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
- [SyntaxOption] InitHess: InitHess read # by default ORCA uses the Hessian from AnFreq or NumFreq, or
computes a new one
read - reads the Hessian that is defined via Hess_Filename
calc_anfreq - computes the analytic Hessian
calc_numfreq - computes the numeric Hessian
- [SyntaxOption] Interpolate_only: Interpolate_only true # Only allow interpolation for parabolic fit, not
extrapolation
- [SyntaxOption] Follow_CoordType: Follow_CoordType cartesian # default and only option
- [SyntaxOption] Adapt_Scale_Displ: Adapt_Scale_Displ true # modify Scale_Displ_SD when th
...CONTENT_TRUNCATED...
axParameter] Hess_Filename: Hess

## [SyntaxOption] %irc @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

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
- command:eb15301d463a9ce2
- pattern:543247a706c548db
- command:8067af91a7135baf: ! NEB-TS | SyntaxCommand | 4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0
- pattern:18078816b26eb499: MaxIter in the %mdci block | SyntaxPattern | 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, maxiter, inithess, ts, coordinate
- matched: maxiter, irc, ts
- missing: inithess, coordinate
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
- environmentvariable:eb15301d463a9ce2: IRC
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block
- command:8067af91a7135baf: ! NEB-TS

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
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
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
      "maxiter",
      "inithess",
      "ts",
      "coordinate"
    ],
    "matched": [
      "maxiter",
      "irc",
      "ts"
    ],
    "missing": [
      "inithess",
      "coordinate"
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
      "uid": "command:8067af91a7135baf",
      "name": "! NEB-TS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.6 Nudged Elastic Band Method / 4.6.13 NEB _ NEB-TS and TD-DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193325_7c0d8ca6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193325_7c0d8ca6/answer.md
Question: Frequency calculation with thermodynamic output Gibbs free energy enthalpy entropy in ORCA: the NumFreq keyword and thermochemistry temperature pressure settings
Answer excerpt:
# ORCA manual KG answer

## Question

Frequency calculation with thermodynamic output Gibbs free energy enthalpy entropy in ORCA: the NumFreq keyword and thermochemistry temperature pressure settings

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxCommand] !NumFreq @ 6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0
when requesting !NumFreq

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization ... ! NumFreq ... %freq PARTIAL_Hess {0 1 2}
- [SyntaxOption] PARTIAL_Hess: PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make the boundary to the MM-system
- [SyntaxOption] %LJCoefficients: %LJCoefficients "temp.LJ" # file with the Lennard Jones coefficients for dispersion interaction obtained from last QM/MM run
- [SyntaxOption] %pointcharges: %pointcharges "temp.pc" # file with the point charges for electrostatic interaction obtained from last QM/MM run
- [SyntaxCommand] ! NumFreq: ! NumFreq
- [SyntaxPattern] PHVA input example: ! NumFreq
%LJCoefficients "temp.LJ" # file with the Lennard Jones
coefficients for dis
...CONTENT_TRUNCATED...
3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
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

## [TemplateVariable] Run type NumFreq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
! STO-3G NumFreq

## [SyntaxPattern] ! STO-3G NumFreq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
```\n! STO-3G NumFreq\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- command:9ff7b1a7a67e18fb
- command:3926b1d38797d20b
- section:77734d9396e8ae28
- pattern:b97d3c84a163fa70
- templatevar:e4e103cde3b327db
- pattern:df12672cf0eed57b
- option:e5c7a26aad23cd8d: %pointcharges | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- option:01b24f0786ddc119: %LJCoefficients | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: numfreq
- matched: numfreq
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- command:9ff7b1a7a67e18fb: ! NumFreq
- command:3926b1d38797d20b: !NumFreq

### Related alternatives

- section:77734d9396e8ae28: Same-section syntax evidence
- option:e5c7a26aad23cd8d: %pointcharges
- option:01b24f0786ddc119: %LJCoefficients
- pattern:b97d3c84a163fa70: PHVA input example

Sources:
{
  "citations": [
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "command:3926b1d38797d20b"
    },
    {
      "uid": "section:77734d9396e8ae28"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "templatevar:e4e103cde3b327db"
    },
    {
      "uid": "pattern:df12672cf0eed57b"
    },
    {
      "uid": "option:e5c7a26aad23cd8d",
      "name": "%pointcharges",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:01b24f0786ddc119",
      "name": "%LJCoefficients",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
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
      "numfreq"
    ],
    "matched": [
      "numfreq"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctnes
...CONTENT_TRUNCATED...
rals": [
        "numfreq"
      ]
    },
    {
      "uid": "command:3926b1d38797d20b",
      "name": "!NumFreq",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.4 Active Atoms in Combination with Optimization, Frequency Calculation, MD / ORCA_manual_6_1_0",
      "matched_literals": [
        "numfreq"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "section:77734d9396e8ae28",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:e5c7a26aad23cd8d",
      "name": "%pointcharges",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:01b24f0786ddc119",
      "name": "%LJCoefficients",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b97d3c84a163fa70",
      "name": "PHVA input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193442_b6115716/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193442_b6115716/answer.md
Question: MP2 with cc-pVTZ basis set and RI approximation: how to specify RI-MP2 auxiliary basis set, and DLPNO-MP2 vs canonical MP2 in ORCA 6
Answer excerpt:
# ORCA manual KG answer

## Question

MP2 with cc-pVTZ basis set and RI approximation: how to specify RI-MP2 auxiliary basis set, and DLPNO-MP2 vs canonical MP2 in ORCA 6

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Knowledge-graph evidence retrieved separately for each compared concept:

## MP2: [Module] RI-MP2 module @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.2 RI-MP2 / ORCA_manual_6_1_0
The RI-MP2 module is of a straightforward nature... From the exchange operators, the MP2 amplitudes and the MP2 energy is formed. The RI-MP2 gradient is also available.

## cc-pVTZ: [Concept] cc-pVTZ @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
cc-pVTZ

No direct graph match was found for: RI

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:ac2f980f6a6ddf84
- concept:9fd379179500eed1
- concept:64f0ffba3891b5be: RI-MP2 | Concept | 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
- command:ab1ff863e59ac608: ! DLPNO-MP2 | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
- command:9e7eeaf42d4b4239: ! RHF MP2 cc-pVTZ VeryTightSCF PModel | SyntaxCommand | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- command:4d4de2bf1df863a2: ! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ-F12-MP2Fit | SyntaxCommand | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0
- pattern:b8e7059eb89158a3: Boys-Bernardi counterpoise correction workflow | SyntaxPattern | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- command:1b69b1f37cdb0e7e: ! F12-RI-MP2 | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.7 Explicitly Correlated Methods_ F12-MP2 and F12-CCSD(T) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, ccpvtz, ri, rimp2, dlpnomp2
- matched: ri, rimp2, dlpnomp2
- missing: mp2, ccpvtz
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- module:ac2f980f6a6ddf84: RI-MP2 module
- concept:64f0ffba3891b5be: RI-MP2
- command:ab1ff863e59ac608: ! DLPNO-MP2
- concept:9fd379179500eed1: cc-pVTZ

Sources:
{
  "citations": [
    {
      "uid": "module:ac2f980f6a6ddf84"
    },
    {
      "uid": "concept:9fd379179500eed1"
    },
    {
      "uid": "concept:64f0ffba3891b5be",
      "name": "RI-MP2",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9e7eeaf42d4b4239",
      "name": "! RHF MP2 cc-pVTZ VeryTightSCF PModel",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:4d4de2bf1df863a2",
      "name": "! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ-F12-MP2Fit",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.1 Basic Usage / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b8e7059eb89158a3",
      "name": "Boys-Bernardi counterpoise correction workflow",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
...CONTENT_TRUNCATED...
],
    "matched": [
      "ri",
      "rimp2",
      "dlpnomp2"
    ],
    "missing": [
      "mp2",
      "ccpvtz"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "module:ac2f980f6a6ddf84",
      "name": "RI-MP2 module",
      "kind": "Module",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.2 RI-MP2 / ORCA_manual_6_1_0",
      "matched_literals": [
        "rimp2"
      ]
    },
    {
      "uid": "concept:64f0ffba3891b5be",
      "name": "RI-MP2",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "ri",
        "rimp2"
      ]
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0",
      "matched_literals": [
        "dlpnomp2"
      ]
    },
    {
      "uid": "concept:9fd379179500eed1",
      "name": "cc-pVTZ",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193443_6484b439/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_chloride_attack_on_methyl_chloride_sn2_20260911_033211_b973f05a/artifacts/evidence/kg_queries/20260910_193443_6484b439/answer.md
Question: Transition state optimization with approximate Hessian and InHess keyword, and OptTS with a guess Hessian in ORCA
Answer excerpt:
# ORCA manual KG answer

## Question

Transition state optimization with approximate Hessian and InHess keyword, and OptTS with a guess Hessian in ORCA

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] 4.1.2 Initial Hessian for Minimization @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0
4.1.2 Initial Hessian for Minimization

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] The different guess Hessians can be set via the InHess option which can be either unit, Almlo...: The different guess Hessians can be set via the InHess option which can be either unit, Almlo...
- [SyntaxOption] InHess: The different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel in redundant internal coordinates... For minimizations we recommend the Almloef Hessian, which is the default for minimizations. ... Read may be used to input an exact Hessian or one that has been calculated at a lower level of theory... From version 2.5.30 on this option is also available in redundant internal coordinates.
- [TemplateVariable] Lindh: the different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel
- [Temp
...CONTENT_TRUNCATED...
!OptTS

## [SyntaxPattern] InHess value set @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0
The different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel... Read may be used to input an exact Hessian...

## [SyntaxPattern] ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 0.000000 * @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0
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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:d854192e46eef920
- section:805df28b802f9dc3
- option:c097b698dda06ba0
- option:cc8c9437ff7c790b
- pattern:803dd6c42ac72b28
- pattern:47456cce42a26868
- pattern:0efe94f28cd77dec: %GEOM / InHess READ / InHessName "basename.carthess" / END | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0
- templatevar:1aea406c9c0bc1e8: Almloef | TemplateVariable | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: inhess, optts
- matched: optts, inhess
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:c097b698dda06ba0: InHess
- option:cc8c9437ff7c790b: OptTS
- section:805df28b802f9dc3: Same-section syntax evidence
- pattern:803dd6c42ac72b28: InHess value set

Sources:
{
  "citations": [
    {
      "uid": "concept:d854192e46eef920"
    },
    {
      "uid": "section:805df28b802f9dc3"
    },
    {
      "uid": "option:c097b698dda06ba0"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "pattern:803dd6c42ac72b28"
    },
    {
      "uid": "pattern:47456cce42a26868"
    },
    {
      "uid": "pattern:0efe94f28cd77dec",
      "name": "%GEOM / InHess READ / InHessName \"basename.carthess\" / END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:1aea406c9c0bc1e8",
      "name": "Almloef",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0"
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
      "inhess",
      "optts"
    ],
    "matched": [
      "optts",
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
      "uid": "option:cc8c9437ff7c790b",
      "name": "OptTS",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "optts"
      ]
    },
    {
      "uid": "section:805df28b802f9dc3",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:803dd6c42ac72b28",
      "name": "InHess value set",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0"
    }
  ]
}

