## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195619_0d738c6c/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195619_0d738c6c/answer.md
Question: How to compute fluorescence rate / radiative decay rate from S1 state in ORCA TDDFT using ESD (excited state dynamics) or ESD module? What keyword computes emission rate from excited state?
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute fluorescence rate / radiative decay rate from S1 state in ORCA TDDFT using ESD (excited state dynamics) or ESD module? What keyword computes emission rate from excited state?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: s1. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] excited state geometries @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
...numerical ones will be requested by default to compute the excited state geometries.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Predict a resonant Raman spectrum: The section explicitly says one can compute resonant Raman spectra and gives a phenoxyl radical example starting from a ground state geometry and Hessian.
- [SyntaxOption] RRINTES: the actual Raman Intensity collected with any polarization at 90 degrees, the I(π/2; ∥ s + ⊥s , ⊥i ) [608], can be obtained by setting RRINTES to TRUE under %ESD.
- [SyntaxCommand] ESD(RR): This calculation can be initiated by using ESD(RR) or ESD(RRAMAN) on the first input line.
- [TemplateVariable] TDDFT root count: The example uses NROOTS 5.
- [TemplateVariable] solvent model keyword: The second example begins with !PBE0 DEF2-SVP TIGHTSCF ESD(RR) CPCM(WATER).
- [TemplateVariable] Raman order value: The text specifica
...CONTENT_TRUNCATED...
# or %CIS, they are equivalent

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## [FileType] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) %TDDFT NROOTS 5 IROOT 1 END %ESD GSHESSIAN "BEN.hess" DOHT TRUE HESSFLAG AHAS END * XYZFILE 0 1 BEN.xyz @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
```\n!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)\n%TDDFT\nNROOTS 5\nIROOT 1\nEND\n%ESD\nGSHESSIAN "BEN.hess"\nDOHT TRUE\nHESSFLAG AHAS\nEND\n* XYZFILE 0 1 BEN.xyz\n```

## [SyntaxCommand] ESD(RR) @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
This calculation can be initiated by using ESD(RR) or ESD(RRAMAN) on the first input line.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:9a6cb1677aef976a
- section:941b71211fae175d
- block:7c287728bad99d4d
- block:57cccb979d8ca57e
- pattern:93202046a93cd86f
- command:fd9399e333097e36
- concept:8cf04d8310b69955: internal conversion (IC) rate | Concept | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0
- concept:0c8652a0fbcb5235: TDDFT excited-state setup | Concept | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: s1, tddft, esd
- matched: esd, tddft
- missing: s1
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- block:7c287728bad99d4d: %TDDFT
- command:fd9399e333097e36: ESD(RR)
- concept:8cf04d8310b69955: internal conversion (IC) rate

Sources:
{
  "citations": [
    {
      "uid": "concept:9a6cb1677aef976a"
    },
    {
      "uid": "section:941b71211fae175d"
    },
    {
      "uid": "block:7c287728bad99d4d"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "pattern:93202046a93cd86f"
    },
    {
      "uid": "command:fd9399e333097e36"
    },
    {
      "uid": "concept:8cf04d8310b69955",
      "name": "internal conversion (IC) rate",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:0c8652a0fbcb5235",
      "name": "TDDFT excited-state setup",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.8 Circularly Polarized Spectroscopies / ORCA_manual_6_1_0"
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
      "tddft",
      "esd"
    ],
    "matched": [
      "esd",
      "tddft"
    ],
    "missing": [
      "s1"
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
      "uid": "block:7c287728bad99d4d",
      "name": "%TDDFT",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
    {
      "uid": "command:fd9399e333097e36",
      "name": "ESD(RR)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:8cf04d8310b69955",
      "name": "internal conversion (IC) rate",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195640_62443955/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195640_62443955/answer.md
Question: ESD emission spectrum fluorescence radiative lifetime Einstein A spontaneous emission rate from excited state TDDFT transition dipole moment
Answer excerpt:
# ORCA manual KG answer

## Question

ESD emission spectrum fluorescence radiative lifetime Einstein A spontaneous emission rate from excited state TDDFT transition dipole moment

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Please use the *ESD module* instead, if applicable.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Troubleshoot ESD excited-state dynamics calculations: If you request for the HT effect ... phase changes ... Please check the K*K value ... In CASSCF/NEVPT2, the IROOT flag has a different meaning ... Sometimes, low frequencies have displacements that are just too large ... When in doubt, try setting a higher PRINTLEVEL.
- [SyntaxOption] EOM/STEOM: EOM/STEOM (Sec. *Excited States via EOM-CCSD* and Sec. *Excited States via STEOM-CCSD*)
- [SyntaxOption] TD-DFT: Currently, the ESD module works optimally with TD-DFT
- [SyntaxOption] ROCIS: but also with ROCIS
- [SyntaxOption] LINES: When computing rates, the use of any LINES besides DELTA is an approximation.
- [SyntaxOption] DELTA: the use of any LINES besides DELTA is an approximation
- [SyntaxBlock] %NUMGRAD: The numerical gradient settings are under %NUMGRAD (Sec. *Numerical Gradients*)
- [SyntaxParameter] K*K: Please check the K*K value if you have trouble. When it is too large (in gener
...CONTENT_TRUNCATED...
pectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.9 Magnetic Circular Dichroism / ORCA_manual_6_1_0
```\n!B3LYP DEF2-TZVP TIGHTSCF ESD(MCD)\n%TDDFT NROOTS 40\nTDA FALSE\nEND\n%ESD GSHESSIAN "pbq.hess"\nHessflag AHAS\nDOHT TRUE\nSTATES 1\nB 50000.0\nEND\n* xyzfile 0 1 pbq.xyz\n```

## [SyntaxPattern] ESD fluorescence VG triplet setup @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.11 More on the Excited State Dynamics module / ORCA_manual_6_1_0
Run an ESD fluorescence calculation using the VG approximation, but where "IROOTMULT TRIPLET" is added to the %TDDFT block.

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

- module:3744f25c8d332593
- section:79ae84cfea671956
- block:57cccb979d8ca57e
- option:2e5ecc6821c90369
- command:9fb090fa1593bd3e
- pattern:de7b24276ce43beb
- usecase:b0005f423d53eddf
- block:360acaaf24bc6b8a: %NUMGRAD | SyntaxBlock | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Please use the *ESD module* instead, if applicable.

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: esd, tddft
- matched: esd, tddft
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:2e5ecc6821c90369: TD-DFT
- block:57cccb979d8ca57e: %ESD
- section:79ae84cfea671956: Same-section syntax evidence
- command:9fb090fa1593bd3e: !B3LYP DEF2-TZVP TIGHTSCF ESD(MCD)

Sources:
{
  "citations": [
    {
      "uid": "module:3744f25c8d332593"
    },
    {
      "uid": "section:79ae84cfea671956"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "option:2e5ecc6821c90369"
    },
    {
      "uid": "command:9fb090fa1593bd3e"
    },
    {
      "uid": "pattern:de7b24276ce43beb"
    },
    {
      "uid": "usecase:b0005f423d53eddf"
    },
    {
      "uid": "block:360acaaf24bc6b8a",
      "name": "%NUMGRAD",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "module:3744f25c8d332593",
      "statement": "Please use the *ESD module* instead, if applicable.",
      "name": "ESD module",
      "kind": "Module",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "version_note",
          "value": "Starting from ORCA 6"
        }
      ]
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
    "reason": "requested_literals_only_match_across_se
...CONTENT_TRUNCATED...
"tddft"
    ],
    "matched": [
      "esd",
      "tddft"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:2e5ecc6821c90369",
      "name": "TD-DFT",
      "kind": "SyntaxOption",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0",
      "matched_literals": [
        "tddft"
      ]
    },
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
      "uid": "section:79ae84cfea671956",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.10 Tips, Tricks and Troubleshooting / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:9fb090fa1593bd3e",
      "name": "!B3LYP DEF2-TZVP TIGHTSCF ESD(MCD)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.9 Magnetic Circular Dichroism / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195641_f3dc5581/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195641_f3dc5581/answer.md
Question: ORCA keyword for fluorescence emission rate ESD(FLUO) ESD(EM) radiative decay from optimized excited state geometry
Answer excerpt:
# ORCA manual KG answer

## Question

ORCA keyword for fluorescence emission rate ESD(FLUO) ESD(EM) radiative decay from optimized excited state geometry

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: esdfluo, esdem. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Using a theoretical framework similar to what was published for Absorption and Fluorescence,...: Using a theoretical framework similar to what was published for Absorption and Fluorescence,...
- [SyntaxOption] RRINTES: the actual Raman Intensity collected with any polarization at 90 degrees, the I(π/2; ∥ s + ⊥s , ⊥i ) [608], can be obtained by setting RRINTES to TRUE under %ESD.
- [SyntaxBlock] $atoms: This can be done by editing the $atoms section of the input file or directly in the Hessian file itself.
- [TemplateVariable] laser energy value: The example uses LASERE 28468, and the text explains that multiple energies can be specified with LASERE 10000, 15000, 20000, etc.
- [SyntaxCommand] ESD(RR): This calculation can be initiated by using ESD(RR) or ESD(RRAMAN) on the first input line.
- [TemplateVariable] adjusted laser energy: The example says you should use a laser energy of 31000 cm-1 to obtain the corresponding theoretical result.
- [TemplateVariable] theoretical 0-0 energy difference: The example states that fo

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_m
...CONTENT_TRUNCATED...
nitiated by using ESD(RR) or ESD(RRAMAN) on the first input line.

## [FileType] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) %TDDFT NROOTS 5 IROOT 1 END %ESD GSHESSIAN "BEN.hess" DOHT TRUE HESSFLAG AHAS END * XYZFILE 0 1 BEN.xyz @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
```\n!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)\n%TDDFT\nNROOTS 5\nIROOT 1\nEND\n%ESD\nGSHESSIAN "BEN.hess"\nDOHT TRUE\nHESSFLAG AHAS\nEND\n* XYZFILE 0 1 BEN.xyz\n```

## [SyntaxCommand] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
``` !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) ... ```

## [SyntaxPattern] ****ORCA ESD FINISHED WITHOUT ERROR**** @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.5 Internal Conversion Rates (unpublished) / ORCA_manual_6_1_0
****ORCA ESD FINISHED WITHOUT ERROR****

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- section:941b71211fae175d
- block:57cccb979d8ca57e
- command:fd9399e333097e36
- pattern:93202046a93cd86f
- command:c2684397bfa8e5d8
- pattern:42774c070b74d47c
- command:5ef2e069321c5e14: ESD(RRAMAN) | SyntaxCommand | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
- block:7f51000b6e0d0d90: $atoms | SyntaxBlock | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: esdfluo, esdem
- matched: none
- missing: esdfluo, esdem
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- command:fd9399e333097e36: ESD(RR)
- section:941b71211fae175d: Same-section syntax evidence
- command:5ef2e069321c5e14: ESD(RRAMAN)

Sources:
{
  "citations": [
    {
      "uid": "section:941b71211fae175d"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "command:fd9399e333097e36"
    },
    {
      "uid": "pattern:93202046a93cd86f"
    },
    {
      "uid": "command:c2684397bfa8e5d8"
    },
    {
      "uid": "pattern:42774c070b74d47c"
    },
    {
      "uid": "command:5ef2e069321c5e14",
      "name": "ESD(RRAMAN)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "block:7f51000b6e0d0d90",
      "name": "$atoms",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "esdfluo",
      "esdem"
    ],
    "matched": [],
    "missing": [
      "esdfluo",
      "esdem"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "block:57cccb979d8ca57e",
      "name": "%ESD",
      "kind": "SyntaxBlock",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:fd9399e333097e36",
      "name": "ESD(RR)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:941b71211fae175d",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:5ef2e069321c5e14",
      "name": "ESD(RRAMAN)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195709_ca502c28/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195709_ca502c28/answer.md
Question: ESD ABS Absorption and Fluorescence spectrum section 5.5.1 emission FLUO keyword radiative lifetime transition dipole
Answer excerpt:
# ORCA manual KG answer

## Question

ESD ABS Absorption and Fluorescence spectrum section 5.5.1 emission FLUO keyword radiative lifetime transition dipole

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Please use the *ESD module* instead, if applicable.

Exact canonical literal coverage: partial; missing: fluo. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) %TDDFT NROOTS 5 IROOT 1 END %ESD GSHESSIAN "BEN.hess" DOHT TRUE HESSFLAG AHAS END * XYZFILE 0 1 BEN.xyz @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
```\n!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)\n%TDDFT\nNROOTS 5\nIROOT 1\nEND\n%ESD\nGSHESSIAN "BEN.hess"\nDOHT TRUE\nHESSFLAG AHAS\nEND\n* XYZFILE 0 1 BEN.xyz\n```

## [Conceptual context] ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
This calculation can be initiated by using ESD(RR) or ESD(RRAMAN) on the first input line.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Using a theoretical framework similar to what was published for Absorption and Fluorescence,...: Using a theoretical framework similar to what was published for Absorption and Fluorescence,...
- [SyntaxOption] RRINTES: the actual Raman Intensity collected with any polarization
...CONTENT_TRUNCATED...
ith !PBE0 DEF2-SVP TIGHTSCF ESD(RR) CPCM(WATER).
- [TemplateVariable] Raman order value: The text specifically mentions RORDER 1 under the %ESD options.
- [SyntaxBlock] $atoms: This can be done by editing the $atoms section of the input file or directly in the Hessian file itself.
- [TemplateVariable] laser energy value: The example uses LASERE 28468, and the text explains that multiple energies can be specified with LASERE 10000, 15000, 20000, etc.

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## [EnvironmentVariable] ABS @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0
ABS

## [SyntaxCommand] ESD(ABS) @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- module:3744f25c8d332593
- pattern:93202046a93cd86f
- program:73307549f18fbf8f
- section:941b71211fae175d
- block:57cccb979d8ca57e
- environmentvariable:f9ac6b05beccb0fc
- command:c71db9e1d5e613d6
- command:fd9399e333097e36: ESD(RR) | SyntaxCommand | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Please use the *ESD module* instead, if applicable.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: esd, abs, fluo
- matched: esd, abs
- missing: fluo
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- environmentvariable:f9ac6b05beccb0fc: ABS
- command:c71db9e1d5e613d6: ESD(ABS)
- command:fd9399e333097e36: ESD(RR)

Sources:
{
  "citations": [
    {
      "uid": "module:3744f25c8d332593"
    },
    {
      "uid": "pattern:93202046a93cd86f"
    },
    {
      "uid": "program:73307549f18fbf8f"
    },
    {
      "uid": "section:941b71211fae175d"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "environmentvariable:f9ac6b05beccb0fc"
    },
    {
      "uid": "command:c71db9e1d5e613d6"
    },
    {
      "uid": "command:fd9399e333097e36",
      "name": "ESD(RR)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "module:3744f25c8d332593",
      "statement": "Please use the *ESD module* instead, if applicable.",
      "name": "ESD module",
      "kind": "Module",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "version_note",
          "value": "Starting from ORCA 6"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 8,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 4
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missin
...CONTENT_TRUNCATED...
sd",
      "abs",
      "fluo"
    ],
    "matched": [
      "esd",
      "abs"
    ],
    "missing": [
      "fluo"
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
      "uid": "environmentvariable:f9ac6b05beccb0fc",
      "name": "ABS",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0",
      "matched_literals": [
        "abs"
      ]
    },
    {
      "uid": "command:c71db9e1d5e613d6",
      "name": "ESD(ABS)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:fd9399e333097e36",
      "name": "ESD(RR)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195719_885fae64/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195719_885fae64/answer.md
Question: ESD module complete keyword list emission EM fluorescence spectrum radiative rate lifetime FLUO keyword
Answer excerpt:
# ORCA manual KG answer

## Question

ESD module complete keyword list emission EM fluorescence spectrum radiative rate lifetime FLUO keyword

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Please use the *ESD module* instead, if applicable.

Exact canonical literal coverage: partial; missing: fluo. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] ORCA ESD module @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
after the regular single point calculation, the ESD module in ORCA will initiate. It proceeds to obtain the excited state (ES) geometry, compute derivatives, and predict the spectrum.

## [Conceptual context] Complete @ 3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0
Complete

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

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## [SyntaxParameter] Em @ 8 Workflows and Automatization / 8.2 Compound / 8.2.4 Data manipulation / ORCA_manual_6_1_0
Em = energies[im];

## [SyntaxPattern] %ESD ISCISHESS "ANT_S1.hess" ISCFSHESS "ANT_T1.hess" USEJ TRUE DOHT TRUE TEMP 77 DELE 11548 END @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0
%ESD ISCISHESS "ANT_S1.hess"
ISCFSHESS "ANT_T1.hess"
USEJ TRUE
DOHT TRUE
TEMP 77
DELE 11548
END

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:3744f25c8d332593
- program:5f957e435bf638fc
- concept:d9a22d7a8178d5b4
- section:2146308bebdc3ce5
- block:57cccb979d8ca57e
- param:47e2e8c3fdb7739e
- pattern:f0e60d8d1866b85a
- concept:a9dba8618e6148e9: 5.5.12 Complete Keyword List for the ESD Module | Concept | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Please use the *ESD module* instead, if applicable.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: esd, em, fluo, complete
- matched: esd, complete, em
- missing: fluo
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- param:47e2e8c3fdb7739e: Em
- concept:d9a22d7a8178d5b4: Complete
- pattern:f0e60d8d1866b85a: %ESD ISCISHESS "ANT_S1.hess" ISCFSHESS "ANT_T1.hess" USEJ TRUE DOHT TRUE TEMP 77 DELE 11548 END

Sources:
{
  "citations": [
    {
      "uid": "module:3744f25c8d332593"
    },
    {
      "uid": "program:5f957e435bf638fc"
    },
    {
      "uid": "concept:d9a22d7a8178d5b4"
    },
    {
      "uid": "section:2146308bebdc3ce5"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "param:47e2e8c3fdb7739e"
    },
    {
      "uid": "pattern:f0e60d8d1866b85a"
    },
    {
      "uid": "concept:a9dba8618e6148e9",
      "name": "5.5.12 Complete Keyword List for the ESD Module",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "module:3744f25c8d332593",
      "statement": "Please use the *ESD module* instead, if applicable.",
      "name": "ESD module",
      "kind": "Module",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "version_note",
          "value": "Starting from ORCA 6"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 14,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reaso
...CONTENT_TRUNCATED...
"complete",
      "em"
    ],
    "missing": [
      "fluo"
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
      "uid": "param:47e2e8c3fdb7739e",
      "name": "Em",
      "kind": "SyntaxParameter",
      "source": "8 Workflows and Automatization / 8.2 Compound / 8.2.4 Data manipulation / ORCA_manual_6_1_0",
      "matched_literals": [
        "em"
      ]
    },
    {
      "uid": "concept:d9a22d7a8178d5b4",
      "name": "Complete",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.19 CASSCF and DFT / ORCA_manual_6_1_0",
      "matched_literals": [
        "complete"
      ]
    },
    {
      "uid": "pattern:f0e60d8d1866b85a",
      "name": "%ESD ISCISHESS \"ANT_S1.hess\" ISCFSHESS \"ANT_T1.hess\" USEJ TRUE DOHT TRUE TEMP 77 DELE 11548 END",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.4 Intersystem Crossing Rates (unpublished) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195721_c7ce1225/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_formaldehyde_20260911_035610_ae295778/artifacts/evidence/kg_queries/20260910_195721_c7ce1225/answer.md
Question: ESD module how to compute emission spectrum fluorescence from S1 optimized excited state geometry keyword ABS EM FLUO ESD
Answer excerpt:
# ORCA manual KG answer

## Question

ESD module how to compute emission spectrum fluorescence from S1 optimized excited state geometry keyword ABS EM FLUO ESD

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- Please use the *ESD module* instead, if applicable.

Exact canonical literal coverage: partial; missing: s1, em, fluo. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] Excited State Dynamics (ESD) absorption spectrum workflow @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
If everything is set correctly, after the regular single point calculation, the ESD module in ORCA will initiate. It proceeds to obtain the excited state (ES) geometry, compute derivatives, and predict the spectrum.

## [Conceptual context] ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.6 Resonant Raman Spectrum / ORCA_manual_6_1_0
This calculation can be initiated by using ESD(RR) or ESD(RRAMAN) on the first input line.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Compute an absorption spectrum with ESD: Of course, it is not always possible to obtain the excited state (ES) geometry due to root flipping, or it might be too costly for larger systems. Therefore, some approximations to the ES Potential Energy Surface (PES) have been developed.
- [SyntaxOption] MODELIST: This can be conveniently done using the MODELIST or SINGLEMODE keywords.
- [SyntaxOption] UPDATEFREQERR: UPDATEFREQERR flag
- [SyntaxCommand] ESD(ABS): !B3LYP DEF2-SVP TIGHTSCF ESD(ABS)
- [SyntaxParameter] "BEN_S1.hess": ESHESSIAN "BEN_S1.hess"
- [SyntaxCommand] !B3LYP DEF2-SVP TIGHTSCF ESD(ABS): ``` !B3LYP DEF2-SVP TIGHTSCF ESD(ABS) ... ```
- [SyntaxParameter] "PYR_S1.hess": ESHESSIAN "PYR_S1.hess"

## [SyntaxBlock] %ESD @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.7 ESD and STEOM-CCSD or other higher level methods - the APPROXADEN option / ORCA_manual_6_1_0
%ESD
APPROXADEN TRUE
END

## [EnvironmentVariable] ABS @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0
ABS

## [SyntaxCommand] ESD(ABS) @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0
!B3LYP DEF2-SVP TIGHTSCF ESD(ABS)

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- module:3744f25c8d332593
- concept:9b3d55bb8b438fc5
- program:73307549f18fbf8f
- section:8e06a749a5c9efd9
- block:57cccb979d8ca57e
- environmentvariable:f9ac6b05beccb0fc
- command:c71db9e1d5e613d6
- concept:02efa8e9b757da63: ESD-absorption | Concept | 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.9 Magnetic Circular Dichroism / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- Please use the *ESD module* instead, if applicable.

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: esd, s1, abs, em, fluo
- matched: esd, abs
- missing: s1, em, fluo
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:57cccb979d8ca57e: %ESD
- environmentvariable:f9ac6b05beccb0fc: ABS
- command:c71db9e1d5e613d6: ESD(ABS)
- concept:02efa8e9b757da63: ESD-absorption

Sources:
{
  "citations": [
    {
      "uid": "module:3744f25c8d332593"
    },
    {
      "uid": "concept:9b3d55bb8b438fc5"
    },
    {
      "uid": "program:73307549f18fbf8f"
    },
    {
      "uid": "section:8e06a749a5c9efd9"
    },
    {
      "uid": "block:57cccb979d8ca57e"
    },
    {
      "uid": "environmentvariable:f9ac6b05beccb0fc"
    },
    {
      "uid": "command:c71db9e1d5e613d6"
    },
    {
      "uid": "concept:02efa8e9b757da63",
      "name": "ESD-absorption",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.9 Magnetic Circular Dichroism / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [
    {
      "uid": "module:3744f25c8d332593",
      "statement": "Please use the *ESD module* instead, if applicable.",
      "name": "ESD module",
      "kind": "Module",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "5 Spectroscopy and Properties / 5.16 Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Prof / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "version_note",
          "value": "Starting from ORCA 6"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 10,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 5
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_
...CONTENT_TRUNCATED...
"
    ],
    "matched": [
      "esd",
      "abs"
    ],
    "missing": [
      "s1",
      "em",
      "fluo"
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
      "uid": "environmentvariable:f9ac6b05beccb0fc",
      "name": "ABS",
      "kind": "EnvironmentVariable",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.12 Complete Keyword List for the ESD Module / ORCA_manual_6_1_0",
      "matched_literals": [
        "abs"
      ]
    },
    {
      "uid": "command:c71db9e1d5e613d6",
      "name": "ESD(ABS)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.1 Absorption Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:02efa8e9b757da63",
      "name": "ESD-absorption",
      "kind": "Concept",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.9 Magnetic Circular Dichroism / ORCA_manual_6_1_0"
    }
  ]
}

