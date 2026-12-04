## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_174730_3e320b3d/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_174730_3e320b3d/answer.md
Question: How to run a TDDFT geometry optimization of an excited state (TDA/CAM-B3LYP) and obtain vertical transition energies and oscillator strengths between S1 and S0?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a TDDFT geometry optimization of an excited state (TDA/CAM-B3LYP) and obtain vertical transition energies and oscillator strengths between S1 and S0?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s1, s0. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Use %tddft block @ 5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0
%tddft ... end

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxOption] Tda @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
Tda false

## [Concept] CAM-B3LYP @ 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

## [SyntaxPattern] %tddft / TDA false / end @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0
``` 
%tddft
TDA false
end
```

## [TemplateVariable] %tddft block @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0
%tddft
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

- workflow:02eed56643f8df92
- environmentvariable:272513685d04d18b
- option:272513685d04d18b
- concept:3889bd78462bd7dd
- pattern:f7b2a535d41678ea
- templatevar:d7eb4b799db07d9a
- command:e07d7a828c501bb8: ! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO | SyntaxCommand | 3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0
- block:7c287728bad99d4d: %TDDFT | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, tda, camb3lyp, s1, s0
- matched: camb3lyp, tda, tddft
- missing: s1, s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:272513685d04d18b: Tda
- concept:3889bd78462bd7dd: CAM-B3LYP
- workflow:02eed56643f8df92: Use %tddft block
- command:e07d7a828c501bb8: ! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO

Sources:
{
  "citations": [
    {
      "uid": "workflow:02eed56643f8df92"
    },
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "option:272513685d04d18b"
    },
    {
      "uid": "concept:3889bd78462bd7dd"
    },
    {
      "uid": "pattern:f7b2a535d41678ea"
    },
    {
      "uid": "templatevar:d7eb4b799db07d9a"
    },
    {
      "uid": "command:e07d7a828c501bb8",
      "name": "! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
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
      "tddft",
      "tda",
      "camb3lyp",
      "s1",
      "s0"
    ],
    "matched": [
      "camb3lyp",
      "tda",
      "tddft"
    ],
    "missing": [
      "s1",
      "s0"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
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
      "uid": "workflow:02eed56643f8df92",
      "name": "Use %tddft block",
      "kind": "WorkflowStep",
      "source": "5 Spectroscopy and Properties / 5.4 Excited States Calculations / 5.4.1 Excited States with RPA, CIS, TD-DFT and SF-TDA / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "command:e07d7a828c501bb8",
      "name": "! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.11 Coupled Cluster and CI Theories (MDCI) / 3.11.10 Local correlation (DLPNO) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_174731_406b389c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_174731_406b389c/answer.md
Question: Can ORCA print transition dipole moments and oscillator strengths for emission (S1 to S0) in a TDDFT calculation, and how are transition dipole moments reported?
Answer excerpt:
# ORCA manual KG answer

## Question

Can ORCA print transition dipole moments and oscillator strengths for emission (S1 to S0) in a TDDFT calculation, and how are transition dipole moments reported?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s0. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT: SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT
- [SyntaxOption] JROOT: JROOT 1
- [SyntaxOption] IROOTMULT: IROOTMULT TRIPLET would search in the triplet PES
- [SyntaxPattern] TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187: TABLE[ORCA Manual, Release 6.1] :: (continued from previous page) ; END ; * xyz 0 1 ; C | 0.595560237 | -0.010483480 | -0.000284187

## [SyntaxParameter] s1 @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
Variable s1 = "alpha"; ... if (s1=s2) ... if (s1="alpha") ...

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] SF @ 4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0
SF TRUE would search for the S0-S1 CI from a T1 reference, using SF-TD-DFT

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

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:df12d23db0203c04
- param:8ddf878039b70767
- block:7c287728bad99d4d
- option:60d31eb37595dd44
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- block:9ff618858ba4e8de: TRANSITION ENERGIES | SyntaxBlock | 3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.4 A Tutorial Type Example of a MR Calculation / ORCA_manual_6_1_0
- block:f71387f3576b1b01: * XYZ 0 1 | SyntaxBlock | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s1, s0, tddft
- matched: tddft, s1
- missing: s0
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- param:8ddf878039b70767: s1
- option:60d31eb37595dd44: SF
- section:df12d23db0203c04: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "section:df12d23db0203c04"
    },
    {
      "uid": "param:8ddf878039b70767"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:60d31eb37595dd44"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "block:9ff618858ba4e8de",
      "name": "TRANSITION ENERGIES",
      "kind": "SyntaxBlock",
      "source": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.4 A Tutorial Type Example of a MR Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:f71387f3576b1b01",
      "name": "* XYZ 0 1",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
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
      "s1",
      "s0",
      "tddft"
    ],
    "matched": [
      "tddft",
      "s1"
    ],
    "missing": [
      "s0"
    ],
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
      "uid": "option:60d31eb37595dd44",
      "name": "SF",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:df12d23db0203c04",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.9 Conical Intersections / 4.9.4 CI Minima Between Excited States / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_175936_dafc46ad/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_175936_dafc46ad/answer.md
Question: In ORCA 6.0, what is the correct simple input keyword to request a TD-DFT/RPA excited state calculation — is it RPA or TDA instead of TDDFT?
Answer excerpt:
# ORCA manual KG answer

## Question

In ORCA 6.0, what is the correct simple input keyword to request a TD-DFT/RPA excited state calculation — is it RPA or TDA instead of TDDFT?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: rpa. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] full TD-DFT @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0
For DFT functionals there is the choice between the full TD-DFT (eq. (5.66)) treatment and the so-called Tamm-Dancoff approximation (TDA).

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] IntAccX: IntAccX 3.076
- [SyntaxOption] GridXC: GridXC 1
- [SyntaxOption] GridX: GridX 1
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent
- [TemplateVariable] %TDDFT or %CIS: “%TDDFT # or %CIS, they are equivalent”

## [SyntaxPattern] %tddft / TDA false / end @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0
``` 
%tddft
TDA false
end
```

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxPattern] %tddft / FIRKEEPFIRSTREF TRUE @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
FIRKEEPFIRSTREF TRUE # default false
end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:11f7d4272ebf3f80
- environmentvariable:272513685d04d18b
- section:89310437b72fe769
- pattern:f7b2a535d41678ea
- block:7c287728bad99d4d
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673: %TDDFT / NROOTS 5 / IROOT 3 / END | SyntaxPattern | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
- option:272513685d04d18b: Tda | SyntaxOption | 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, rpa, tda
- matched: tda, tddft
- missing: rpa
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:272513685d04d18b: TDA
- concept:11f7d4272ebf3f80: full TD-DFT
- block:7c287728bad99d4d: %TDDFT
- pattern:f7b2a535d41678ea: %tddft / TDA false / end

Sources:
{
  "citations": [
    {
      "uid": "concept:11f7d4272ebf3f80"
    },
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "pattern:f7b2a535d41678ea"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673",
      "name": "%TDDFT / NROOTS 5 / IROOT 3 / END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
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
      "rpa",
      "tda"
    ],
    "matched": [
      "tda",
      "tddft"
    ],
    "missing": [
      "rpa"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:272513685d04d18b",
      "name": "TDA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "concept:11f7d4272ebf3f80",
      "name": "full TD-DFT",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:f7b2a535d41678ea",
      "name": "%tddft / TDA false / end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.4 Non-Hybrid and Hybrid DFT / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180127_4a6580b7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180127_4a6580b7/answer.md
Question: What simple input line keywords are valid in ORCA 6 to run a TD-DFT excited state calculation and its excited-state geometry optimization? List the exact keyword spellings.
Answer excerpt:
# ORCA manual KG answer

## Question

What simple input line keywords are valid in ORCA 6 to run a TD-DFT excited state calculation and its excited-state geometry optimization? List the exact keyword spellings.

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Starting from ORCA 6, using TD-DFT guess with an UHF reference is also possible.

Exact canonical literal coverage: partial; missing: line. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TD-DFT. @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
TD-DFT.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] IntAccX: IntAccX 3.076
- [SyntaxOption] GridXC: GridXC 1
- [SyntaxOption] GridX: GridX 1
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent
- [TemplateVariable] %TDDFT or %CIS: “%TDDFT # or %CIS, they are equivalent”

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxCommand] !MR-EOM-Td @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0
`!MR-EOM-Td def2-TZVP VeryTightSCF`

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

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:75bf9c4f9c4c589c
- concept:0de89dff96d08807
- section:89310437b72fe769
- block:7c287728bad99d4d
- command:8f6e83b7737f4e76
- pattern:a65ef47329090dea
- pattern:d9407f54fc198673
- pattern:75913d2535ab7ead: MCD TD-DFT minimum input | SyntaxPattern | 5 Spectroscopy and Properties / 5.33 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra / 5.33.2 Running and analyzing MCD calculations in TDDFT module / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Starting from ORCA 6, using TD-DFT guess with an UHF reference is also possible.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, line
- matched: tddft
- missing: line
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:0de89dff96d08807: TD-DFT.
- command:8f6e83b7737f4e76: !MR-EOM-Td
- block:7c287728bad99d4d: %TDDFT
- section:89310437b72fe769: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:75bf9c4f9c4c589c"
    },
    {
      "uid": "concept:0de89dff96d08807"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "command:8f6e83b7737f4e76"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "pattern:d9407f54fc198673"
    },
    {
      "uid": "pattern:75913d2535ab7ead",
      "name": "MCD TD-DFT minimum input",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.33 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra / 5.33.2 Running and analyzing MCD calculations in TDDFT module / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "concept:75bf9c4f9c4c589c",
      "statement": "Starting from ORCA 6, using TD-DFT guess with an UHF reference is also possible.",
      "name": "TD-DFT guess with UHF reference",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0",
      "version_fields": []
    }
  ],
  "stats": {
    "source_count": 12,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requeste
...CONTENT_TRUNCATED...
matched": [
      "tddft"
    ],
    "missing": [
      "line"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:0de89dff96d08807",
      "name": "TD-DFT.",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "command:8f6e83b7737f4e76",
      "name": "!MR-EOM-Td",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:89310437b72fe769",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180128_a49c209c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180128_a49c209c/answer.md
Question: ORCA 6 keyword line for excited state gradient: ESD, TD-DFT, TDA keyword names
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 keyword line for excited state gradient: ESD, TD-DFT, TDA keyword names

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: esd. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] TDA @ 2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0
TDA

## [Conceptual context] TD-DFT. @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
TD-DFT.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] IntAccX: IntAccX 3.076
- [SyntaxOption] GridXC: GridXC 1
- [SyntaxOption] GridX: GridX 1
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent
- [TemplateVariable] %TDDFT or %CIS: “%TDDFT # or %CIS, they are equivalent”

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] TD-DFT @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0
Currently, the ESD module works optimally with TD-DFT

## [UseCase] The main interest of this approach is to start the STEOM-CCSD calculation with TD-DFT electro... @ 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.3 Active space selection using TD-DFT densities / ORCA_manual_6_1_0
The main interest of this approach is to start the STEOM-CCSD calculation with TD-DFT electro...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- environmentvariable:272513685d04d18b
- concept:0de89dff96d08807
- section:89310437b72fe769
- block:7c287728bad99d4d
- option:2e5ecc6821c90369
- usecase:b0005f423d53eddf
- usecase:1c110d703ab709e2: TD-DFT restart with changed settings | UseCase | 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.13 Restarting TD-DFT Calculations / ORCA_manual_6_1_0
- option:272513685d04d18b: Tda | SyntaxOption | 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: esd, tddft, tda
- matched: tda, tddft
- missing: esd
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- environmentvariable:272513685d04d18b: TDA
- concept:0de89dff96d08807: TD-DFT.
- option:2e5ecc6821c90369: TD-DFT
- block:7c287728bad99d4d: %TDDFT

Sources:
{
  "citations": [
    {
      "uid": "environmentvariable:272513685d04d18b"
    },
    {
      "uid": "concept:0de89dff96d08807"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:2e5ecc6821c90369"
    },
    {
      "uid": "usecase:b0005f423d53eddf"
    },
    {
      "uid": "usecase:1c110d703ab709e2",
      "name": "TD-DFT restart with changed settings",
      "kind": "UseCase",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.13 Restarting TD-DFT Calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0"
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
      "esd",
      "tddft",
      "tda"
    ],
    "matched": [
      "tda",
      "tddft"
    ],
    "missing": [
      "esd"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "environmentvariable:272513685d04d18b",
      "name": "TDA",
      "kind": "EnvironmentVariable",
      "source": "2 Essential Calculation Elements / 2.16 SCF Stability Analysis / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "concept:0de89dff96d08807",
      "name": "TD-DFT.",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "option:2e5ecc6821c90369",
      "name": "TD-DFT",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180509_d637f231/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180509_d637f231/answer.md
Question: What simple input line keyword in ORCA 6 requests a CIS or TD-DFT excited state single point calculation? Is the keyword "CIS"?
Answer excerpt:
# ORCA manual KG answer

## Question

What simple input line keyword in ORCA 6 requests a CIS or TD-DFT excited state single point calculation? Is the keyword "CIS"?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: line. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] .cis @ 9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0
It is possible to use orca_plot to create difference densities between the ground and excited states from CIS or TD-DFT calculations directly from the .cis calculation information. This is implemented as an extra interactive menu point... It is also possible to use orca_plot to create difference densities ... using the .cis file.

## [Conceptual context] TD-DFT framework @ 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0
within the TD-DFT framework

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Change TD-DFT or CIS grids: “The grids used in CIS or TD-DFT can be changed in their respective block”
- [SyntaxOption] IntAccXC: IntAccXC 3.467
- [SyntaxOption] IntAccX: IntAccX 3.076
- [SyntaxOption] GridXC: GridXC 1
- [SyntaxOption] GridX: GridX 1
- [SyntaxOption] COSX grids: COSX grids
- [SyntaxBlock] %TDDFT: %TDDFT # or %CIS, they are equivalent
- [TemplateVariable] %TDDFT or %CIS: “%TDDFT # or %CIS, they are equivalent”

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxCommand] !MR-EOM-Td @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0
`!MR-EOM-Td def2-TZVP VeryTightSCF`

## [WorkflowStep] Namely, replacing the first line of the input above with @ 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0
Namely, replacing the first line of the input above with

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- filetype:e4f83849606a7bdd
- concept:f3a66a63b97c936f
- section:89310437b72fe769
- block:7c287728bad99d4d
- command:8f6e83b7737f4e76
- workflowstep:02d534d53533cb45
- command:94cf583eabc0a15e: MR-EOM-Td | SyntaxCommand | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0
- program:9ae3447b9bb8e029: orca_plot | Program | 10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: cis, tddft, line
- matched: cis, tddft
- missing: line
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- filetype:e4f83849606a7bdd: .cis
- concept:f3a66a63b97c936f: TD-DFT framework
- command:8f6e83b7737f4e76: !MR-EOM-Td
- block:7c287728bad99d4d: %TDDFT

Sources:
{
  "citations": [
    {
      "uid": "filetype:e4f83849606a7bdd"
    },
    {
      "uid": "concept:f3a66a63b97c936f"
    },
    {
      "uid": "section:89310437b72fe769"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "command:8f6e83b7737f4e76"
    },
    {
      "uid": "workflowstep:02d534d53533cb45"
    },
    {
      "uid": "command:94cf583eabc0a15e",
      "name": "MR-EOM-Td",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.4 Details on the Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC ) Theory / ORCA_manual_6_1_0"
    },
    {
      "uid": "program:9ae3447b9bb8e029",
      "name": "orca_plot",
      "kind": "Program",
      "source": "10 Architecture of ORCA / 10.1 ORCA Structure / 10.1.1 Program Components / ORCA_manual_6_1_0"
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
      "cis",
      "tddft",
      "line"
    ],
    "matched": [
      "cis",
      "tddft"
    ],
    "missing": [
      "line"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "filetype:e4f83849606a7bdd",
      "name": ".cis",
      "kind": "FileType",
      "source": "9 Utilities and Visualization / 9.2 Utility Programs / 9.2.7 orca__plot / ORCA_manual_6_1_0",
      "matched_literals": [
        "cis"
      ]
    },
    {
      "uid": "concept:f3a66a63b97c936f",
      "name": "TD-DFT framework",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.5 Double-Hybrid DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "command:8f6e83b7737f4e76",
      "name": "!MR-EOM-Td",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180524_589312ad/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_014719_608ddd01/artifacts/evidence/kg_queries/20260910_180524_589312ad/answer.md
Question: ORCA 6 simple input line keywords to run excited states: exact spelling of the keyword that replaces TDDFT, such as "RPA", "CIS", "TDA", "ESC", "ESD"
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA 6 simple input line keywords to run excited states: exact spelling of the keyword that replaces TDDFT, such as "RPA", "CIS", "TDA", "ESC", "ESD"

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: rpa, esc. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) %TDDFT NROOTS 5 IROOT 1 END %ESD GSHESSIAN "BEN.hess" DOHT TRUE HESSFLAG AHAS END * XYZFILE 0 1 BEN.xyz @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
```\n!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)\n%TDDFT\nNROOTS 5\nIROOT 1\nEND\n%ESD\nGSHESSIAN "BEN.hess"\nDOHT TRUE\nHESSFLAG AHAS\nEND\n* XYZFILE 0 1 BEN.xyz\n```

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Use APPROXADEN for higher-level ESD calculations: If you plan to use the ESD module together with STEOM-CCSD, or other higher level methods such as EOM-CCSD, CASSCF/NEVPT2... Also, we recommend using APPROXADEN under the %ESD options.
- [SyntaxOption] APPROXADEN: APPROXADEN TRUE
- [SyntaxBlock] %ESD: %ESD
APPROXADEN TRUE
END
- [TemplateVariable] higher-level method: STEOM-CCSD, or other higher level methods such as EOM-CCSD, CASSCF/NEVPT2
- [SyntaxPattern] %ESD / APPROXADEN TRUE / END: ```
%ESD
APPROXADEN TRUE
END
```

## [SyntaxBlock] %TDDFT @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%TDDFT # or %CIS, they are equivalent

## [SyntaxOption] Tda @ 5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0
Tda false

## [SyntaxPattern] %tddft / FIRKEEPFIRSTREF TRUE @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
%tddft
NRoots 5
IRoot 3
FOLLOWIROOT TRUE
FIRKEEPFIRSTREF TRUE # default false
end

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:93202046a93cd86f
- section:2146308bebdc3ce5
- block:7c287728bad99d4d
- option:272513685d04d18b
- pattern:a65ef47329090dea
- block:57cccb979d8ca57e
- command:fd9399e333097e36: ESD(RR) | SyntaxCommand | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
- command:c2684397bfa8e5d8: !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) | SyntaxCommand | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: tddft, rpa, cis, tda, esc
- matched: tda, tddft, cis
- missing: rpa, esc
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:7c287728bad99d4d: %TDDFT
- option:272513685d04d18b: Tda
- block:57cccb979d8ca57e: %ESD
- section:2146308bebdc3ce5: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "pattern:93202046a93cd86f"
    },
    {
      "uid": "section:2146308bebdc3ce5"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "option:272513685d04d18b"
    },
    {
      "uid": "pattern:a65ef47329090dea"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "command:fd9399e333097e36",
      "name": "ESD(RR)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:c2684397bfa8e5d8",
      "name": "!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0"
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
      "rpa",
      "cis",
      "tda",
      "esc"
    ],
    "matched": [
      "tda",
      "tddft",
      "cis"
    ],
    "missing": [
      "rpa",
      "esc"
    ],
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
        "tddft",
        "cis"
      ]
    },
    {
      "uid": "option:272513685d04d18b",
      "name": "Tda",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.14 One Photon Spectroscopy / 5.14.3 Natural electric circular dichroism / ORCA_manual_6_1_0",
      "matched_literals": [
        "tda"
      ]
    },
    {
      "uid": "block:57cccb979d8ca57e",
      "name": "%ESD",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:2146308bebdc3ce5",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0"
    }
  ]
}

