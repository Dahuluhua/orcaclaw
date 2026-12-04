## output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184321_860253ef/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184321_860253ef/answer.md
Question: How to compute MP2 polarizability tensor and dipole moment in ORCA 6? What keyword block (e.g. %elprop Polar) and MP2 settings are needed? Is analytical MP2 polarizability available or numerical? aug-cc-pVDZ basis
Answer excerpt:
# ORCA manual KG answer

## Question

How to compute MP2 polarizability tensor and dipole moment in ORCA 6? What keyword block (e.g. %elprop Polar) and MP2 settings are needed? Is analytical MP2 polarizability available or numerical? aug-cc-pVDZ basis

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: mp2, elprop. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] aug-cc-pvdz @ 3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.4 Explicit Correlation_ NEVPT2-F12 and DLPNO-NEVPT2-F12 / ORCA_manual_6_1_0
aug-cc-pvdz

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] For the above input, the following output is obtained:: For the above input, the following output is obtained:
- [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD: ! aug-cc-pVDZ IH-FSMR-CCSD
- [TemplateVariable] DTol: “DTol 1e-5” in the %mdci block.
- [SyntaxCommand] !CPCM(water): !CPCM(water)
- [TemplateVariable] IH-FSMR-CCSD: All the keywords controlling the IH-FSMR-CCSD are similar to STEOM-CCSD... No UHF variant of IH-FSMR-CCSD is currently available.
- [SyntaxPattern] State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV): State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV)
- [SyntaxPattern] Contributions of the 'fast' term to the solvent shift: Contributions of the 'fast' term to the solvent shift
- [SyntaxPattern] CPCM
...CONTENT_TRUNCATED...
/ 2.22 CP-SCF Options / ORCA_manual_6_1_0
For convenience, the keywords in the %elprop input block are still available but they modify the same internal variables as those in %method.

## [SyntaxPattern] RI-MP2 dipole and quadrupole example @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
```
! RI-MP2 def2-SVP def2-SVP/C
%mp2 density relaxed end
%elprop dipole true
quadrupole true
end
* int 0 1
O 0 0 0 0 0 0
H 1 0 0 0.9584 0 0
H 1 2 0 0.9584 104.45 0
*
```

## [SyntaxPattern] %elprop Polar 1 end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
%elprop Polar 1 end

## [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
! aug-cc-pVDZ IH-FSMR-CCSD

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:d759abcb55d8e953
- section:1b712c853a293802
- block:25bb618cddd7c3be
- pattern:4f98ff4686b9e5e2
- pattern:da1f5a27f9d14236
- command:230d88a7085028e6
- option:fa5caf54a500bad2: Polar | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
- param:daa7bf8fd1ff63c6: * int 0 1 | SyntaxParameter | 4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, elprop, augccpvdz
- matched: augccpvdz
- missing: mp2, elprop
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:d759abcb55d8e953: aug-cc-pvdz
- pattern:4f98ff4686b9e5e2: RI-MP2 dipole and quadrupole example
- pattern:da1f5a27f9d14236: %elprop Polar 1 end
- command:230d88a7085028e6: ! aug-cc-pVDZ IH-FSMR-CCSD

Sources:
{
  "citations": [
    {
      "uid": "concept:d759abcb55d8e953"
    },
    {
      "uid": "section:1b712c853a293802"
    },
    {
      "uid": "block:25bb618cddd7c3be"
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2"
    },
    {
      "uid": "pattern:da1f5a27f9d14236"
    },
    {
      "uid": "command:230d88a7085028e6"
    },
    {
      "uid": "option:fa5caf54a500bad2",
      "name": "Polar",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:daa7bf8fd1ff63c6",
      "name": "* int 0 1",
      "kind": "SyntaxParameter",
      "source": "4 Structure and Reactivity / 4.2 Surface Scans / 4.2.4 Multidimensional Scans / ORCA_manual_6_1_0"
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
      "mp2",
      "elprop",
      "augccpvdz"
    ],
    "matched": [
      "augccpvdz"
    ],
    "missing": [
      "mp2",
      "elprop"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:d759abcb55d8e953",
      "name": "aug-cc-pvdz",
      "kind": "Concept",
      "source": "3 Model Chemistries / 3.17 N-Electron Valence State Perturbation Theory (NEVPT2) / 3.17.4 Explicit Correlation_ NEVPT2-F12 and DLPNO-NEVPT2-F12 / ORCA_manual_6_1_0",
      "matched_literals": [
        "augccpvdz"
      ]
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2",
      "name": "RI-MP2 dipole and quadrupole example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:da1f5a27f9d14236",
      "name": "%elprop Polar 1 end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:230d88a7085028e6",
      "name": "! aug-cc-pVDZ IH-FSMR-CCSD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184343_910cadb6/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184343_910cadb6/answer.md
Question: Does ORCA compute static polarizability tensor at MP2 level? What is the exact %elprop or %method keyword to request the static polarizability (Polar), and does %mp2 density relaxed with %elprop Polar produce MP2-level polarizability? Is there a keyword for the polarizability tensor in the polarizability section of output (e.g. "QM cartesian dipole polarizability")
Answer excerpt:
# ORCA manual KG answer

## Question

Does ORCA compute static polarizability tensor at MP2 level? What is the exact %elprop or %method keyword to request the static polarizability (Polar), and does %mp2 density relaxed with %elprop Polar produce MP2-level polarizability? Is there a keyword for the polarizability tensor in the polarizability section of output (e.g. "QM cartesian dipole polarizability")

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Version-specific manual evidence (compare with the probed runtime version; no compatibility decision is made here):
- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

Exact canonical literal coverage: partial; missing: elprop, method, mp2level, qm. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.2 ONIOM Methods_ General Overview / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Choose an initial topology method for the QM2 boundary region: The boundary between high and low level part of the system can contain covalent bonds. For the detection and realistic treatment of these covalent bonds, a topology of the large QM2 system is generated at calculation start using the following keyword.
- [SyntaxOption] Charge_Method: TABLE[Keyword | Option] :: Charge_Method | Hirshfeld (default) ; MBIS ; CHELPG ; Mulliken ; Loewdin (default if QM2 is AM1 or PM3)
- [SyntaxOption] AutoFF_QM2_Method: TABLE[Keyword | Option] :: AutoFF_QM2_Method | Simple_Eq (default)<br>XTB ; XTB1 ; XTB0 ; GFNFF ; HF3C
- [SyntaxOption] Scale_QM2Charges_MMAtom: %qmmm
Scale_QM2Charges_MMAtom 1. # def
...CONTENT_TRUNCATED...
*
```

## [SyntaxPattern] !QM/QM2 or !QM/QM2/MM @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.2 ONIOM Methods_ General Overview / ORCA_manual_6_1_0
``` !QM/QM2 or !QM/QM2/MM %qmmm QM2CUSTOMMETHOD "B3LYP" QM2CUSTOMBASIS "def2-SVP def2/J" end ```

## [SyntaxCommand] ! DLPNO-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0
Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line. ... %mp2 DLPNO<br>TolE | false<br>1e-6 | # Do DLPNO-MP2 (also requires RI true)

## [SyntaxCommand] ! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 11
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- concept:a47d99d9c92652e1
- section:37fde5d4538ed7da
- block:54614854aa1415c0
- pattern:4f98ff4686b9e5e2
- pattern:5f370e4006ba99f1
- command:ab1ff863e59ac608
- command:952964292ccd059c
- usecase:ec5806cd9ad459d3: DLPNO-MP2 response-property calculation | UseCase | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Version-specific evidence

- this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, elprop, method, mp2level, qm
- matched: mp2
- missing: elprop, method, mp2level, qm
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:54614854aa1415c0: %mp2
- pattern:4f98ff4686b9e5e2: RI-MP2 dipole and quadrupole example
- command:ab1ff863e59ac608: ! DLPNO-MP2
- pattern:5f370e4006ba99f1: !QM/QM2 or !QM/QM2/MM

Sources:
{
  "citations": [
    {
      "uid": "concept:a47d99d9c92652e1"
    },
    {
      "uid": "section:37fde5d4538ed7da"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2"
    },
    {
      "uid": "pattern:5f370e4006ba99f1"
    },
    {
      "uid": "command:ab1ff863e59ac608"
    },
    {
      "uid": "command:952964292ccd059c"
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
  "version_evidence": [
    {
      "uid": "concept:a47d99d9c92652e1",
      "statement": "this section is dedicated to the traditional MR-MP2 approach that is available since version 2.7.0 ORCA",
      "name": "Traditional MR-MP2 approach",
      "kind": "Concept",
      "source_version": "ORCA_manual_6_1_0",
      "source_section": "3 Model Chemistries / 3.20 Multireference Configuration Interaction and Pertubation Theory (uncontracted) / 3.20.13 Efficient MR-MP2 Calculations for Larger Molecules / ORCA_manual_6_1_0",
      "version_fields": [
        {
          "field": "available_since",
          "value": "ORCA 2.7.0"
        }
      ]
    }
  ],
  "stats": {
    "source_count": 11,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_coun
...CONTENT_TRUNCATED...
op",
      "method",
      "mp2level",
      "qm"
    ],
    "matched": [
      "mp2"
    ],
    "missing": [
      "elprop",
      "method",
      "mp2level",
      "qm"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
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
      "uid": "pattern:4f98ff4686b9e5e2",
      "name": "RI-MP2 dipole and quadrupole example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ab1ff863e59ac608",
      "name": "! DLPNO-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.10 Local MP2 calculations / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:5f370e4006ba99f1",
      "name": "!QM/QM2 or !QM/QM2/MM",
      "kind": "SyntaxPattern",
      "source": "6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.2 ONIOM Methods_ General Overview / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184418_9adc3fd7/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184418_9adc3fd7/answer.md
Question: Canonical MP2 (not RI-MP2) polarizability in ORCA: does %elprop Polar work with plain MP2 density relaxed? Is RI required for MP2 polarizability? What does "QM cartesian dipole polarizability" output section contain and what units?
Answer excerpt:
# ORCA manual KG answer

## Question

Canonical MP2 (not RI-MP2) polarizability in ORCA: does %elprop Polar work with plain MP2 density relaxed? Is RI required for MP2 polarizability? What does "QM cartesian dipole polarizability" output section contain and what units?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: mp2, elprop, qm. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] RI-MP2 @ 1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0
RI-MP2

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Run orbital-optimized RI-MP2 calculations: OO-RI-MP2 is triggered either with ! OO-RI-MP2 or ! OO-RI-SCS-MP2 (with spin component scaling) in the simple input line or by OrbOpt true in the %mp2 block.
- [SyntaxOption] OrbOpt: %mp2 OrbOpt true # turns on the orbital optimization
- [SyntaxOption] MP2Shift: MP2Shift 0.1 # Level shift for the procedure
- [SyntaxOption] CalcS2: CalcS2 false # calculate the S**2 expectation value in spin-unrestricted calculations
- [SyntaxOption] MaxOrbIter: MaxOrbIter 64 # Max. number of iterations
- [SyntaxCommand] ! OO-RI-SCS-MP2: OO-RI-MP2 is triggered either with ! OO-RI-MP2 or ! OO-RI-SCS-MP2 (with spin component scaling) in the simple input line
- [TemplateVariable] level shift parameter: where ∆ is a level shift parameter.
- [SyntaxCommand] ! OO-RI-MP2: OO-RI-MP2 is triggered either
...CONTENT_TRUNCATED...
/ 3.10 Perturbation Theory - MP2 / 3.10.4 Frozen Core Options / ORCA_manual_6_1_0
%mp2 ewin -1.5, 1.0e3 end

## [SyntaxCommand] ! RI-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
! RI-MP2 def2-TZVP def2-TZVP/C TightSCF

## [SyntaxCommand] ! OO-RI-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0
OO-RI-MP2 is triggered either with ! OO-RI-MP2 ... in the simple input line

## [SyntaxCommand] ! OO-RI-SCS-MP2 @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0
OO-RI-MP2 is triggered either with ! OO-RI-MP2 or ! OO-RI-SCS-MP2 (with spin component scaling) in the simple input line

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 8
- item_count: 8
- evidence_path_count: 4
- section_group_count: 4

## Citations

- concept:64f0ffba3891b5be
- section:e5405961688f141f
- block:54614854aa1415c0
- command:38ff44590d0e6d48
- command:afd0c06bafff8d70
- command:24f02f8c5d3a8be4
- usecase:4ff3d6c719e2daec: For RI-MP2 the *⟨S*ˆ2 *⟩* expectation value is computed in the unrestricted case according to... | UseCase | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0
- example:584dacece3325d52: OO-RI-SCS-MP2 simple-input trigger | ExampleTemplate | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: mp2, rimp2, elprop, ri, qm
- matched: rimp2, ri
- missing: mp2, elprop, qm
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:38ff44590d0e6d48: ! RI-MP2
- concept:64f0ffba3891b5be: RI-MP2
- command:afd0c06bafff8d70: ! OO-RI-MP2
- section:e5405961688f141f: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:64f0ffba3891b5be"
    },
    {
      "uid": "section:e5405961688f141f"
    },
    {
      "uid": "block:54614854aa1415c0"
    },
    {
      "uid": "command:38ff44590d0e6d48"
    },
    {
      "uid": "command:afd0c06bafff8d70"
    },
    {
      "uid": "command:24f02f8c5d3a8be4"
    },
    {
      "uid": "usecase:4ff3d6c719e2daec",
      "name": "For RI-MP2 the *⟨S*ˆ2 *⟩* expectation value is computed in the unrestricted case according to...",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.3 Calculating MP2 and RI-MP2 Energies / ORCA_manual_6_1_0"
    },
    {
      "uid": "example:584dacece3325d52",
      "name": "OO-RI-SCS-MP2 simple-input trigger",
      "kind": "ExampleTemplate",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0"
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
      "mp2",
      "rimp2",
      "elprop",
      "ri",
      "qm"
    ],
    "matched": [
      "rimp2",
      "ri"
    ],
    "missing": [
      "mp2",
      "elprop",
      "qm"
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
      "uid": "concept:64f0ffba3891b5be",
      "name": "RI-MP2",
      "kind": "Concept",
      "source": "1 Quickstart Guide / 1.6 General Recommendations / 1.6.5 Some Method-specific Recommendations / ORCA_manual_6_1_0",
      "matched_literals": [
        "rimp2",
        "ri"
      ]
    },
    {
      "uid": "command:afd0c06bafff8d70",
      "name": "! OO-RI-MP2",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:e5405961688f141f",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.14 Orbital Optimized MP2 Methods / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184449_dfffbdde/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_nitrobenzene_20260911_024312_e9ec04e1/artifacts/evidence/kg_queries/20260910_184449_dfffbdde/answer.md
Question: Exact %elprop block options: what is the exact keyword to request static polarizability tensor, and the quadrupole keyword. Is it "Polar 1" or "polar true" or "StaticPolar"? Show the full %elprop block options list
Answer excerpt:
# ORCA manual KG answer

## Question

Exact %elprop block options: what is the exact keyword to request static polarizability tensor, and the quadrupole keyword. Is it "Polar 1" or "polar true" or "StaticPolar"? Show the full %elprop block options list

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: staticpolar. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] elprop @ 5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0
%elprop # only required if electric property requested

## [Conceptual context] Quadrupole @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0
Quadrupole

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] run !Freq with %elprop Polar 1 end: ! OPT RHF STO-3G TightSCF SmallPrint Freq %elprop Polar 1 end *xyz 0 1 ...
- [SyntaxParameter] -w50: orca_mapspc Test-NumFreq-H2CO.out raman -w50
- [SyntaxPattern] %elprop Polar 1 end: %elprop Polar 1 end
- [SyntaxPattern] ! OPT RHF STO-3G TightSCF SmallPrint Freq: ``` ! OPT RHF STO-3G TightSCF SmallPrint Freq

## [SyntaxBlock] %elprop @ 2 Essential Calculation Elements / 2.22 CP-SCF Options / ORCA_manual_6_1_0
For convenience, the keywords in the %elprop input block are still available but they modify the same internal variables as those in %method.

## [SyntaxPattern] RI-MP2 dipole and quadrupole example @ 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0
```
! RI-MP2 def2-SVP def2-SVP/C
%mp2 density relaxed end
%elprop dipole true
quadrupole true
end
* int 0 1
O 0 0 0 0 0 0
H 1 0 0 0.9584 0 0
H 1 2 0 0.9584 104.45 0
*
```

## [SyntaxPattern] %elprop Polar 1 end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0
%elprop Polar 1 end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- module:ecb62402e2a72fa8
- concept:4a00b7f9940a3aba
- section:a13f4ce5390edc50
- block:25bb618cddd7c3be
- pattern:4f98ff4686b9e5e2
- pattern:da1f5a27f9d14236
- option:fa5caf54a500bad2: Polar | SyntaxOption | 3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0
- pattern:ae271edfca55923c: Moessbauer quadrupole splitting parameter (proper coordinate system) | SyntaxPattern | 5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: elprop, staticpolar, quadrupole
- matched: quadrupole, elprop
- missing: staticpolar
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- concept:4a00b7f9940a3aba: Quadrupole
- module:ecb62402e2a72fa8: elprop
- pattern:da1f5a27f9d14236: %elprop Polar 1 end
- pattern:4f98ff4686b9e5e2: RI-MP2 dipole and quadrupole example

Sources:
{
  "citations": [
    {
      "uid": "module:ecb62402e2a72fa8"
    },
    {
      "uid": "concept:4a00b7f9940a3aba"
    },
    {
      "uid": "section:a13f4ce5390edc50"
    },
    {
      "uid": "block:25bb618cddd7c3be"
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2"
    },
    {
      "uid": "pattern:da1f5a27f9d14236"
    },
    {
      "uid": "option:fa5caf54a500bad2",
      "name": "Polar",
      "kind": "SyntaxOption",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.11 Local MP2 gradients / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:ae271edfca55923c",
      "name": "Moessbauer quadrupole splitting parameter (proper coordinate system)",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.27 Mössbauer Parameters / 5.27.3 Basic usage / ORCA_manual_6_1_0"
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
      "elprop",
      "staticpolar",
      "quadrupole"
    ],
    "matched": [
      "quadrupole",
      "elprop"
    ],
    "missing": [
      "staticpolar"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "concept:4a00b7f9940a3aba",
      "name": "Quadrupole",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.2 Bug Fixes and Extensions / ORCA_manual_6_1_0",
      "matched_literals": [
        "quadrupole"
      ]
    },
    {
      "uid": "module:ecb62402e2a72fa8",
      "name": "elprop",
      "kind": "Module",
      "source": "5 Spectroscopy and Properties / 5.26 CASSCF Linear Response / 5.26.3 Basic Usage / ORCA_manual_6_1_0",
      "matched_literals": [
        "elprop"
      ]
    },
    {
      "uid": "pattern:da1f5a27f9d14236",
      "name": "%elprop Polar 1 end",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.4 Raman Spectra / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:4f98ff4686b9e5e2",
      "name": "RI-MP2 dipole and quadrupole example",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.10 Perturbation Theory - MP2 / 3.10.8 MP2 Properties, Densities and Natural Orbitals / ORCA_manual_6_1_0"
    }
  ]
}

