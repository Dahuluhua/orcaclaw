## output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134826_88b12665/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134826_88b12665/answer.md
Question: CCSD analytic frequencies and numerical frequencies in ORCA: syntax to compute vibrational frequencies at CCSD level with cc-pVDZ basis
Answer excerpt:
# ORCA manual KG answer

## Question

CCSD analytic frequencies and numerical frequencies in ORCA: syntax to compute vibrational frequencies at CCSD level with cc-pVDZ basis

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ccsd. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Apply perturbative solvent correction to IH-FSMR-CCSD excited states: Solvent effects can be approximated by a simple perturbative correction to the IH-FSMR-CCSD via ... The CPCM correction directly enters the H (1,1) I, the modified Hatree-Fock orbitals.
- [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD: ! aug-cc-pVDZ IH-FSMR-CCSD
- [TemplateVariable] IH-FSMR-CCSD: All the keywords controlling the IH-FSMR-CCSD are similar to STEOM-CCSD... No UHF variant of IH-FSMR-CCSD is currently available.
- [SyntaxCommand] !CPCM(water): !CPCM(water)
- [TemplateVariable] DTol: “DTol 1e-5” in the %mdci block.
- [SyntaxPattern] State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV): State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV)
- [SyntaxPattern] Contributions of the 'fast' term to the solvent shift: Contributions of the 'fast' term to the solvent shift
- [SyntaxPattern] CPCM MODEL: CPCM MODEL

## [SyntaxParameter] cc-pVDZ @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.9 Cluster in molecules (CIM) / ORCA_manual_6_1_0
! RI-MP2 cc-pVDZ cc-pVDZ/C CIM

## [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD @ 5 Spectro
...CONTENT_TRUNCATED...
tion Correction / ORCA_manual_6_1_0
! aug-cc-pVDZ IH-FSMR-CCSD

## [SyntaxCommand] ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO @ 5 Spectroscopy and Properties / 5.38 Local Energy Decomposition / 5.38.2 Example_ LED analysis of intermolecular interactions / ORCA_manual_6_1_0
``` ! dlpno-ccsd(t) cc-pvdz cc-pvdz/c cc-pvtz/jk rijk verytightscf TightPNO

## [SyntaxCommand] ! cc-pVDZ VeryTightSCF @ 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.8 Excited States / ORCA_manual_6_1_0
! cc-pVDZ VeryTightSCF

## [SyntaxPattern] IH-FSMR-CCSD keyword set inheritance @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.1 General Description / ORCA_manual_6_1_0
All the keywords controlling the IH-FSMR-CCSD are similar to STEOM-CCSD as described in *Excited States via STEOM-CCSD*.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:1b712c853a293802
- param:378c34e5f395706d
- command:230d88a7085028e6
- command:4e3d547c1d539e3c
- command:896957be818a56c2
- pattern:93e62baf0c442a08
- command:ac6c5250303fafc7: IH-FSMR-CCSD | SyntaxCommand | 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.6 Excited States with IH-FSMR-CCSD / ORCA_manual_6_1_0
- usecase:b885dffc3ad38ac8: CN radical excited states | UseCase | 3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.8 Excited States / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ccsd, ccpvdz
- matched: ccpvdz
- missing: ccsd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- param:378c34e5f395706d: cc-pVDZ
- command:230d88a7085028e6: ! aug-cc-pVDZ IH-FSMR-CCSD
- command:896957be818a56c2: ! cc-pVDZ VeryTightSCF
- section:1b712c853a293802: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:1b712c853a293802"
    },
    {
      "uid": "param:378c34e5f395706d"
    },
    {
      "uid": "command:230d88a7085028e6"
    },
    {
      "uid": "command:4e3d547c1d539e3c"
    },
    {
      "uid": "command:896957be818a56c2"
    },
    {
      "uid": "pattern:93e62baf0c442a08"
    },
    {
      "uid": "command:ac6c5250303fafc7",
      "name": "IH-FSMR-CCSD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.6 Excited States with IH-FSMR-CCSD / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:b885dffc3ad38ac8",
      "name": "CN radical excited states",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.8 Excited States / ORCA_manual_6_1_0"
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
      "ccsd",
      "ccpvdz"
    ],
    "matched": [
      "ccpvdz"
    ],
    "missing": [
      "ccsd"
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
      "uid": "command:230d88a7085028e6",
      "name": "! aug-cc-pVDZ IH-FSMR-CCSD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:896957be818a56c2",
      "name": "! cc-pVDZ VeryTightSCF",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.15 Approximate Full CI Calculations in Subspace_ ICE-CI / 3.15.8 Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1b712c853a293802",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134834_1d8aa909/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134834_1d8aa909/answer.md
Question: Does ORCA support CCSD vibrational frequency calculations? What keyword computes frequencies (NumFreq, Freq) and is a numerical gradient available for CCSD?
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA support CCSD vibrational frequency calculations? What keyword computes frequencies (NumFreq, Freq) and is a numerical gradient available for CCSD?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- ORCA 4.0, includes a full set of the open-shell CCSD equations and is designed as a natural extension to the RHF-DLPNO-CCSD.
- Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.
- Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is considered in open-shell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false end

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] AUTOCI-CCSD @ 3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0
AUTOCI-CCSD

## [Conceptual context] CCSD @ 10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0
CCSD

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization
...CONTENT_TRUNCATED...
s using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0
! AUTOCI-CCSD NumFreq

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

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:805a2b7f963be478
- concept:df91918d7629f8ca
- usecase:ce7c7c3092ce4305
- concept:3ac7150de5712660
- environmentvariable:78ff2ba93196ee8e
- section:77734d9396e8ae28
- command:9ff7b1a7a67e18fb
- pattern:cc3edf606feb3cf2

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- ORCA 4.0, includes a full set of the open-shell CCSD equations and is designed as a natural extension to the RHF-DLPNO-CCSD.
- Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.
- Since ORCA 4.2, an additional term, called "4th-order doubles-triples correction" is considered in open-shell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false end

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: ccsd, numfreq
- matched: numfreq, ccsd
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- environmentvariable:78ff2ba93196ee8e: CCSD
- pattern:cc3edf606feb3cf2: ! AUTOCI-CCSD NumFreq
- section:77734d9396e8ae28: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:805a2b7f963be478"
    },
    {
      "uid": "concept:df91918d7629f8ca"
    },
    {
      "uid": "usecase:ce7c7c3092ce4305"
    },
    {
      "uid": "concept:3ac7150de5712660"
    },
    {
      "uid": "environmentvariable:78ff2ba93196ee8e"
    },
    {
      "uid": "section:77734d9396e8ae28"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "pattern:cc3edf606feb3cf2"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:805a2b7f963be478",
      "statement": "ORCA 4.0, includes a full set of the open-shell CCSD equations and is designed as a natural extension to the RHF-DLPNO-CCSD.",
      "name": "open-shell CCSD equations",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "version_note",
          "value": "ORCA 4.0"
        }
      ]
    },
    {
      "uid": "concept:df91918d7629f8ca",
      "statement": "Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as well.",
      "name": "open-shell DLPNO-CCSD(T)",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.11 Coup
...CONTENT_TRUNCATED...
"numfreq"
    ],
    "matched": [
      "numfreq",
      "ccsd"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "environmentvariable:78ff2ba93196ee8e",
      "name": "CCSD",
      "kind": "EnvironmentVariable",
      "source": "10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0",
      "matched_literals": [
        "ccsd"
      ]
    },
    {
      "uid": "pattern:cc3edf606feb3cf2",
      "name": "! AUTOCI-CCSD NumFreq",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.12 Correlated Methods using Automatic Code Generation (AU-TOCI) / 3.12.3 Analytic Nuclear Gradients with AUTOCI / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:77734d9396e8ae28",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134907_1759a3da/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134907_1759a3da/answer.md
Question: CCSD numerical frequencies: keyword combination ! CCSD NumFreq with %freq block, and how to set numerical frequency step and increment
Answer excerpt:
# ORCA manual KG answer

## Question

CCSD numerical frequencies: keyword combination ! CCSD NumFreq with %freq block, and how to set numerical frequency step and increment

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: ccsd. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
FREQ

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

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

## [TemplateVariable] Run type NumFreq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0
! STO-3G NumFreq

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxPattern] ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905 @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.7 Animation of Vibrational Modes / ORCA_manual_6_1_0
TABLE[calculation on H2CO:] :: ! OPT FREQ RHF STO-3G ; *xyz 0 1 ; C | 0.000000 | 0.000000 | -0.533905

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- environmentvariable:b0038f6cab2d16eb
- command:9ff7b1a7a67e18fb
- pattern:b97d3c84a163fa70
- templatevar:e4e103cde3b327db
- command:3092f000a0c8ab5f
- pattern:a2daa09f2efbd213
- option:e5c7a26aad23cd8d: %pointcharges | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
- option:01b24f0786ddc119: %LJCoefficients | SyntaxOption | 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: ccsd, numfreq, freq
- matched: numfreq, freq
- missing: ccsd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:9ff7b1a7a67e18fb: ! NumFreq
- environmentvariable:b0038f6cab2d16eb: FREQ
- pattern:b97d3c84a163fa70: PHVA input example
- command:3092f000a0c8ab5f: !BP86 Freq

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:b0038f6cab2d16eb"
    },
    {
      "uid": "command:9ff7b1a7a67e18fb"
    },
    {
      "uid": "pattern:b97d3c84a163fa70"
    },
    {
      "uid": "templatevar:e4e103cde3b327db"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "pattern:a2daa09f2efbd213"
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
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "ccsd",
      "numfreq",
      "freq"
    ],
    "matched": [
      "numfreq",
      "freq"
    ],
    "missing": [
      "ccsd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "environmentvariable:b0038f6cab2d16eb",
      "name": "FREQ",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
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


## output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134919_f8c1e286/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134919_f8c1e286/answer.md
Question: ORCA isotopic substitution for vibrational frequency: how to specify isotope masses or compute frequencies with deuterium masses (mass dependencies for NumFreq)
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA isotopic substitution for vibrational frequency: how to specify isotope masses or compute frequencies with deuterium masses (mass dependencies for NumFreq)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [SyntaxCommand] ! NumFreq @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
! NumFreq

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run NumFreq after QM/MM optimization: PHVA after a QM/MM optimization ... ! NumFreq ... %freq PARTIAL_Hess {0 1 2}
- [SyntaxOption] %LJCoefficients: %LJCoefficients "temp.LJ" # file with the Lennard Jones coefficients for dispersion interaction obtained from last QM/MM run
- [SyntaxOption] %pointcharges: %pointcharges "temp.pc" # file with the point charges for electrostatic interaction obtained from last QM/MM run
- [SyntaxOption] PARTIAL_Hess: PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make the boundary to the MM-system
- [SyntaxCommand] ! NumFreq: ! NumFreq
- [SyntaxPattern] PHVA input example: ! NumFreq
%LJCoefficients "temp.LJ" # file with the Lennard Jones
coefficients for dispersion interaction
obtained from last QM/MM run
%pointcharges "temp.pc" # file with the point charges for
electrostatic interaction
obtained from last QM/MM run

%freq
PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make
th
...CONTENT_TRUNCATED...
/MM run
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

## [SyntaxPattern] !Fast-NEB-TS NumFreq @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.3 Subtractive QM_QM2 Method (ONIOM2) / ORCA_manual_6_1_0
```\n!QM/XTB BP86 def2-TZVP def2/J\n!Fast-NEB-TS NumFreq\n!pal8\n%qmmm\n```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 6
- item_count: 8
- evidence_path_count: 4
- section_group_count: 3

## Citations

- command:9ff7b1a7a67e18fb
- section:77734d9396e8ae28
- pattern:b97d3c84a163fa70
- templatevar:e4e103cde3b327db
- pattern:df12672cf0eed57b
- pattern:483cb7343f93fb24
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
      "uid": "pattern:483cb7343f93fb24"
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
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "command:9ff7b1a7a67e18fb",
      "name": "! NumFreq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.3 Transition State Searches / 4.3.5 Partial Hessian Vibrational Analysis / ORCA_manual_6_1_0",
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


## output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134928_8c232727/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_h2o_d2o_20260910_214809_8edf867b/artifacts/evidence/kg_queries/20260910_134928_8c232727/answer.md
Question: How to specify non-default atomic isotope masses in ORCA geometry block for frequency calculations (the Mass keyword after atom coordinates)
Answer excerpt:
# ORCA manual KG answer

## Question

How to specify non-default atomic isotope masses in ORCA geometry block for frequency calculations (the Mass keyword after atom coordinates)

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] geometry @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
geometry

## [Conceptual context] MASS @ 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0
MASS

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] This often happens if there is a significant mismatch in the geometry—like when atoms have be...: This often happens if there is a significant mismatch in the geometry—like when atoms have be...
- [SyntaxCommand] !NoAutoStart: If there is an issue with restarting a file, you can always try to run the job from scratch by adding !NoAutoStart to the input file
- [SyntaxParameter] basename: by deleting all other files with the same basename as the input file before rerunning
- [SyntaxPattern] Error: Input geometry does not match current geometry: the error encountered is:  
Error: Input geometry does not match current geometry
- [SyntaxParameter] old orbitals:
...CONTENT_TRUNCATED...
f needed
- [SyntaxParameter] input file: make a significant change to your input file and try to rerun it
- [SyntaxParameter] new basis set: projection of the old orbitals onto the new basis set if needed
- [SyntaxParameter] old ORCA outputs: without deleting the old ORCA outputs

## [SyntaxParameter] 12.0 @ 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
C -0.00000000 -0.00000000 -1.14131773 M=12.0

## [SyntaxPattern] Error: Input geometry does not match current geometry @ 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0
the error encountered is:  
Error: Input geometry does not match current geometry

## [SyntaxParameter] Geometry @ 9 Utilities and Visualization / 9.4 Property File / 9.4.2 JSON Format / ORCA_manual_6_1_0
{
"Geometry": {
"Coordinates": {

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:ed7daeb157cd9b31
- environmentvariable:d90ccffa01275a7a
- section:b75efc0eebd82551
- param:195863009ffa903e
- pattern:467a0103ed09bb1f
- param:ed7daeb157cd9b31
- pattern:5afc10ae97b03763: C -0.00000000 -0.00000000 -1.14131773 M=12.0 | SyntaxPattern | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0
- concept:f69c72ca9c676e7a: 4.1 Geometry Optimizations | Concept | 4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.11 Optimization FAQs / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: geometry, mass
- matched: geometry, mass
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:ed7daeb157cd9b31: geometry
- environmentvariable:d90ccffa01275a7a: MASS
- param:195863009ffa903e: 12.0
- pattern:467a0103ed09bb1f: Error: Input geometry does not match current geometry

Sources:
{
  "citations": [
    {
      "uid": "concept:ed7daeb157cd9b31"
    },
    {
      "uid": "environmentvariable:d90ccffa01275a7a"
    },
    {
      "uid": "section:b75efc0eebd82551"
    },
    {
      "uid": "param:195863009ffa903e"
    },
    {
      "uid": "pattern:467a0103ed09bb1f"
    },
    {
      "uid": "param:ed7daeb157cd9b31"
    },
    {
      "uid": "pattern:5afc10ae97b03763",
      "name": "C -0.00000000 -0.00000000 -1.14131773 M=12.0",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:f69c72ca9c676e7a",
      "name": "4.1 Geometry Optimizations",
      "kind": "Concept",
      "source": "4 Structure and Reactivity / 4.1 Geometry Optimizations / 4.1.11 Optimization FAQs / ORCA_manual_6_1_0"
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
      "geometry",
      "mass"
    ],
    "matched": [
      "geometry",
      "mass"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:ed7daeb157cd9b31",
      "name": "geometry",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0",
      "matched_literals": [
        "geometry"
      ]
    },
    {
      "uid": "environmentvariable:d90ccffa01275a7a",
      "name": "MASS",
      "kind": "EnvironmentVariable",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.8 Example_ Symmetry / ORCA_manual_6_1_0",
      "matched_literals": [
        "mass"
      ]
    },
    {
      "uid": "param:195863009ffa903e",
      "name": "12.0",
      "kind": "SyntaxParameter",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:467a0103ed09bb1f",
      "name": "Error: Input geometry does not match current geometry",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.12 Trouble Restarting Input File / ORCA_manual_6_1_0"
    }
  ]
}

