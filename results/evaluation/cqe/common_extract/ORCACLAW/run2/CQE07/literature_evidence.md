## output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125358_571a50ad/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125358_571a50ad/answer.md
Question: CASSCF keyword syntax with active space specification (nel,norb), and constrained geometry scan along a dihedral angle in ORCA 6.0 (Scan/Constraint with dihedral coordinate)
Answer excerpt:
# ORCA manual KG answer

## Question

CASSCF keyword syntax with active space specification (nel,norb), and constrained geometry scan along a dihedral angle in ORCA 6.0 (Scan/Constraint with dihedral coordinate)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] %casscf @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end

## [SyntaxParameter] CASSCF @ 5 Spectroscopy and Properties / 5.3 Fractional Occupation Number Weighted Density (FOD) / 5.3.1 Basic Usage / ORCA_manual_6_1_0
useful for finding a suitable active space for e.g. in CASSCF calculations.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Scan a potential energy surface for a multireference system: A rigid scan along the twisting coordinate of C2H4... We first generate a "reference" PES with the MRACPF method... Note that we scan from outward to inward.
- [SyntaxBlock] %casscf: %casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end
- [SyntaxPattern] twisting the double bond of C2H4 input: ``` ... twisting the double bond of C2H4 ... ```
- [SyntaxBlock] %mrci: %mrci tsel 1e-10 tpre 1e-10 end

## [SyntaxPattern] CASSCF simple input keyword line @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0
Simple input keywords for CASSCF are given in Table 3.47. All of them require the CASSCF block as minimal input

## [SyntaxPattern] %casscf ... end end @ 3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0
``` 
%casscf
...
end
end
```

## [SyntaxBlock] %casscf ... end @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0
%casscf
nel 8
norb 7
mult 1
nroots 10
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:db4956d643d590c1
- block:9f6a9d7dc5557e60
- param:a24fd0ef309f901f
- section:8cb54bb04da1c2c1
- pattern:1b011bf3604203e1
- pattern:5ec34a6c656cf3b1
- block:9b3d7169dbeabe12
- block:444d0080aafefd44: %METHOD | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: casscf
- matched: casscf
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:9f6a9d7dc5557e60: %casscf
- param:a24fd0ef309f901f: CASSCF

### Related alternatives

- section:8cb54bb04da1c2c1: Same-section syntax evidence
- pattern:1b011bf3604203e1: CASSCF simple input keyword line
- block:444d0080aafefd44: %METHOD
- pattern:5ec34a6c656cf3b1: %casscf ... end end

Sources:
{
  "citations": [
    {
      "uid": "concept:db4956d643d590c1"
    },
    {
      "uid": "block:9f6a9d7dc5557e60"
    },
    {
      "uid": "param:a24fd0ef309f901f"
    },
    {
      "uid": "section:8cb54bb04da1c2c1"
    },
    {
      "uid": "pattern:1b011bf3604203e1"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1"
    },
    {
      "uid": "block:9b3d7169dbeabe12"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:db4956d643d590c1",
      "statement": "Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available:",
      "name": "ORCA 6.1",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
  "stats": {
    "source_count": 14,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "casscf"
    ],
    "matched": [
      "casscf"
    ],
    "missing": [],
    "boundary": "
...CONTENT_TRUNCATED...
"matched_literals": [
        "casscf"
      ]
    },
    {
      "uid": "param:a24fd0ef309f901f",
      "name": "CASSCF",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.3 Fractional Occupation Number Weighted Density (FOD) / 5.3.1 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "casscf"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "section:8cb54bb04da1c2c1",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1b011bf3604203e1",
      "name": "CASSCF simple input keyword line",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.4 Keywords / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:444d0080aafefd44",
      "name": "%METHOD",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.5 SCF Grid Keyword List / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5ec34a6c656cf3b1",
      "name": "%casscf ... end end",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.16 Density Matrix Renormalization Group (DMRG) / 3.16.4 Keywords / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125431_984c9b1c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125431_984c9b1c/answer.md
Question: ORCA %geom Scan syntax for dihedral coordinate, the D coordinate type for scanning a dihedral angle, and the B bend coordinate type
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA %geom Scan syntax for dihedral coordinate, the D coordinate type for scanning a dihedral angle, and the B bend coordinate type

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxBlock] % geom @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% geom

## [SyntaxBlock] %geom @ 2 Essential Calculation Elements / 2.11 Counterpoise Corrections / 2.11.1 Boys-Bernardi Counterpoise Correction (BB-CP) / ORCA_manual_6_1_0
%geom

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For this example, a complete geometry optimization is going to be performed during the ORCA c...: For this example, a complete geometry optimization is going to be performed during the ORCA c...
- [SyntaxOption] constraints: constraints
- [SyntaxBlock] % geom: % geom
- [SyntaxParameter] 0.500000: while for atoms three bonds apart depends on the type of force field, and in this case is 0.5
- [SyntaxBlock] % ljcoefficients: % ljcoefficients "chignolin.lj"
- [SyntaxBlock] % pointcharges: % pointcharges "chignolin.pc"
- [SyntaxCommand] QCModelORCA: qcmodel = pMolecule.QCModelORCA(command=os.getenv("ORCA_COMMAND"), deleteJobFiles=False, header="bp86 def2-svp qmmmopt/pdynamo", job="chignolin", run=True)

## [SyntaxPattern] %geom / InHessName Hessian input pattern @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0
%geom
inhess Read # this command comes with:
InHessName "yourHessian.hess" # filename of Hessian input file
end

## [SyntaxOption] constraints @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
constraints

## [SyntaxParameter] "chignolin.pc" @ 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
% pointcharges "chignolin.pc"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- block:7423ba74f93a4aac
- block:8b756fe2db814cfd
- section:fa28e27a49676496
- pattern:e8805ea217b62936
- option:d178923285d63e99
- param:6bd2bf0f50891ce2
- param:976100ed69c7a1a0: "chignolin.lj" | SyntaxParameter | 6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: geom
- matched: geom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- block:7423ba74f93a4aac: % geom
- block:8b756fe2db814cfd: %geom

### Related alternatives

- section:fa28e27a49676496: Same-section syntax evidence
- pattern:e8805ea217b62936: %geom / InHessName Hessian input pattern
- param:6bd2bf0f50891ce2: "chignolin.pc"
- param:976100ed69c7a1a0: "chignolin.lj"

Sources:
{
  "citations": [
    {
      "uid": "block:7423ba74f93a4aac"
    },
    {
      "uid": "block:8b756fe2db814cfd"
    },
    {
      "uid": "section:fa28e27a49676496"
    },
    {
      "uid": "pattern:e8805ea217b62936"
    },
    {
      "uid": "option:d178923285d63e99"
    },
    {
      "uid": "param:6bd2bf0f50891ce2"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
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
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "geom"
    ],
    "matched": [
      "geom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. Thi
...CONTENT_TRUNCATED...
ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0",
      "matched_literals": [
        "geom"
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
  ],
  "related_evidence": [
    {
      "uid": "section:fa28e27a49676496",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:e8805ea217b62936",
      "name": "%geom / InHessName Hessian input pattern",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.2 Introduction to Transition State Searches / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:6bd2bf0f50891ce2",
      "name": "\"chignolin.pc\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:976100ed69c7a1a0",
      "name": "\"chignolin.lj\"",
      "kind": "SyntaxParameter",
      "source": "6 Multiscale Simulations / 6.4 QM_MM via Interfaces to ORCA / 6.4.2 ORCA and pDynamo / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125440_0996a348/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_butadiene_20260910_205310_623f9fd9/artifacts/evidence/kg_queries/20260910_125440_0996a348/answer.md
Question: how to specify a relaxed surface scan over a dihedral angle, Scan keyword with end, the D 0 1 2 3 and B 0 1 2 dihedral bend coordinate definitions and NSteps for number of scan points
Answer excerpt:
# ORCA manual KG answer

## Question

how to specify a relaxed surface scan over a dihedral angle, Scan keyword with end, the D 0 1 2 3 and B 0 1 2 dihedral bend coordinate definitions and NSteps for number of scan points

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] scan @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.5 Mixing internal and Cartesian coordinates / ORCA_manual_6_1_0
scan

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Quantum-chemically assisted simulation of optical bandshapes and resonance Raman spectra: The present example illustrates the application of normal mode scan calculations for the evaluation of excited state harmonic parameters that are necessary to simulate optical spectra within the IMDHO model.
- [SyntaxBlock] %el_states: one needs to modify the %el_states block in the file example010.asa.inp: ; $el_states
- [SyntaxBlock] $el_states_c: $el_states_c
1
1 1 1 0 0 0 0
- [SyntaxCommand] TDDFT: TDDFT excited state gradient calculations are performed on top of a TDDFT calculation

## [SyntaxOption] NSteps @ 5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0
NSteps 6

## [SyntaxPattern] scan loop over umbrella angles @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.10 Umbrella script / ORCA_manual_6_1_0
for iang from 0 to nsteps-1 do ... EndFor

## [SyntaxPattern] for iStep from 0 to NSteps-1 Do @ 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.5 Scan / ORCA_manual_6_1_0
for iStep from 0 to NSteps-1 Do

## [SyntaxPattern] if (iang>0 and iang<nsteps-1) then ... endif @ 8 Workflows and Automatization / 8.2 Compound / 8.2.4 Data manipulation / ORCA_manual_6_1_0
`if (iang>0 and iang<nsteps-1) then ... endif`

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:53aefec08170b2eb
- section:52f58524c4fdc515
- option:055a594cc27a16a0
- pattern:721ce0d413f64dcc
- pattern:0335d237a003c64a
- pattern:fbe84b4ddc442912
- pattern:6199bf5023c57848: for iang from 0 to nsteps-1 do | SyntaxPattern | 8 Workflows and Automatization / 8.2 Compound / 8.2.3 Running calculations / ORCA_manual_6_1_0
- param:30ae43ad1aa0a416: amin | SyntaxParameter | 8 Workflows and Automatization / 8.2 Compound / 8.2.2 Defining variables / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nsteps, scan
- matched: scan, nsteps
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:055a594cc27a16a0: NSteps
- concept:53aefec08170b2eb: scan
- pattern:721ce0d413f64dcc: scan loop over umbrella angles
- section:52f58524c4fdc515: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:53aefec08170b2eb"
    },
    {
      "uid": "section:52f58524c4fdc515"
    },
    {
      "uid": "option:055a594cc27a16a0"
    },
    {
      "uid": "pattern:721ce0d413f64dcc"
    },
    {
      "uid": "pattern:0335d237a003c64a"
    },
    {
      "uid": "pattern:fbe84b4ddc442912"
    },
    {
      "uid": "pattern:6199bf5023c57848",
      "name": "for iang from 0 to nsteps-1 do",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.2 Compound / 8.2.3 Running calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:30ae43ad1aa0a416",
      "name": "amin",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.2 Compound / 8.2.2 Defining variables / ORCA_manual_6_1_0"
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
      "nsteps",
      "scan"
    ],
    "matched": [
      "scan",
      "nsteps"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:055a594cc27a16a0",
      "name": "NSteps",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0",
      "matched_literals": [
        "nsteps"
      ]
    },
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
      "uid": "pattern:721ce0d413f64dcc",
      "name": "scan loop over umbrella angles",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.10 Umbrella script / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:52f58524c4fdc515",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.16. Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro / 5.16.4 Quantum-Chemically Assisted Simulations and Fits of Optical Bandshapes and Resonance Raman In / ORCA_manual_6_1_0"
    }
  ]
}

