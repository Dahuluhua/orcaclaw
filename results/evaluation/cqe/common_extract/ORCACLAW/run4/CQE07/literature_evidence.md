## output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_171140_95afcb0b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_171140_95afcb0b/answer.md
Question: How to run a CASSCF(4,4) calculation in ORCA with cc-pVDZ basis set, including the %casscf block (nel, norb, mult, nroots) and how to perform a relaxed surface scan or constrain dihedral for the central C-C bond rotation?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a CASSCF(4,4) calculation in ORCA with cc-pVDZ basis set, including the %casscf block (nel, norb, mult, nroots) and how to perform a relaxed surface scan or constrain dihedral for the central C-C bond rotation?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: casscf, cc. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a CIM-RI-MP2 calculation: ! RI-MP2 cc-pVDZ cc-pVDZ/C CIM ... %CIM ... CIMTHRESH 0.0005 ... * xyzfile 0 1 CIM.xyz
- [SyntaxBlock] %CIM: %CIM
- [SyntaxOption] CIMTHRESH: There is only one parameter 'CIMTHRESH' in CIM approach, controlling the construction of CIM subsystems... The default value of CIMTHRESH is 0.001. If accurate results are needed, a tighter CIMTHRESH must be used.
- [SyntaxCommand] ! DLPNO-CCSD(T) cc-pVDZ cc-pVDZ/C CIM: ! DLPNO-CCSD(T) cc-pVDZ cc-pVDZ/C CIM
- [SyntaxParameter] cc-pVDZ: ! RI-MP2 cc-pVDZ cc-pVDZ/C CIM
- [SyntaxPattern] CIM-RI-MP2 calculation: CIM-RI-MP2 calculation

! RI-MP2 cc-pVDZ cc-pVDZ/C CIM
%CIM
CIMTHRESH 0.0005 # Default value is 0.001
end
* xyzfile 0 1 CIM.xyz
- [SyntaxPattern] CIM-DLPNO-CCSD calculation: CIM-DLPNO-CCSD calculation

! DLPNO-CCSD(T) cc-pVDZ cc-pVDZ/C CIM
* xyzfile 0 1 CIM.xyz

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxParameter] cc-pVDZ @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
! RI-MP2 cc-pVDZ cc-pVDZ/C CIM

## [SyntaxPattern] !cc-pVDZ moread pal4 @ 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.5 Example_ Porphine π-active space calculation / ORCA_manual_6_1_0
!cc-pVDZ moread pal4

## [SyntaxCommand] !bt-PNO-IP-EOM-CCSD @ 5 Spectroscopy and Properties / 5.15 Core-Level Spectroscopy with Coupled Cluster Methods / 5.15.1 Core-Ionization / ORCA_manual_6_1_0
!bt-PNO-IP-EOM-CCSD ExtremeSCF cc-pvdz cc-pvdz/c

## [SyntaxPattern] %casscf ... end end @ 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0
``` 
%casscf
...
end
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:469da5e4997df6dc
- block:9f6a9d7dc5557e60
- param:378c34e5f395706d
- pattern:df66a0e351db7e97
- command:00639f0c5e6f0f4d
- pattern:5ec34a6c656cf3b1
- param:e19cb5465deb81d4: cc-pVDZ/C | SyntaxParameter | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
- block:9b3d7169dbeabe12: %casscf ... end | SyntaxBlock | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: casscf, ccpvdz, cc
- matched: ccpvdz
- missing: casscf, cc
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:378c34e5f395706d: cc-pVDZ
- pattern:df66a0e351db7e97: !cc-pVDZ moread pal4
- block:9f6a9d7dc5557e60: %casscf
- param:e19cb5465deb81d4: cc-pVDZ/C

Sources:
{
  "citations": [
    {
      "uid": "section:469da5e4997df6dc"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "param:378c34e5f395706d"
    },
    {
      "uid": "pattern:df66a0e351db7e97"
    },
    {
      "uid": "command:00639f0c5e6f0f4d"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1"
    },
    {
      "uid": "param:e19cb5465deb81d4",
      "name": "cc-pVDZ/C",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9b3d7169dbeabe12",
      "name": "%casscf ... end",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0"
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
      "casscf",
      "ccpvdz",
      "cc"
    ],
    "matched": [
      "ccpvdz"
    ],
    "missing": [
      "casscf",
      "cc"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:378c34e5f395706d",
      "name": "cc-pVDZ",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccpvdz"
      ]
    },
    {
      "uid": "pattern:df66a0e351db7e97",
      "name": "!cc-pVDZ moread pal4",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.5 Example_ Porphine π-active space calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:e19cb5465deb81d4",
      "name": "cc-pVDZ/C",
      "kind": "SyntaxParameter",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_172833_89f6f977/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_172833_89f6f977/answer.md
Question: How to run a relaxed surface scan in ORCA using the Scan block with a dihedral constraint, in combination with Opt, so that the geometry of each scan step is optimized while keeping the scanned coordinate fixed?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a relaxed surface scan in ORCA using the Scan block with a dihedral constraint, in combination with Opt, so that the geometry of each scan step is optimized while keeping the scanned coordinate fixed?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## [SyntaxPattern] geometry scan computation sequence @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0
(a) incrementing the value of the parameter to be scanned (b) evaluating the functions that assign values to parameters, and (c) evaluating functions that assign values to geometrical variables

## [TemplateVariable] Scan @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0
Scan | Must include !ScanTS for transition state scan.

## [SyntaxPattern] relaxed surface scan @ 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0
"directly combine the TS optimization with the results of a relaxed surface scan"

## [SyntaxPattern] scan_1D_1M_1P.cmp @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0
Filename  scan\_1D\_1M\_1P.cmp

## [UseCase] 1-Dimensional geometry scan @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0
This is an example script for a 1-Dimensional geometry scan.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- option:53aefec08170b2eb
- pattern:7d9a69df98900b73
- templatevar:53aefec08170b2eb
- pattern:79d318657e855358
- pattern:bae95afcb49fb3ec
- usecase:67d60d725781abf3
- concept:53aefec08170b2eb: scan | Concept | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
- workflow:79d318657e855358: Relaxed surface scan | WorkflowStep | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: scan
- matched: scan
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- concept:53aefec08170b2eb: scan

### Related alternatives

- option:53aefec08170b2eb: scan
- workflow:79d318657e855358: Relaxed surface scan
- concept:79d318657e855358: Relaxed surface scan
- pattern:79d318657e855358: relaxed surface scan

Sources:
{
  "citations": [
    {
      "uid": "option:53aefec08170b2eb"
    },
    {
      "uid": "pattern:7d9a69df98900b73"
    },
    {
      "uid": "templatevar:53aefec08170b2eb"
    },
    {
      "uid": "pattern:79d318657e855358"
    },
    {
      "uid": "pattern:bae95afcb49fb3ec"
    },
    {
      "uid": "usecase:67d60d725781abf3"
    },
    {
      "uid": "concept:53aefec08170b2eb",
      "name": "scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:79d318657e855358",
      "name": "Relaxed surface scan",
      "kind": "WorkflowStep",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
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
      "scan"
    ],
    "matched": [
      "scan"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "concept:53aefec08170b2eb",
      "name": "scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:79d318657e855358",
      "name": "Relaxed surface scan",
      "kind": "WorkflowStep",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:79d318657e855358",
      "name": "Relaxed surface scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:79d318657e855358",
      "name": "relaxed surface scan",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_172846_6a4a6856/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_172846_6a4a6856/answer.md
Question: What is the exact ORCA input for a relaxed surface scan (relaxed PES scan), combining Opt with a Scan block so each dihedral step is geometry-optimized while the scanned dihedral is held fixed? Show the Opt and Scan keyword combination and the Recalc or compound syntax.
Answer excerpt:
# ORCA manual KG answer

## Question

What is the exact ORCA input for a relaxed surface scan (relaxed PES scan), combining Opt with a Scan block so each dihedral step is geometry-optimized while the scanned dihedral is held fixed? Show the Opt and Scan keyword combination and the Recalc or compound syntax.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Relaxed surface scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Consider, for example, the relaxed surface scan from section *Theory, where the methyl group is given first in an arbitrary Cartesian reference frame and then the water molecule is specified in internal coordinates

## [Conceptual context] Scan coordinate specification @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
B 0 1 = 1.35, 1.10, 12 ... B 0 2 = 1.20, 1.00, 5 ... A 2 0 1 = 140, 100, 5

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Perform a multidimensional relaxed surface scan: ORCA now allows up to three coordinates to be scanned within one calculation.

Simultaneous multidimensional scans, in which all scan coordinates are changed at the same time, can be requested via the following keyword
- [SyntaxOption] S
...CONTENT_TRUNCATED...
sted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0
perform SA-CASSCF calculation upon appropriate rotation of MOs ... %scf rotate {23,27} end ... %casscf nel 6 norb 6 mult 1 nroots 4 end ... %rr HessName "hexatriene_bp86.hess" NMList 10,11,18,24,26,28,29,31,32 NSteps 6 FreqAlter true EnStep 0.0001 State 3 end

## [SyntaxPattern] example011.inp workflow @ 5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0
example011.inp ... first do single point RHF calculation ... perform SA-CASSCF calculation upon appropriate rotation of MOs ... do normal mode scan calculations to map CASSCF ground and excited-state PESs

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- workflow:79d318657e855358
- concept:c32aa4c609280afb
- section:80b2aa985ba955e7
- option:53aefec08170b2eb
- pattern:588166864136f242
- pattern:f3e7c32968c08019
- concept:53aefec08170b2eb: scan | Concept | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
- environmentvariable:bb4e1313cdd8219f: PES | EnvironmentVariable | 2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: pes, scan
- matched: scan, pes
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:53aefec08170b2eb: scan
- environmentvariable:bb4e1313cdd8219f: PES
- pattern:588166864136f242: SA-CASSCF normal mode scan workflow
- pattern:4548fea5884222d1: simultaneous multidimensional scan input

Sources:
{
  "citations": [
    {
      "uid": "workflow:79d318657e855358"
    },
    {
      "uid": "concept:c32aa4c609280afb"
    },
    {
      "uid": "section:80b2aa985ba955e7"
    },
    {
      "uid": "option:53aefec08170b2eb"
    },
    {
      "uid": "pattern:588166864136f242"
    },
    {
      "uid": "pattern:f3e7c32968c08019"
    },
    {
      "uid": "concept:53aefec08170b2eb",
      "name": "scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "environmentvariable:bb4e1313cdd8219f",
      "name": "PES",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0"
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
      "pes",
      "scan"
    ],
    "matched": [
      "scan",
      "pes"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:53aefec08170b2eb",
      "name": "scan",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
      ]
    },
    {
      "uid": "environmentvariable:bb4e1313cdd8219f",
      "name": "PES",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.23 Numerical Gradients / 2.23.1 Some Notes and Tricks / ORCA_manual_6_1_0",
      "matched_literals": [
        "pes"
      ]
    },
    {
      "uid": "pattern:588166864136f242",
      "name": "SA-CASSCF normal mode scan workflow",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:4548fea5884222d1",
      "name": "simultaneous multidimensional scan input",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_184045_6efa7e04/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_184045_6efa7e04/answer.md
Question: In ORCA 6.0, does the %geom Scan block run a rigid single-point scan when used WITHOUT the Opt keyword, or does it require Opt (relaxed scan) or a separate keyword to activate? Why might a %geom Scan block be silently ignored and only produce a single SCF point?
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA 6.0, does the %geom Scan block run a rigid single-point scan when used WITHOUT the Opt keyword, or does it require Opt (relaxed scan) or a separate keyword to activate? Why might a %geom Scan block be silently ignored and only produce a single SCF point?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: without, scf. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] OPT @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0
OPT

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] Geometry scan specification @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
Code block line "%geom scan B 4 0 = 2.0, 1.0, 15 end end"

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxPattern] geometry scan computation sequence @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.4 Defining Geometry Parameters and Scanning Potential Energy Surfaces / ORCA_manual_6_1_0
(a) incrementing the value of the parameter to be scanned (b) evaluating the functions that assign values to parameters, and (c) evaluating functions that assign values to geometrical variables

## [UseCase] 1-Dimensional geometry scan @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0
This is an example script for a 1-Dimensional geometry scan.

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:4d29ea5f748c4cfd
- pattern:e06eecdc5dc3d344
- block:7423ba74f93a4aac
- pattern:7d9a69df98900b73
- usecase:67d60d725781abf3
- block:8b756fe2db814cfd
- option:53aefec08170b2eb: scan | SyntaxOption | 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
- templatevar:53aefec08170b2eb: Scan | TemplateVariable | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: geom, without, scf, scan, opt
- matched: scan, opt, geom
- missing: without, scf
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:53aefec08170b2eb: scan
- block:8b756fe2db814cfd: %geom
- environmentvariable:4d29ea5f748c4cfd: OPT
- block:7423ba74f93a4aac: % geom

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:4d29ea5f748c4cfd"
    },
    {
      "uid": "pattern:e06eecdc5dc3d344"
    },
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "pattern:7d9a69df98900b73"
    },
    {
      "uid": "usecase:67d60d725781abf3"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:53aefec08170b2eb",
      "name": "Scan",
      "kind": "TemplateVariable",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.6 Tranistion State Theory Keywords / ORCA_manual_6_1_0"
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
      "geom",
      "without",
      "scf",
      "scan",
      "opt"
    ],
    "matched": [
      "scan",
      "opt",
      "geom"
    ],
    "missing": [
      "without",
      "scf"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:53aefec08170b2eb",
      "name": "scan",
      "kind": "SyntaxOption",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0",
      "matched_literals": [
        "scan"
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
      "uid": "environmentvariable:4d29ea5f748c4cfd",
      "name": "OPT",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.5 MP2 and RI-MP2 Gradients / ORCA_manual_6_1_0",
      "matched_literals": [
        "opt"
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


## output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_192658_1c5c81b2/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260911_011116_34548530/artifacts/evidence/kg_queries/20260910_192658_1c5c81b2/answer.md
Question: What CASSCF convergence keywords (ShiftUp, ShiftDn, GradScaling, DIIS, MaxIter) help converge difficult CASSCF orbital optimization that shows root-flipping or oscillating natural occupations, especially for near-degenerate active spaces in twisted polyenes?
Answer excerpt:
# ORCA manual KG answer

## Question

What CASSCF convergence keywords (ShiftUp, ShiftDn, GradScaling, DIIS, MaxIter) help converge difficult CASSCF orbital optimization that shows root-flipping or oscillating natural occupations, especially for near-degenerate active spaces in twisted polyenes?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: shiftup, shiftdn. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] DIIS solver @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0
2 # DIIS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.7 Thresholds / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] use MP2 natural orbitals: the CASSCF is done with MP2 natural orbitals which is a good idea
- [TemplateVariable] CO: Now we choose the CO molecule (1.128 Ångström)
- [SyntaxPattern] Convenient input example: ! Def2-SVP Def2-SV/C RI-MP2 CCSD(T)
%base "1"
%mp2 density relaxed
donatorbs true
end
* int 0 1
C 0 0 0 0.000000 0.000 0.000
O 1 0 0 1.128 0.000 0.000
*
$new_job
! aug-SVP MRACPF
! moread
%moinp "1.mp2nat"
%casscf nel 10
norb 8
mult 1
nroots 1
shiftup 2
shiftdn 2
end
%mrci tsel 1e-8
tpre 1e-6
end
- [SyntaxPattern] SCF / RI-MP2 / CCSD(T) / CASSCF(10,8) / MRACPF results: SCF = -112.6459
RI-MP2 = -112.9330
CCSD = -112.9398
CCSD(T) = -112.9506
CASSCF(10,8) = -112.7769
MRACPF = -112.9514
- [TemplateVariable] AllSingl
...CONTENT_TRUNCATED...
stries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
GradScaling 0.5 # constant damping in all steps

## [SyntaxPattern] Convenient input example @ 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.7 Thresholds / ORCA_manual_6_1_0
! Def2-SVP Def2-SV/C RI-MP2 CCSD(T)
%base "1"
%mp2 density relaxed
donatorbs true
end
* int 0 1
C 0 0 0 0.000000 0.000 0.000
O 1 0 0 1.128 0.000 0.000
*
$new_job
! aug-SVP MRACPF
! moread
%moinp "1.mp2nat"
%casscf nel 10
norb 8
mult 1
nroots 1
shiftup 2
shiftdn 2
end
%mrci tsel 1e-8
tpre 1e-6
end

## [SyntaxPattern] %casscf ... end end @ 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0
``` 
%casscf
...
end
end
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:c853476cd77fc8c1
- section:32a54f80183b7d0e
- block:9f6a9d7dc5557e60
- option:5b3de1dfbd7d1e0c
- pattern:d9fb61fffc2b58e9
- pattern:5ec34a6c656cf3b1
- block:9b3d7169dbeabe12: %casscf ... end | SyntaxBlock | 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0
- block:45ed84402f882031: orbital optimization | SyntaxBlock | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: casscf, shiftup, shiftdn, gradscaling, diis
- matched: casscf, gradscaling, diis
- missing: shiftup, shiftdn
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:9f6a9d7dc5557e60: %casscf
- option:5b3de1dfbd7d1e0c: GradScaling
- concept:c853476cd77fc8c1: DIIS solver
- pattern:d9fb61fffc2b58e9: Convenient input example

Sources:
{
  "citations": [
    {
      "uid": "concept:c853476cd77fc8c1"
    },
    {
      "uid": "section:32a54f80183b7d0e"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "option:5b3de1dfbd7d1e0c"
    },
    {
      "uid": "pattern:d9fb61fffc2b58e9"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1"
    },
    {
      "uid": "block:9b3d7169dbeabe12",
      "name": "%casscf ... end",
      "kind": "SyntaxBlock",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:45ed84402f882031",
      "name": "orbital optimization",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0"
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
      "casscf",
      "shiftup",
      "shiftdn",
      "gradscaling",
      "diis"
    ],
    "matched": [
      "casscf",
      "gradscaling",
      "diis"
    ],
    "missing": [
      "shiftup",
      "shiftdn"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    },
    {
      "uid": "option:5b3de1dfbd7d1e0c",
      "name": "GradScaling",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0",
      "matched_literals": [
        "gradscaling"
      ]
    },
    {
      "uid": "concept:c853476cd77fc8c1",
      "name": "DIIS solver",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.3 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "diis"
      ]
    },
    {
      "uid": "pattern:d9fb61fffc2b58e9",
      "name": "Convenient input example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.7 Thresholds / ORCA_manual_6_1_0"
    }
  ]
}

