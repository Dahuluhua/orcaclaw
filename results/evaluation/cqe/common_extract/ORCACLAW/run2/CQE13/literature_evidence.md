## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_133951_f26e8b9e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_133951_f26e8b9e/answer.md
Question: How to compute NMR chemical shifts (1H and 19F) with ORCA using HF method and aug-cc-pVTZ basis set? What keywords for NMR shielding tensors, and how are chemical shifts referenced (TMS, CCl3F)?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute NMR chemical shifts (1H and 19F) with ORCA using HF method and aug-cc-pVTZ basis set? What keywords for NMR shielding tensors, and how are chemical shifts referenced (TMS, CCl3F)?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: nmr, 1h, 19f, hf, augccpvtz. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] O2 dimer size-consistency test: To illustrate this, let us consider the O2—O2 dimer where the O2 molecules are separated by a large distance... Table 3.55: Test for size consistency in MR-EOM-CC... The results were obtained in an aug-cc-pVTZ basis using minimal active spaces.
- [SyntaxCommand] !MR-EOM AUG-CC-PVTZ EXTREMESCF: ``` !MR-EOM AUG-CC-PVTZ EXTREMESCF
- [SyntaxParameter] 300: MaxIter 300
- [SyntaxParameter] 1e-13: etol 1e-13
- [TemplateVariable] nroots_singlet_triplet_quintet: we must ask for 10 singlets, 7 triplets and 1 quintet
- [TemplateVariable] cas_active_space: `refs cas(2,2) end` ... `refs cas(4,4) end`
- [TemplateVariable] geometry_charge_multiplicity: `* xyz 0 3` ... `* xyz 0 5`
- [SyntaxPattern] refs cas(2,2) end: refs cas(2,2) end

## [SyntaxCommand] MR-EOM-Td @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
Table 3.54: Details o
...CONTENT_TRUNCATED...
s with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0
``` !MR-EOM AUG-CC-PVTZ EXTREMESCF

## [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
! aug-cc-pVDZ IH-FSMR-CCSD

## [SyntaxBlock] %mrci @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
%mrci tsel 1e-10 tpre 1e-10 end

## [SyntaxBlock] %mdci @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.15 _Strange_ Results for Energies and Properties / ORCA_manual_6_1_0
the newer S-diagnostic, which can be requested by %mdci DoSDiagnostic true end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- section:69ab98a00af88b6a
- command:94cf583eabc0a15e
- command:0c9c2e89c604f5d2
- command:230d88a7085028e6
- block:3f2c2033f26213ae
- block:bc3cf07a8708c638
- block:9f6a9d7dc5557e60: %casscf | SyntaxBlock | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0
- workflow:5b8c6d83b0fb0cb3: Add citype mrcepa_0 to %mrci | WorkflowStep | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: nmr, 1h, 19f, hf, augccpvtz
- matched: none
- missing: nmr, 1h, 19f, hf, augccpvtz
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:94cf583eabc0a15e: MR-EOM-Td
- command:0c9c2e89c604f5d2: !MR-EOM AUG-CC-PVTZ EXTREMESCF
- section:69ab98a00af88b6a: Same-section syntax evidence
- block:3f2c2033f26213ae: %mrci

Sources:
{
  "citations": [
    {
      "uid": "section:69ab98a00af88b6a"
    },
    {
      "uid": "command:94cf583eabc0a15e"
    },
    {
      "uid": "command:0c9c2e89c604f5d2"
    },
    {
      "uid": "command:230d88a7085028e6"
    },
    {
      "uid": "block:3f2c2033f26213ae"
    },
    {
      "uid": "block:bc3cf07a8708c638"
    },
    {
      "uid": "block:9f6a9d7dc5557e60",
      "name": "%casscf",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    },
    {
      "uid": "workflow:5b8c6d83b0fb0cb3",
      "name": "Add citype mrcepa_0 to %mrci",
      "kind": "WorkflowStep",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nmr",
      "1h",
      "19f",
      "hf",
      "augccpvtz"
    ],
    "matched": [],
    "missing": [
      "nmr",
      "1h",
...CONTENT_TRUNCATED...
aph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:94cf583eabc0a15e",
      "name": "MR-EOM-Td",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:0c9c2e89c604f5d2",
      "name": "!MR-EOM AUG-CC-PVTZ EXTREMESCF",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:69ab98a00af88b6a",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.6 Nearly Size Consistent Results with MR-EOM-CC by Employing an MR-CEPA(0) Shift in the Final D / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:3f2c2033f26213ae",
      "name": "%mrci",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.4 Static versus Dynamic Correlation / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134000_96cee071/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134000_96cee071/answer.md
Question: ORCA NMR chemical shift keyword. What is the exact keyword to compute NMR shielding tensors and chemical shifts? Is it "NMR" simple keyword or %eprnmr block? How are TMS and CCl3F reference scales specified for 1H and 19F?
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA NMR chemical shift keyword. What is the exact keyword to compute NMR shielding tensors and chemical shifts? Is it "NMR" simple keyword or %eprnmr block? How are TMS and CCl3F reference scales specified for 1H and 19F?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ccl3f. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Reference standard molecule @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
a standard molecule for the type of nucleus of interest has to be chosen. In experiment, NMR chemical shifts are usually determined relative to a standard, for example either CH4 or TMS for proton shifts.

## [Conceptual context] eprnmr @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.7 Treatment of Tau in Meta-GGA Functionals / ORCA_manual_6_1_0
In ORCA the treatment of τ in GIAO-based calculations is chosed as follows %eprnmr ... end

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run a sequence of closely related ORCA jobs on the same molecule: The section says ORCA supports input files with multiple jobs to simplify series of closely related calculations on the same molecule, including different methods/basis sets, identical settings across molecules, geometry optimization followed by more accur
...CONTENT_TRUNCATED...
line: "%eprnmr gtensor 1 end"
- [TemplateVariable] EPR/NMR block setting: Both code blocks contain %eprnmr gtensor 1 end.
- [SyntaxCommand] ! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts: Code block line: "! BP86 DEF2-SVP SmallPrint ReadInts NoKeepInts"
- [SyntaxCommand] ! LSD DEF2-SVP TightSCF KeepInts: Code block line: "! LSD DEF2-SVP TightSCF KeepInts"

## [EnvironmentVariable] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

## [EnvironmentVariable] TMS @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0
TMS

## [SyntaxBlock] %eprnmr @ 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0
Code block line: "%eprnmr gtensor 1 end"

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:9c4a38b57fe7ab7a
- module:6c6f033906cd6478
- section:6df6572487b06af6
- environmentvariable:3acc04fb854f7a37
- environmentvariable:77ac309c0e78ae7e
- block:6d223b66c3dccfe4
- pattern:bd3bd8c722f427c8: %eprnmr block keyword table | SyntaxPattern | 5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / 5.24.3 Zero-Field Splitting / ORCA_manual_6_1_0
- pattern:9e7d4f6951f3b247: %eprnmr block | SyntaxPattern | 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, eprnmr, tms, ccl3f, 1h
- matched: tms, eprnmr, nmr, 1h
- missing: ccl3f
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:6d223b66c3dccfe4: %eprnmr
- environmentvariable:77ac309c0e78ae7e: TMS
- environmentvariable:3acc04fb854f7a37: NMR
- section:6df6572487b06af6: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:9c4a38b57fe7ab7a"
    },
    {
      "uid": "module:6c6f033906cd6478"
    },
    {
      "uid": "section:6df6572487b06af6"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "environmentvariable:77ac309c0e78ae7e"
    },
    {
      "uid": "block:6d223b66c3dccfe4"
    },
    {
      "uid": "pattern:bd3bd8c722f427c8",
      "name": "%eprnmr block keyword table",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.24 Electron Paramagnetic Resonance (EPR) Parameters / 5.24.3 Zero-Field Splitting / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:9e7d4f6951f3b247",
      "name": "%eprnmr block",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0"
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
      "nmr",
      "eprnmr",
      "tms",
      "ccl3f",
      "1h"
    ],
    "matched": [
      "tms",
      "eprnmr",
      "nmr",
      "1h"
    ],
    "missing": [
      "ccl3f"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0",
      "matched_literals": [
        "eprnmr"
      ]
    },
    {
      "uid": "environmentvariable:77ac309c0e78ae7e",
      "name": "TMS",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.1 NMR Chemical Shifts / ORCA_manual_6_1_0",
      "matched_literals": [
        "tms"
      ]
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "section:6df6572487b06af6",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134001_21f03b8b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134001_21f03b8b/answer.md
Question: NMR chemical shift calculation keyword "NMR" and shielding tensor in ORCA 6.0
Answer excerpt:
# ORCA manual KG answer

## Question

NMR chemical shift calculation keyword "NMR" and shielding tensor in ORCA 6.0

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: calculation. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Strictly speaking, only for IONIC-CRYSTAL-QMMM calculations with DLPNO methods (e.g.: Strictly speaking, only for IONIC-CRYSTAL-QMMM calculations with DLPNO methods (e.g.
- [SyntaxOption] EnforceTotalCharge: `EnforceTotalCharge true # enforce the total charge by shifting MM charges`
- [SyntaxOption] OuterPCLayers: `OuterPCLayers 0 # default 0, i.e. charge shifting for all MM atoms`
- [SyntaxOption] Charge_HFLayer: `Charge_HFLayer 10 # by default it is computed automatically based on the formal charges from the ORCAFF.prms file`
- [SyntaxOption] Scale_FormalCharge_ECPAtom: `Scale_FormalCharge_ECPAtom 1. # default is 1. Charges on cECPs are scaled by this factor`
- [SyntaxOption] ECPLayers: `ECPLayers 3 # Number of cECP layers around the QM region. Default is 3.`
- [SyntaxCommand] ! NMR: `! NMR`
- [SyntaxParameter] {29:35}: `HFLayerAtoms {29:35} end`

## [SyntaxCommand] !NMR @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.4 Visualizing shielding tensors using orca__plot / ORCA_manual_6_1_0
...generated by using the !keepdens keyword along with !NMR.

## [SyntaxOption] NMRShielding @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
NMRShielding 1 # for chosen nuclei - specified with the Nuclei keyword
2 # for all nuclei, equivalent to the 'NMR' simple input

## [SyntaxCommand] ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

## [SyntaxCommand] ! NMR @ 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
`! NMR`

## [SyntaxBlock] %qmmm @ 3 Model Chemistries / 3.24 Molecular Mechanics / 3.24.1 Combining the MM module with other ORCA Features / ORCA_manual_6_1_0
Active regions can alsobe defined for MM calculations. They have to be defined via the %qmmm block.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:ca076a8a7c815a00
- command:fa9a48a7eacf9a71
- option:4fd82e1e4943608b
- command:952964292ccd059c
- command:6038da487cdbd258
- block:1ed9b8a9f5d53404
- command:0830719175f84ae7: ! PBE pcSseg-2 def2/JK def2-svp/C | SyntaxCommand | 6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
- block:6d223b66c3dccfe4: %eprnmr | SyntaxBlock | 2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: nmr, calculation
- matched: nmr
- missing: calculation
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:6038da487cdbd258: ! NMR
- option:4fd82e1e4943608b: NMRShielding
- section:ca076a8a7c815a00: Same-section syntax evidence
- command:952964292ccd059c: ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

Sources:
{
  "citations": [
    {
      "uid": "section:ca076a8a7c815a00"
    },
    {
      "uid": "command:fa9a48a7eacf9a71"
    },
    {
      "uid": "option:4fd82e1e4943608b"
    },
    {
      "uid": "command:952964292ccd059c"
    },
    {
      "uid": "command:6038da487cdbd258"
    },
    {
      "uid": "block:1ed9b8a9f5d53404"
    },
    {
      "uid": "command:0830719175f84ae7",
      "name": "! PBE pcSseg-2 def2/JK def2-svp/C",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:6d223b66c3dccfe4",
      "name": "%eprnmr",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.1 General Structure of the Input File / 2.1.5 Jobs with Multiple Steps / ORCA_manual_6_1_0"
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
      "nmr",
      "calculation"
    ],
    "matched": [
      "nmr"
    ],
    "missing": [
      "calculation"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:6038da487cdbd258",
      "name": "! NMR",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "option:4fd82e1e4943608b",
      "name": "NMRShielding",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "section:ca076a8a7c815a00",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:952964292ccd059c",
      "name": "! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134129_5bb5efd4/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_fluorobenzene_and_pentafluorobenzene_20260910_213924_16beed3a/artifacts/evidence/kg_queries/20260910_134129_5bb5efd4/answer.md
Question: How is NMR shielding reported in ORCA output? What is the GIAO NMR shielding tensor section heading? Does ORCA print isotropic shielding constants and anisotropies in ppm for each nucleus? Does the NMR keyword use GIAO gauge-including atomic orbitals automatically?
Answer excerpt:
# ORCA manual KG answer

## Question

How is NMR shielding reported in ORCA output? What is the GIAO NMR shielding tensor section heading? Does ORCA print isotropic shielding constants and anisotropies in ppm for each nucleus? Does the NMR keyword use GIAO gauge-including atomic orbitals automatically?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] NMR shielding (GIAO) @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
TABLE[Response Property | Reference | Correlation | Orbital Response] :: ... ; NMR Shielding (GIAO) | RHF<br>RHF | CCSD<br>CCSD(T) | Unrelaxed / Relaxed<br>Unrelaxed / Relaxed ; UHF | CCSD | Unrelaxed / Relaxed ; UHF | CCSD(T) | Unrelaxed / Relaxed ... Note that for NMR shielding and EPR g-Tensor the fully analytic GIAO approach ... is the default

## [Conceptual context] NMR @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0
NMR

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute relaxed or unrelaxed AUTOCI response properties: For single-reference methods (CCSD and CCSD(T)), some response properties coul
...CONTENT_TRUNCATED...
ale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0
`! NMR`

## [EnvironmentVariable] GIAO @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
GIAO

## [SyntaxPattern] NMR Shielding (GIAO) @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0
TABLE[Response Property | Reference | Correlation | Orbital Response] :: ... ; NMR Shielding (GIAO) | RHF<br>RHF | CCSD<br>CCSD(T) | Unrelaxed / Relaxed<br>Unrelaxed / Relaxed ; UHF | CCSD | Unrelaxed / Relaxed

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:b4dfbb955cc66961
- environmentvariable:3acc04fb854f7a37
- section:b3e900677bcd5b07
- command:6038da487cdbd258
- environmentvariable:9e9deabf6b67216c
- pattern:b4dfbb955cc66961
- section:d84fd333de6ad396: 5 Spectroscopy and Properties / 5.22 Paramagnetic NMR Shielding Tensors / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.22 Paramagnetic NMR Shielding Tensors > ORCA_manual_6_1_0
- section:8b630b1a18f1c586: 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0 | Section | 5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.5 Nucleus-independent chemical shielding > ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: nmr, giao
- matched: nmr, giao
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:3acc04fb854f7a37: NMR
- environmentvariable:9e9deabf6b67216c: GIAO
- pattern:b4dfbb955cc66961: NMR Shielding (GIAO)
- command:6038da487cdbd258: ! NMR

Sources:
{
  "citations": [
    {
      "uid": "concept:b4dfbb955cc66961"
    },
    {
      "uid": "environmentvariable:3acc04fb854f7a37"
    },
    {
      "uid": "section:b3e900677bcd5b07"
    },
    {
      "uid": "command:6038da487cdbd258"
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c"
    },
    {
      "uid": "pattern:b4dfbb955cc66961"
    },
    {
      "uid": "section:d84fd333de6ad396",
      "name": "5 Spectroscopy and Properties / 5.22 Paramagnetic NMR Shielding Tensors / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.22 Paramagnetic NMR Shielding Tensors > ORCA_manual_6_1_0"
    },
    {
      "uid": "section:8b630b1a18f1c586",
      "name": "5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.5 Nucleus-independent chemical shielding / ORCA_manual_6_1_0",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties > 5.21 Nuclear Magnetic Resonance (NMR) Parameters > 5.21.5 Nucleus-independent chemical shielding > ORCA_manual_6_1_0"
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
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "nmr",
      "giao"
    ],
    "matched": [
      "nmr",
      "giao"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:3acc04fb854f7a37",
      "name": "NMR",
      "kind": "EnvironmentVariable",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.4 Matching Method and Property / ORCA_manual_6_1_0",
      "matched_literals": [
        "nmr"
      ]
    },
    {
      "uid": "environmentvariable:9e9deabf6b67216c",
      "name": "GIAO",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "giao"
      ]
    },
    {
      "uid": "pattern:b4dfbb955cc66961",
      "name": "NMR Shielding (GIAO)",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.4 AUTOCI Response Properties via Analytic Derivatives / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6038da487cdbd258",
      "name": "! NMR",
      "kind": "SyntaxCommand",
      "source": "6 Multiscale Simulations / 6.3 CRYSTAL-QMMM / 6.3.5 IONIC-CRYSTAL-QMMM / ORCA_manual_6_1_0"
    }
  ]
}

