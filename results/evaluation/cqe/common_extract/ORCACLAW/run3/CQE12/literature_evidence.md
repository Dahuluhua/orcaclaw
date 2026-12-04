## output/candidate_run_formaldehyde_20260910_233810_76707796/artifacts/evidence/kg_queries/20260910_153833_c5bef1ac/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260910_233810_76707796/artifacts/evidence/kg_queries/20260910_153833_c5bef1ac/answer.md
Question: How to perform excited-state geometry optimization (S1) and compute emission/fluorescence oscillator strength with TDDFT, and how to calculate radiative fluorescence rate from oscillator strength?
Answer excerpt:
# ORCA manual KG answer

## Question

How to perform excited-state geometry optimization (S1) and compute emission/fluorescence oscillator strength with TDDFT, and how to calculate radiative fluorescence rate from oscillator strength?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] if (s1="alpha") then ... EndIf @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
if (s1="alpha") then ... EndIf

## [SyntaxPattern] %CIS/TDDFT option @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
When using the %CIS/TDDFT option, you can control the SROOT and TROOT flags ... and the TROOTSSL flag

## [SyntaxPattern] %tddft / FIRKEEPFIRSTREF TRUE @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
FIRKEEPFIRSTREF TRUE # default false
end

## [SyntaxPattern] %TDDFT / NROOTS 5 / IROOT 3 / END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
%TDDFT
NROOTS 5
IROOT 3
END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- param:8ddf878039b70767
- block:7c287728bad99d4d
- pattern:5a4f9e67fce0bd79
- pattern:089529e688422748
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- param:323772ecddbe4f73: "alpha" | SyntaxParameter | 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
- pattern:8869bb7b29e1f83d: if (s1=s2) then ... EndIf | SyntaxPattern | 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: s1, tddft
- matched: tddft, s1
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- param:8ddf878039b70767: s1
- pattern:5a4f9e67fce0bd79: if (s1="alpha") then ... EndIf
- pattern:089529e688422748: %CIS/TDDFT option

Sources:
{
  "citations": [
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:5a4f9e67fce0bd79"
    },
    {
      "uid": "pattern:089529e688422748"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "param:323772ecddbe4f73",
      "name": "\"alpha\"",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:8869bb7b29e1f83d",
      "name": "if (s1=s2) then ... EndIf",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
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
      "s1",
      "tddft"
    ],
    "matched": [
      "tddft",
      "s1"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "param:8ddf878039b70767",
      "name": "s1",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0",
      "matched_literals": [
        "s1"
      ]
    },
    {
      "uid": "pattern:5a4f9e67fce0bd79",
      "name": "if (s1=\"alpha\") then ... EndIf",
      "kind": "SyntaxPattern",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:089529e688422748",
      "name": "%CIS/TDDFT option",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260910_233810_76707796/artifacts/evidence/kg_queries/20260910_153921_a709c66a/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260910_233810_76707796/artifacts/evidence/kg_queries/20260910_153921_a709c66a/answer.md
Question: Analytic gradients for TDDFT excited state geometry optimization with the ESD(Excited State) / gradient options, and how to set CAM-B3LYP functional name in ORCA input.
Answer excerpt:
# ORCA manual KG answer

## Question

Analytic gradients for TDDFT excited state geometry optimization with the ESD(Excited State) / gradient options, and how to set CAM-B3LYP functional name in ORCA input.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: gradient. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TDDFT excited-state setup @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0
%TDDFT NROOTS 10 ... IROOT 1 IMULT 1 ... IROOT 1 IMULT 3 SOCGRAD TRUE TRIPLETS TRUE

## [Conceptual context] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) %TDDFT NROOTS 5 IROOT 1 END %ESD GSHESSIAN "BEN.hess" DOHT TRUE HESSFLAG AHAS END * XYZFILE 0 1 BEN.xyz @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
```\n!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)\n%TDDFT\nNROOTS 5\nIROOT 1\nEND\n%ESD\nGSHESSIAN "BEN.hess"\nDOHT TRUE\nHESSFLAG AHAS\nEND\n* XYZFILE 0 1 BEN.xyz\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] sTD-DFT PTLimit/PThresh example @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0
! cam-b3lyp def2-SVP tightscf smallprint printgap nopop
%tddft
Mode sTDDFT
Ethresh 10.0
PThresh 1e-4
PTLimit 30
end
*xyz 0 1

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## [Concept] CAM-B3LYP @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [SyntaxPattern] ! cam-b3lyp def2-SVP tightscf smallprint printgap nopop %tddft Mode sTDDFT Ethresh 10.0 PThresh 1e-4 PTLimit 30 end *xyz 0 1 @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0
``` ! cam-b3lyp def2-SVP tightscf smallprint printgap nopop %tddft Mode sTDDFT Ethresh 10.0 PThresh 1e-4 PTLimit 30 end *xyz 0 1 ... ```

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:0c8652a0fbcb5235
- pattern:93202046a93cd86f
- pattern:c4e48c4161061f9b
- block:57cccb979d8ca57e
- concept:3889bd78462bd7dd
- pattern:5661cec0a65bf14a
- command:c2684397bfa8e5d8: !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) | SyntaxCommand | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
- option:40ae663d346fb5c0: CPF/CPFLUOR | SyntaxOption | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, esd, camb3lyp, gradient
- matched: camb3lyp, esd, tddft
- missing: gradient
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- concept:3889bd78462bd7dd: CAM-B3LYP
- concept:0c8652a0fbcb5235: TDDFT excited-state setup
- pattern:c4e48c4161061f9b: sTD-DFT PTLimit/PThresh example

Sources:
{
  "citations": [
    {
      "uid": "concept:0c8652a0fbcb5235"
    },
    {
      "uid": "pattern:93202046a93cd86f"
    },
    {
      "uid": "pattern:c4e48c4161061f9b"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "concept:3889bd78462bd7dd"
    },
    {
      "uid": "pattern:5661cec0a65bf14a"
    },
    {
      "uid": "command:c2684397bfa8e5d8",
      "name": "!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:40ae663d346fb5c0",
      "name": "CPF/CPFLUOR",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0"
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
      "tddft",
      "esd",
      "camb3lyp",
      "gradient"
    ],
    "matched": [
      "camb3lyp",
      "esd",
      "tddft"
    ],
    "missing": [
      "gradient"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:57cccb979d8ca57e",
      "name": "%ESD",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0",
      "matched_literals": [
        "esd"
      ]
    },
    {
      "uid": "concept:3889bd78462bd7dd",
      "name": "CAM-B3LYP",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0",
      "matched_literals": [
        "camb3lyp"
      ]
    },
    {
      "uid": "concept:0c8652a0fbcb5235",
      "name": "TDDFT excited-state setup",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "pattern:c4e48c4161061f9b",
      "name": "sTD-DFT PTLimit/PThresh example",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.8 Simplified TDA and TD-DFT / ORCA_manual_6_1_0"
    }
  ]
}

