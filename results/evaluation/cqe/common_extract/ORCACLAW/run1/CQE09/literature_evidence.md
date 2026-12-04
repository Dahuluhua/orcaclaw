## output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105645_4f4771af/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105645_4f4771af/answer.md
Question: ORCA 6.0 transition state optimization syntax: OptTS, and numerical frequency job for TS with MP2. Also IRC syntax and how to request thermochemistry (T, P) for extracting free energy, enthalpy, entropy of activation.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6.0 transition state optimization syntax: OptTS, and numerical frequency job for TS with MP2. Also IRC syntax and how to request thermochemistry (T, P) for extracting free energy, enthalpy, entropy of activation.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: mp2. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Find a transition state from a good TS guess: “If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS …”
- [SyntaxOption] TS_Mode: "you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword"
- [SyntaxOption] Hybrid_Hess: Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian with
exact calculation for atoms 0, 1, 5 and 6
- [SyntaxOption] TS_Active_Atoms: "See keywords TS_Active_Atoms and TS_Active_Atoms_Factor in the keywords list below."
- [SyntaxOption] fullScan: fullScan true # do not abort the scan with !ScanTS
- [SyntaxCommand] ! OptTS: ``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```
- [SyntaxParameter] 0.3: Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au)
Trust >0 - use trust radius update, i.e. 0.3 means:
start with trust radius

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 T
...CONTENT_TRUNCATED...
EF-algorithm ```

## [SyntaxCommand] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxPattern] ! IRC / %irc IRC keyword block @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0
! IRC
%irc

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:1dad1ec6e0b15ccb
- command:697dfe5b77277310
- command:eb15301d463a9ce2
- command:a2bff38389188b52
- option:cc8c9437ff7c790b
- pattern:543247a706c548db
- block:8b756fe2db814cfd: %geom | SyntaxBlock | 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
- option:f224497cdbac2de2: TS_Mode | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optts, ts, mp2, irc
- matched: optts, irc, ts
- missing: mp2
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:697dfe5b77277310: ! OptTS
- command:eb15301d463a9ce2: IRC
- command:a2bff38389188b52: ! B3LYP SV(P) TightSCF SlowConv OptTS
- pattern:543247a706c548db: ! IRC / %irc IRC keyword block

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
      "uid": "command:eb15301d463a9ce2"
    },
    {
      "uid": "command:a2bff38389188b52"
    },
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "pattern:543247a706c548db"
    },
    {
      "uid": "block:8b756fe2db814cfd",
      "name": "%geom",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:f224497cdbac2de2",
      "name": "TS_Mode",
      "kind": "SyntaxOption",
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
      "optts",
      "ts",
      "mp2",
      "irc"
    ],
    "matched": [
      "optts",
      "irc",
      "ts"
    ],
    "missing": [
      "mp2"
    ],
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
      "uid": "command:eb15301d463a9ce2",
      "name": "IRC",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "irc"
      ]
    },
    {
      "uid": "command:a2bff38389188b52",
      "name": "! B3LYP SV(P) TightSCF SlowConv OptTS",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:543247a706c548db",
      "name": "! IRC / %irc IRC keyword block",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105647_908be2b3/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105647_908be2b3/answer.md
Question: ORCA 6.0 MP2 RI-MP2 keywords, cc-pVTZ basis, and printing thermochemistry from a frequency calculation (Gibbs free energy correction, enthalpy correction, entropy).
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6.0 MP2 RI-MP2 keywords, cc-pVTZ basis, and printing thermochemistry from a frequency calculation (Gibbs free energy correction, enthalpy correction, entropy).

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ccpvtz. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run MP2 or RI-MP2 on a small molecule with reusable geometry parameters: The section provides repeated parameterized input examples for MP2, RI-MP2, and SCS-MP2 using the same %paras geometry setup.
- [SyntaxBlock] %paras: %paras rCO = 1.20
- [SyntaxOption] ACOH: ACOH = 120
- [SyntaxOption] rCH: rCH = 1.08
- [SyntaxOption] rCO: rCO = 1.20
- [SyntaxCommand] ! RIJCOSX: ! RHF RI-MP2 RIJCOSX def2-TZVP def2/J def2-TZVP/C TightSCF
- [SyntaxCommand] ! RI-JK: ! RHF RI-MP2 RI-JK def2-TZVP def2/JK def2-TZVP/C TightSCF
- [SyntaxCommand] ! FLOAT: single precision using ! FLOAT, UCFLOAT or CFLOAT

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxCommand] ! RI-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
! RI-MP2 def2-TZVP def2-TZVP/C TightSCF

## [UseCase] For RI-MP2 the *⟨S*ˆ2 *⟩* expectation value is computed in the unrestricted case according to... @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
For RI-MP2 the *⟨S*ˆ2 *⟩* expectation value is computed in the unrestricted case according to...

## [SyntaxCommand] ! DLPNO-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line. ... %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)

## [SyntaxCommand] ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1) @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:ae89bac23ffc07c3
- block:54614854aa1415c0
- command:38ff44590d0e6d48
- usecase:4ff3d6c719e2daec
- command:ab1ff863e59ac608
- command:c8d31b84b2a59a67
- command:952964292ccd059c: ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR | SyntaxCommand | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
- usecase:ec5806cd9ad459d3: DLPNO-MP2 response-property calculation | UseCase | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, rimp2, ccpvtz
- matched: rimp2, mp2
- missing: ccpvtz
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:38ff44590d0e6d48: ! RI-MP2
- block:54614854aa1415c0: %mp2
- command:ab1ff863e59ac608: ! DLPNO-MP2
- command:c8d31b84b2a59a67: ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)

Sources:
{
  "citations": [
    {
      "uid": "section:ae89bac23ffc07c3"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "command:38ff44590d0e6d48"
    },
    {
      "uid": "usecase:4ff3d6c719e2daec"
    },
    {
      "uid": "command:ab1ff863e59ac608"
    },
    {
      "uid": "command:c8d31b84b2a59a67"
    },
    {
      "uid": "command:952964292ccd059c",
      "name": "! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:ec5806cd9ad459d3",
      "name": "DLPNO-MP2 response-property calculation",
      "kind": "UseCase",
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "mp2",
      "rimp2",
      "ccpvtz"
    ],
    "matched": [
      "rimp2",
      "mp2"
    ],
    "missing": [
      "ccpvtz"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:38ff44590d0e6d48",
      "name": "! RI-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0",
      "matched_literals": [
        "rimp2"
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
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:c8d31b84b2a59a67",
      "name": "! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1)",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105656_95e9214b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_105656_95e9214b/answer.md
Question: ORCA NumFreq numerical frequency calculation: how to request frequencies and thermochemistry, and how to set temperature and pressure using %freq block for free energy/enthalpy/entropy output.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NumFreq numerical frequency calculation: how to request frequencies and thermochemistry, and how to set temperature and pressure using %freq block for free energy/enthalpy/entropy output.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

## [SyntaxBlock] %FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%FREQ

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

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxPattern] %freq XTBVPT2 False end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.2 Overtones, Combination Bands and Near IR Spectra via NEARIR / ORCA_manual_6_1_0
%freq XTBVPT2 False end

## [SyntaxPattern] %freq QuasiRRHO false / CutOffFreq <value> / end @ 4 Structure and Reactivity / 4.8 Thermochemistry / ORCA_manual_6_1_0
To switch-off the Quasi-RRHO method and use the RRHO method, use:

``` 
%freq QuasiRRHO false
CutOffFreq 35 # in cm-1
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- command:9ff7b1a7a67e18fb
- block:bb2095243d57b0bf
- pattern:b97d3c84a163fa70
- command:3092f000a0c8ab5f
- pattern:75e41e19accab328
- pattern:891287490b572656
- option:e5c7a26aad23cd8d: %pointcharges | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- option:01b24f0786ddc119: %LJCoefficients | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: numfreq, freq
- matched: numfreq, freq
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:bb2095243d57b0bf: %FREQ
- command:9ff7b1a7a67e18fb: ! NumFreq
- pattern:b97d3c84a163fa70: PHVA input example
- command:3092f000a0c8ab5f: !BP86 Freq

Sources:
{
  "citations": [
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "block:bb2095243d57b0bf"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "pattern:75e41e19accab328"
    },
    {
      "uid": "pattern:891287490b572656"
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
      "numfreq",
      "freq"
    ],
    "matched": [
      "numfreq",
      "freq"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:bb2095243d57b0bf",
      "name": "%FREQ",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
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
      "uid": "pattern:b97d3c84a163fa70",
      "name": "PHVA input example",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:3092f000a0c8ab5f",
      "name": "!BP86 Freq",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_110323_6b4c38f2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_110323_6b4c38f2/answer.md
Question: ORCA OptTS with MP2 numerical Hessian initial Hessian: how to request numerical Hessian for transition state optimization (NumHess / InHess), since MP2 analytic Hessian is not implemented.
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA OptTS with MP2 numerical Hessian initial Hessian: how to request numerical Hessian for transition state optimization (NumHess / InHess), since MP2 analytic Hessian is not implemented.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: numhess. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
OptTS | Transition structure optimization. Included as !OptTS

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxCommand] InHess read @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"use InHess read in order to improve convergence"

## [SyntaxOption] InHess @ 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0
The different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel in redundant internal coordinates... For minimizations we recommend the Almloef Hessian, which is the default for minimizations. ... Read may be used to input an exact Hessian or one that has been calculated at a lower level of theory... From version 2.5.30 on this option is also available in redundant internal coordinates.

## [SyntaxCommand] ! OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
``` ! B3LYP SV(P) TightSCF SlowConv OptTS performs a TS optimization with the EF-algorithm ```

## [SyntaxCommand] ! B3LYP SV(P) TightSCF SlowConv OptTS @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
! B3LYP SV(P) TightSCF SlowConv OptTS

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- option:cc8c9437ff7c790b
- block:54614854aa1415c0
- command:165c5d0bda8fc684
- option:c097b698dda06ba0
- command:697dfe5b77277310
- command:a2bff38389188b52
- pattern:47456cce42a26868: ! opt %geom inhess read inhessname "h2o.hess" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0
- pattern:0efe94f28cd77dec: %GEOM / InHess READ / InHessName "basename.carthess" / END | SyntaxPattern | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: optts, mp2, numhess, inhess
- matched: optts, inhess, mp2
- missing: numhess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:cc8c9437ff7c790b: OptTS
- option:c097b698dda06ba0: InHess
- block:54614854aa1415c0: %mp2
- command:165c5d0bda8fc684: InHess read

Sources:
{
  "citations": [
    {
      "uid": "option:cc8c9437ff7c790b"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "command:165c5d0bda8fc684"
    },
    {
      "uid": "option:c097b698dda06ba0"
    },
    {
      "uid": "command:697dfe5b77277310"
    },
    {
      "uid": "command:a2bff38389188b52"
    },
    {
      "uid": "pattern:47456cce42a26868",
      "name": "! opt %geom inhess read inhessname \"h2o.hess\" PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.7 Printing Hessian in Internal Coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:0efe94f28cd77dec",
      "name": "%GEOM / InHess READ / InHessName \"basename.carthess\" / END",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.8 Using model Hessian from previous calculations / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "optts",
      "mp2",
      "numhess",
      "inhess"
    ],
    "matched": [
      "optts",
      "inhess",
      "mp2"
    ],
    "missing": [
      "numhess"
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
      "uid": "option:c097b698dda06ba0",
      "name": "InHess",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.2 Initial Hessian for Minimization / ORCA_manual_6_1_0",
      "matched_literals": [
        "inhess"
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
      "uid": "command:165c5d0bda8fc684",
      "name": "InHess read",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_111219_e8495a56/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_cl-_ch3cl_sn2_reaction_20260910_185636_49f484aa/artifacts/evidence/kg_queries/20260910_111219_e8495a56/answer.md
Question: ORCA %irc block keywords: MaxIter, InitHess, direction forward and reverse, EndPoint, and how to run IRC with MP2 numerical Hessian (starting Hessian for the reaction coordinate mode).
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %irc block keywords: MaxIter, InitHess, direction forward and reverse, EndPoint, and how to run IRC with MP2 numerical Hessian (starting Hessian for the reaction coordinate mode).

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: inithess. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] IRC @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / ORCA_manual_6_1_0
IRC

## [Conceptual context] endpoint @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
endpoint

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute a new Hessian at the beginning of the IRC run when needed: "a new Hessian is computed at the beginning of the IRC run."
- [SyntaxOption] %irc: if no Hessian is defined via the %irc block, a new Hessian is computed at the beginning of the IRC run.
- [SyntaxBlock] * xyz 0 2: ``` ! B3LYP SV(P) TightSCF KDIIS SOSCF Freq IRC * xyz 0 2 ... * ```
- [TemplateVariable] %irc: if no Hessian is defined via the %irc block
- [SyntaxPattern] IRC trajectory XYZ files: A final trajectory (_IRC_Full_trj.xyz) is generated ... Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files
- [SyntaxCommand] IRC: The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords.

## [SyntaxOption] MaxIter @ 2 Essential Calculation Elements / 2.14 Integral Handling / ORCA_manual_6_1_0
MaxIter 100 # Max. no. of SCF iterations

## [SyntaxBlock] %mp2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxPattern] MaxIter in the %mdci block @ 5 Spectroscopy and Properties / 5.9 Excited States via EOM-CCSD / 5.9.4 Some tips and tricks for EOM-CC calculation / ORCA_manual_6_1_0
setting MaxIter in the %mdci block to a larger value

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:eb15301d463a9ce2
- concept:ad65d91ba5fc5f44
- section:63ebeb1aad73d7ba
- option:4508a9419f4e73e8
- block:54614854aa1415c0
- pattern:18078816b26eb499
- usecase:c6256a83b2fde459: for i from 0 to maxIter do | UseCase | 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.12 GoTo / ORCA_manual_6_1_0
- option:ef72c37be9d1b9e6: Direction | SyntaxOption | 4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: irc, maxiter, inithess, endpoint, mp2
- matched: maxiter, endpoint, irc, mp2
- missing: inithess
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:4508a9419f4e73e8: MaxIter
- block:54614854aa1415c0: %mp2
- environmentvariable:eb15301d463a9ce2: IRC
- concept:ad65d91ba5fc5f44: endpoint

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:eb15301d463a9ce2"
    },
    {
      "uid": "concept:ad65d91ba5fc5f44"
    },
    {
      "uid": "section:63ebeb1aad73d7ba"
    },
    {
      "uid": "option:4508a9419f4e73e8"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "pattern:18078816b26eb499"
    },
    {
      "uid": "usecase:c6256a83b2fde459",
      "name": "for i from 0 to maxIter do",
      "kind": "UseCase",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.12 GoTo / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:ef72c37be9d1b9e6",
      "name": "Direction",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.2 Keywords / ORCA_manual_6_1_0"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "irc",
      "maxiter",
      "inithess",
      "endpoint",
      "mp2"
    ],
    "matched": [
      "maxiter",
      "endpoint",
      "irc",
      "mp2"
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
      "uid": "concept:ad65d91ba5fc5f44",
      "name": "endpoint",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.4 Intrinsic Reaction Coordinate / 4.4.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "endpoint"
      ]
    }
  ]
}

