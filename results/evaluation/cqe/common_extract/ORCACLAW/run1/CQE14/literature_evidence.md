## output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_113923_b27e41f9/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_113923_b27e41f9/answer.md
Question: How to compute vibrational frequencies (numerical Hessian) and IR intensities with CCSD, and how to specify isotope masses for D2O
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute vibrational frequencies (numerical Hessian) and IR intensities with CCSD, and how to specify isotope masses for D2O

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: d2o. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CCSD @ 10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0
CCSD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Detect saddle-point character from Hessian eigenvalues and frequencies: The two lowest eigenvalues of the Hessian at the last optimization step are clearly negative, so this solution is a secondorder saddle point, as expected and targeted in the optimization. Do not rely on the configuration to determine the saddle point order if you use hybrid functionals! ... frequencies show this is actually not a minimum, but a saddle point on the geometry space!
- [SyntaxCommand] !wB97M-D4: !wB97M-D4 DEF2-TZVP DELTASCF UHF OPT FREQ %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.00000 0.00000 -0.60298 O -0.74131 -0.10909 0.45746 H 0.00000 0.93467 -1.18217 H 0.00000 -0.93467 -1.18217 *
- [SyntaxCommand] !UKS: !UKS aug-cc-pVDZ PBE DeltaSCF
- [SyntaxCommand] !SOSCF: !SOSCF NoDIIS NoTRAH
- [SyntaxCommand] !SCFCheckGrad: !SCFCheckGrad

## [SyntaxParameter] ir @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.1 IR Spectra / ORCA_manual_6_1_0
orca_mapspc Test-Freq-H2CO.out ir -w2
...CONTENT_TRUNCATED...
s / 5.4.7 Excited States with PNO based coupled cluster methods / ORCA_manual_6_1_0
The simplest way to perform a PNO based EOM calculation is via the usage of the bt-PNO-EOM-CCSD keyword

## [SyntaxPattern] ----------------------- VIBRATIONAL FREQUENCIES ----------------------- @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
``` ----------------------- VIBRATIONAL FREQUENCIES ----------------------- ... ```

## [SyntaxPattern] !PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 @ 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
!PBE DEF2-TZVP OPT FREQ DELTASCF UHF %SCF ALPHACONF 0,1 END * XYZ 0 1 C 0.000000 0.000000 -0.602985 O 0.000000 0.000000 0.605394 H 0.000000 0.934673 -1.182175 H 0.000000 -0.934673 -1.182175 *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- environmentvariable:78ff2ba93196ee8e
- section:cc5f443adbe114fb
- param:d74eea4899a61f9f
- command:0306168f758ff1ac
- pattern:862bd2ced20ad183
- pattern:333b1dbbf98758f1
- pattern:64cd49ad37a2ea35: !PBE DEF2-TZVP OPT FREQ DELTASCF UHF | SyntaxPattern | 5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0
- pattern:a77daf3fc8283a9e: orca_mapspc <input-file> ir -w25 | SyntaxPattern | 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.1 IR Spectra / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ir, ccsd, d2o
- matched: ir, ccsd
- missing: d2o
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:d74eea4899a61f9f: ir
- environmentvariable:78ff2ba93196ee8e: CCSD
- pattern:862bd2ced20ad183: ----------------------- VIBRATIONAL FREQUENCIES -----------------------
- section:cc5f443adbe114fb: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:78ff2ba93196ee8e"
    },
    {
      "uid": "section:cc5f443adbe114fb"
    },
    {
      "uid": "param:d74eea4899a61f9f"
    },
    {
      "uid": "command:0306168f758ff1ac"
    },
    {
      "uid": "pattern:862bd2ced20ad183"
    },
    {
      "uid": "pattern:333b1dbbf98758f1"
    },
    {
      "uid": "pattern:64cd49ad37a2ea35",
      "name": "!PBE DEF2-TZVP OPT FREQ DELTASCF UHF",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:a77daf3fc8283a9e",
      "name": "orca_mapspc <input-file> ir -w25",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.1 IR Spectra / ORCA_manual_6_1_0"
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
      "ir",
      "ccsd",
      "d2o"
    ],
    "matched": [
      "ir",
      "ccsd"
    ],
    "missing": [
      "d2o"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "param:d74eea4899a61f9f",
      "name": "ir",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.1 IR Spectra / ORCA_manual_6_1_0",
      "matched_literals": [
        "ir"
      ]
    },
    {
      "uid": "environmentvariable:78ff2ba93196ee8e",
      "name": "CCSD",
      "kind": "EnvironmentVariable",
      "source": "10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccsd"
      ]
    },
    {
      "uid": "pattern:862bd2ced20ad183",
      "name": "----------------------- VIBRATIONAL FREQUENCIES -----------------------",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:cc5f443adbe114fb",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.36 DeltaSCF / 5.36.3 Input and examples / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_113943_86f05d5d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_113943_86f05d5d/answer.md
Question: How to specify isotope masses for a specific atom in an xyz geometry block for frequency calculations
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify isotope masses for a specific atom in an xyz geometry block for frequency calculations

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxParameter] Geometry @ 9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0
{
"Geometry": {
"Coordinates": {

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] geometry Index @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
NewGeom = ( Remove\_atom, atomIndex, "filename", stepIndex, [geometry Index]);  
where:  
... *geometry Index* In case there are more than one geometries in the corresponding property file we can choose one. If no number is given but default the program will use the last one.

## [SyntaxBlock] [COORDS] ... [END] @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0
Missing geometry:  
You must have a [COORDS] ... [END] block in your input

## [SyntaxPattern] Error: Input geometry does not match current geometry @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
the error encountered is:  
Error: Input geometry does not match current geometry

## [SyntaxPattern] NewGeom = ( Remove_atom, atomIndex, "filename", stepIndex, [geometry Index]); @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**  
NewGeom = ( Remove\_atom, atomIndex, "filename", stepIndex, [geometry Index]);

## [SyntaxPattern] NewGeom = ( Remove_Element, atomic number, "filename", stepIndex, [geometry Index]); @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:** NewGeom = ( Remove\_Element, atomic number, "filename", stepIndex, [geometry Index]);

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- param:ed7daeb157cd9b31
- param:b5a5a7292bc8cc5f
- block:9bc2ef509436fda8
- pattern:467a0103ed09bb1f
- pattern:58461c045f1545fc
- pattern:9aad29d10a31b8cb
- option:7f021a1415b86f2d: end | SyntaxOption | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- param:58575605ff6a6b35: Geometries | SyntaxParameter | 9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: geometry
- matched: geometry
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- param:ed7daeb157cd9b31: Geometry

### Related alternatives

- param:b5a5a7292bc8cc5f: geometry Index
- block:9bc2ef509436fda8: [COORDS] ... [END]
- pattern:467a0103ed09bb1f: Error: Input geometry does not match current geometry
- pattern:58461c045f1545fc: NewGeom = ( Remove_atom, atomIndex, "filename", stepIndex, [geometry Index]);

Sources:
{
  "citations": [
    {
      "uid": "param:ed7daeb157cd9b31"
    },
    {
      "uid": "param:b5a5a7292bc8cc5f"
    },
    {
      "uid": "block:9bc2ef509436fda8"
    },
    {
      "uid": "pattern:467a0103ed09bb1f"
    },
    {
      "uid": "pattern:58461c045f1545fc"
    },
    {
      "uid": "pattern:9aad29d10a31b8cb"
    },
    {
      "uid": "option:7f021a1415b86f2d",
      "name": "end",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:58575605ff6a6b35",
      "name": "Geometries",
      "kind": "SyntaxParameter",
      "source": "9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0"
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
      "geometry"
    ],
    "matched": [
      "geometry"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "param:ed7daeb157cd9b31",
      "name": "Geometry",
      "kind": "SyntaxParameter",
      "source": "9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0",
      "matched_literals": [
        "geometry"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "param:b5a5a7292bc8cc5f",
      "name": "geometry Index",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:9bc2ef509436fda8",
      "name": "[COORDS] ... [END]",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.4 Incorrect Input File Syntax / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:467a0103ed09bb1f",
      "name": "Error: Input geometry does not match current geometry",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:58461c045f1545fc",
      "name": "NewGeom = ( Remove_atom, atomIndex, \"filename\", stepIndex, [geometry Index]);",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_114016_7cd27ebe/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_20260910_193910_9b09c52d/artifacts/evidence/kg_queries/20260910_114016_7cd27ebe/answer.md
Question: isotope mass specification "M" keyword in coordinate line for frequency calculation mass
Answer excerpt:
# ORCA manual KG answer

## Question

isotope mass specification "M" keyword in coordinate line for frequency calculation mass

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] *xyz coordinate block @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
```\n*xyz 0 1\nO ...\n*\n```

## [SyntaxPattern] CreateBSSE call syntax @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**
*myGeom.CreateBSSE(filename=myFilename);*

## [SyntaxParameter] M= @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
O ... M=16.999131

## [SyntaxPattern] O -0.00000000 -0.00000000 1.13863731 M=16.999131 @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
O -0.00000000 -0.00000000 1.13863731 M=16.999131

## [SyntaxPattern] C -0.00000000 -0.00000000 -1.14131773 M=12.0 @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
C -0.00000000 -0.00000000 -1.14131773 M=12.0

## [SyntaxBlock] *XYZ 0 1 @ 1 Quickstart Guide / 1.4 Running ORCA / 1.4.1 A simple example / ORCA_manual_6_1_0
An example, using Hartee-Fock theory and a def2-SVP basis set for the neutral, singlet dihydrogen molecule looks like this:

``` 
! HF DEF2-SVP
*XYZ 0 1
H 0 0 0
H 0.74 0 0
*
```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- pattern:0ae5c6d3ff85f671
- pattern:901c6f9c671f845b
- param:73f54e93c7697bd0
- pattern:6a43104de5966c68
- pattern:5afc10ae97b03763
- block:4a44f654f9e726ad
- option:285aa69fd1f6a194: myFilename | SyntaxOption | 8 Workflows and Automatization / 8.4 Compound Examples / 8.4.9 BSSE Optimization / ORCA_manual_6_1_0
- option:435ed7e9f07f740a: Filename | SyntaxOption | 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.4 Input Format / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:0ae5c6d3ff85f671"
    },
    {
      "uid": "pattern:901c6f9c671f845b"
    },
    {
      "uid": "param:73f54e93c7697bd0"
    },
    {
      "uid": "pattern:6a43104de5966c68"
    },
    {
      "uid": "pattern:5afc10ae97b03763"
    },
    {
      "uid": "block:4a44f654f9e726ad"
    },
    {
      "uid": "option:285aa69fd1f6a194",
      "name": "myFilename",
      "kind": "SyntaxOption",
      "source": "8 Workflows and Automatization / 8.4 Compound Examples / 8.4.9 BSSE Optimization / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:435ed7e9f07f740a",
      "name": "Filename",
      "kind": "SyntaxOption",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.4 Input Format / ORCA_manual_6_1_0"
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
  }
}

