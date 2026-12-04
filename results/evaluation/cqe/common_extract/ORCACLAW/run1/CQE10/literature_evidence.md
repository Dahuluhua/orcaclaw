## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110359_75d7464e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110359_75d7464e/answer.md
Question: How to run a single-point or geometry optimization with frequency calculation using CPCM implicit water solvent in ORCA? What keywords specify the solvent and what is the syntax for numeric/analytic frequencies and temperature/pressure in %freq block?
Answer excerpt:
# ORCA manual KG answer

## Question

How to run a single-point or geometry optimization with frequency calculation using CPCM implicit water solvent in ORCA? What keywords specify the solvent and what is the syntax for numeric/analytic frequencies and temperature/pressure in %freq block?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The use of vibrational frequency calculations is fairly simple: @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
The use of vibrational frequency calculations is fairly simple:

## [Conceptual context] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! Freq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxPattern] !B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ @ 5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0
!B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxBlock] %cpcm @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.5 Dynamic Radii Adjustment for Continuum Solvation (DRACO) / ORCA_manual_6_1_0
Alternatively, it can also be requested in the %cpcm block:

```
%cpcm
DRACO true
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

- workflowstep:8b638ffb520d16f1
- concept:bac42d30d6424923
- command:ba28612b2c09d451
- pattern:31ffdc43d8fc95dc
- command:3092f000a0c8ab5f
- block:9d8189dbe55d65d9
- block:f71387f3576b1b01: * XYZ 0 1 | SyntaxBlock | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- concept:2e560892a8aaee35: epsilon function type | Concept | 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: requested_literals_only_match_across_separate_items
- requested: cpcm, freq
- matched: freq, cpcm
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:ba28612b2c09d451: ! Freq
- concept:bac42d30d6424923: CPCM
- pattern:31ffdc43d8fc95dc: !B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ
- command:3092f000a0c8ab5f: !BP86 Freq

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:8b638ffb520d16f1"
    },
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "command:ba28612b2c09d451"
    },
    {
      "uid": "pattern:31ffdc43d8fc95dc"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "block:9d8189dbe55d65d9"
    },
    {
      "uid": "block:f71387f3576b1b01",
      "name": "* XYZ 0 1",
      "kind": "SyntaxBlock",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "concept:2e560892a8aaee35",
      "name": "epsilon function type",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0"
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
    "reason": "requested_literals_only_match_across_separate_items",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "cpcm",
      "freq"
    ],
    "matched": [
      "freq",
      "cpcm"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:ba28612b2c09d451",
      "name": "! Freq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "pattern:31ffdc43d8fc95dc",
      "name": "!B3LYP DEF2-TZVP(-F) CPCM(ETHANOL) OPT FREQ",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.5 Excited State Dynamics / 5.5.3 Phosphorescence Rates and Spectrum / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:3092f000a0c8ab5f",
      "name": "!BP86 Freq",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110400_aa81d797/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110400_aa81d797/answer.md
Question: What is the ORCA syntax for isotope substitution / specifying atomic masses for isotopes such as deuterium (mass 2) in a molecule for a frequency calculation?
Answer excerpt:
# ORCA manual KG answer

## Question

What is the ORCA syntax for isotope substitution / specifying atomic masses for isotopes such as deuterium (mass 2) in a molecule for a frequency calculation?

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section syntax/nesting example; adapt values (SyntaxPattern)] orca input redirection invocation @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
orca hellowater.inp > hellowater.out

## [SyntaxParameter] ORCA input files @ 9 Utilities and Visualization / 9.2 Utility Programs / ORCA_manual_6_1_0
It is also able to generate ORCA input files

## [SyntaxPattern] NewStep ... Normal ORCA input commands ... StepEnd @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**

```
NewStep
…Normal ORCA input commands
StepEnd
```

## [SyntaxPattern] New_Command Normal ORCA input Step_End @ 8 Workflows and Automatization / 8.2 Compound / 8.2.3 Running calculations / ORCA_manual_6_1_0
New_Command Normal ORCA input Step_End

## [Program] ORCA @ 1 Quickstart Guide / 1.2 Installation / 1.2.1 Download / ORCA_manual_6_1_0
ORCA is available for Linux, MacOS, and Windows.

## [SyntaxCommand] Avogadro @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.4 Visualizing shielding tensors using orca__plot / ORCA_manual_6_1_0
These can be plotted for example using Avogadro...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- pattern:1b094ff99868b9bf
- param:a451408923a8f77e
- pattern:7c3d986c253e049e
- pattern:ee35166ce594c73f
- program:a753c3945400cd54
- command:cab3de0e838c17dd
- command:a753c3945400cd54: orca | SyntaxCommand | 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
- command:38d8a29868fb9c1b: StepEnd | SyntaxCommand | 1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

Sources:
{
  "citations": [
    {
      "uid": "pattern:1b094ff99868b9bf"
    },
    {
      "uid": "param:a451408923a8f77e"
    },
    {
      "uid": "pattern:7c3d986c253e049e"
    },
    {
      "uid": "pattern:ee35166ce594c73f"
    },
    {
      "uid": "program:a753c3945400cd54"
    },
    {
      "uid": "command:cab3de0e838c17dd"
    },
    {
      "uid": "command:a753c3945400cd54",
      "name": "orca",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:38d8a29868fb9c1b",
      "name": "StepEnd",
      "kind": "SyntaxCommand",
      "source": "1 Quickstart Guide / 1.7 Troubleshooting Problems in ORCA / 1.7.13 SCF Convergence Problems / ORCA_manual_6_1_0"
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
  }
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110408_3e5da39f/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110408_3e5da39f/answer.md
Question: %atom block syntax for isotope masses in ORCA, isotope substitution deuterium mass specification
Answer excerpt:
# ORCA manual KG answer

## Question

%atom block syntax for isotope masses in ORCA, isotope substitution deuterium mass specification

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [TemplateVariable] <atom> @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
S 0.0 0.0 0.0 NewECP "SDD" end

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] atom(s) @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
atom(s) | word<br>Integer | Rigid

## [SyntaxCommand] myGeom.MoveAtomToCenter() @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
**Syntax:**  
*geom.MoveAtomToCenter(atom serial nubmer);*

## [SyntaxParameter] atom list @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
The integer arguments after active are the numbers of the atoms to be contained in the region

## [SyntaxCommand] Constraint @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0
Added two new constraint types which keeps centers of mass fixed or keep complete groups of atoms rigid, see *Constraint* command.

## [SyntaxParameter] atom serial number @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
*atom serial number*: The serial number of the atom in the geometry.

**NOTE** Please remember that counting **starts with 0**

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 12
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- templatevar:27dfff4a042b549e
- param:b21b9212597519b2
- command:62c8988b8d2ca061
- param:bc92551c654dd204
- command:3677ab7adaf00725
- param:285241c382e7f14e
- templatevar:f735f8899c302e47: atom label | TemplateVariable | 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0
- command:6de15fe01fd9c723: !Mass2016 | SyntaxCommand | 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: atom
- matched: atom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- templatevar:27dfff4a042b549e: <atom>

### Related alternatives

- param:b21b9212597519b2: atom(s)
- command:62c8988b8d2ca061: myGeom.MoveAtomToCenter()
- param:bc92551c654dd204: atom list
- command:3677ab7adaf00725: Constraint

Sources:
{
  "citations": [
    {
      "uid": "templatevar:27dfff4a042b549e"
    },
    {
      "uid": "param:b21b9212597519b2"
    },
    {
      "uid": "command:62c8988b8d2ca061"
    },
    {
      "uid": "param:bc92551c654dd204"
    },
    {
      "uid": "command:3677ab7adaf00725"
    },
    {
      "uid": "param:285241c382e7f14e"
    },
    {
      "uid": "templatevar:f735f8899c302e47",
      "name": "atom label",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6de15fe01fd9c723",
      "name": "!Mass2016",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "atom"
    ],
    "matched": [
      "atom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "templatevar:27dfff4a042b549e",
      "name": "<atom>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0",
      "matched_literals": [
        "atom"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "param:b21b9212597519b2",
      "name": "atom(s)",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:62c8988b8d2ca061",
      "name": "myGeom.MoveAtomToCenter()",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:bc92551c654dd204",
      "name": "atom list",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:3677ab7adaf00725",
      "name": "Constraint",
      "kind": "SyntaxCommand",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110409_73de83d1/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110409_73de83d1/answer.md
Question: CPCM water solvent keyword syntax, DielectricConstant epsilon water, ! CPCM(water) and %cpcm block smd
Answer excerpt:
# ORCA manual KG answer

## Question

CPCM water solvent keyword syntax, DielectricConstant epsilon water, ! CPCM(water) and %cpcm block smd

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: dielectricconstant. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] CPCM @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
fepstype cpcm # Epsilon function type: cpcm, cosmo

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Apply perturbative solvent correction to IH-FSMR-CCSD excited states: Solvent effects can be approximated by a simple perturbative correction to the IH-FSMR-CCSD via ... The CPCM correction directly enters the H (1,1) I, the modified Hatree-Fock orbitals.
- [SyntaxCommand] !CPCM(water): !CPCM(water)
- [TemplateVariable] DTol: “DTol 1e-5” in the %mdci block.
- [SyntaxPattern] State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV): State Shift(Eh) Shift(eV) Shift(cm**-1) Shift(nm) E_FSMRCC(eV) E_FSMRCC+SHIFT(eV)
- [SyntaxPattern] Contributions of the 'fast' term to the solvent shift: Contributions of the 'fast' term to the solvent shift
- [SyntaxPattern] CPCM MODEL: CPCM MODEL
- [SyntaxCommand] ! aug-cc-pVDZ IH-FSMR-CCSD: ! aug-cc-pVDZ IH-FSMR-CCSD
- [TemplateVariable] IH-FSMR-CCSD: All the keywords controlling the IH-FSMR-CCSD are similar to STEOM-CCSD.
...CONTENT_TRUNCATED...
ommand] !CPCM(water) @ 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
!CPCM(water)

## [SyntaxOption] solvent @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0
solvent | "water" | # Solvent name (for C-PCM)

## [SyntaxCommand] ! CPCM(solvent) @ 2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0
The C-PCM model can be used via  
! CPCM(solvent)

## [SyntaxCommand] !CPCM(solvent) @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.18 Non-adiabatic coupling matrix elements / ORCA_manual_6_1_0
if !CPCM(solvent) is chosen in the main input

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 10
- item_count: 8
- evidence_path_count: 4
- section_group_count: 5

## Citations

- concept:bac42d30d6424923
- section:1b712c853a293802
- command:e25658c37cbf8f65
- option:cb536c8fd095555b
- command:c54ea3e3bce46336
- command:cce74249e9a9b437
- command:230d88a7085028e6: ! aug-cc-pVDZ IH-FSMR-CCSD | SyntaxCommand | 5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0
- command:d805c46a16e9c5dc: !CPCM(ethanol) | SyntaxCommand | 5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: cpcm, dielectricconstant, cpcmwater, solvent
- matched: cpcmwater, cpcm, solvent
- missing: dielectricconstant
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- command:e25658c37cbf8f65: !CPCM(water)
- concept:bac42d30d6424923: CPCM
- command:c54ea3e3bce46336: ! CPCM(solvent)
- section:1b712c853a293802: Same-section syntax evidence

Sources:
{
  "citations": [
    {
      "uid": "concept:bac42d30d6424923"
    },
    {
      "uid": "section:1b712c853a293802"
    },
    {
      "uid": "command:e25658c37cbf8f65"
    },
    {
      "uid": "option:cb536c8fd095555b"
    },
    {
      "uid": "command:c54ea3e3bce46336"
    },
    {
      "uid": "command:cce74249e9a9b437"
    },
    {
      "uid": "command:230d88a7085028e6",
      "name": "! aug-cc-pVDZ IH-FSMR-CCSD",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:d805c46a16e9c5dc",
      "name": "!CPCM(ethanol)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.10 Excited States via STEOM-CCSD / 5.10.8 Solvation (Experimental) / ORCA_manual_6_1_0"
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
      "cpcm",
      "dielectricconstant",
      "cpcmwater",
      "solvent"
    ],
    "matched": [
      "cpcmwater",
      "cpcm",
      "solvent"
    ],
    "missing": [
      "dielectricconstant"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "command:e25658c37cbf8f65",
      "name": "!CPCM(water)",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcmwater"
      ]
    },
    {
      "uid": "concept:bac42d30d6424923",
      "name": "CPCM",
      "kind": "Concept",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.8 Complete Keyword List for the %cpcm Block / ORCA_manual_6_1_0",
      "matched_literals": [
        "cpcm"
      ]
    },
    {
      "uid": "command:c54ea3e3bce46336",
      "name": "! CPCM(solvent)",
      "kind": "SyntaxCommand",
      "source": "2 Essential Calculation Elements / 2.13 Implicit Solvation / 2.13.1 The Conductor-like Polarizable Continuum Model (C-PCM) / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:1b712c853a293802",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "5 Spectroscopy and Properties / 5.11 Excited States via IH-FSMR-CCSD / 5.11.3 Solvation Correction / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110416_a018927e/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110416_a018927e/answer.md
Question: %atom block NewMass syntax to change atom mass for isotope effect, example input
Answer excerpt:
# ORCA manual KG answer

## Question

%atom block NewMass syntax to change atom mass for isotope effect, example input

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: newmass. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The first method is to assign a specific atom to a specific fragment by placing (n) directly... @ 2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.1 Fragments defined on Input File / ORCA_manual_6_1_0
The first method is to assign a specific atom to a specific fragment by placing (n) directly...

Related or per-literal evidence (must not be combined into the requested structure):

## [TemplateVariable] <atom> @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
S 0.0 0.0 0.0 NewECP "SDD" end

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxOption] ActiveAtoms @ 6 Multiscale Simulations / 6.1 Overview on ORCA's Multiscale Implementation / 6.1.3 QM and Active Region Definition / ORCA_manual_6_1_0
ActiveAtoms {0:5 16 21:30} end # ranges of atoms (range defined via start:end)

## [SyntaxOption] QMAtoms @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.1 Additive QMMM / ORCA_manual_6_1_0
QMAtoms {0 1 2 27 28} end

## [UseCase] For example, if in the previous case example the oxygen atom is manually assigned to fragment... @ 2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0
For example, if in the previous case example the oxygen atom is manually assigned to fragment...

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:c0792ce53dee7215
- templatevar:27dfff4a042b549e
- pattern:1bba026a60dd5e39
- option:3e40654cf16b6f27
- option:63281f941eced0b7
- usecase:7fb78ea4ab571fec
- usecase:950e35ceb473f3b8: Be atom example | UseCase | 3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.5 A simple Example_ Be Ground State / ORCA_manual_6_1_0
- templatevar:ed89a60cb9ea46e9: rigid atom list | TemplateVariable | 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: atom, newmass
- matched: atom
- missing: newmass
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:27dfff4a042b549e: <atom>
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern
- usecase:7fb78ea4ab571fec: For example, if in the previous case example the oxygen atom is manually assigned to fragment...
- usecase:950e35ceb473f3b8: Be atom example

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:c0792ce53dee7215"
    },
    {
      "uid": "templatevar:27dfff4a042b549e"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "option:3e40654cf16b6f27"
    },
    {
      "uid": "option:63281f941eced0b7"
    },
    {
      "uid": "usecase:7fb78ea4ab571fec"
    },
    {
      "uid": "usecase:950e35ceb473f3b8",
      "name": "Be atom example",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.5 A simple Example_ Be Ground State / ORCA_manual_6_1_0"
    },
    {
      "uid": "templatevar:ed89a60cb9ea46e9",
      "name": "rigid atom list",
      "kind": "TemplateVariable",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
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
      "atom",
      "newmass"
    ],
    "matched": [
      "atom"
    ],
    "missing": [
      "newmass"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "templatevar:27dfff4a042b549e",
      "name": "<atom>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0",
      "matched_literals": [
        "atom"
      ]
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:7fb78ea4ab571fec",
      "name": "For example, if in the previous case example the oxygen atom is manually assigned to fragment...",
      "kind": "UseCase",
      "source": "2 Essential Calculation Elements / 2.18 Fragment Specification / 2.18.2 Automatic Fragmentation / ORCA_manual_6_1_0"
    },
    {
      "uid": "usecase:950e35ceb473f3b8",
      "name": "Be atom example",
      "kind": "UseCase",
      "source": "3 Model Chemistries / 3.14 Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS_ORMAS) / 3.14.5 A simple Example_ Be Ground State / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110605_e3b0fb1b/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110605_e3b0fb1b/answer.md
Question: isotopic mass change atom block mass specification for frequency thermochemistry isotope effect vibration
Answer excerpt:
# ORCA manual KG answer

## Question

isotopic mass change atom block mass specification for frequency thermochemistry isotope effect vibration

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [TemplateVariable] <atom> @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
S 0.0 0.0 0.0 NewECP "SDD" end

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] atom(s) @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
atom(s) | word<br>Integer | Rigid

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxParameter] atom list @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
The integer arguments after active are the numbers of the atoms to be contained in the region

## [SyntaxCommand] Constraint @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0
Added two new constraint types which keeps centers of mass fixed or keep complete groups of atoms rigid, see *Constraint* command.

## [TemplateVariable] atom label @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0
Examples use atom labels C, O, H, and P in AddGTO/NewGTO/NewAuxJKGTO snippets.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- templatevar:27dfff4a042b549e
- param:b21b9212597519b2
- pattern:1bba026a60dd5e39
- param:bc92551c654dd204
- command:3677ab7adaf00725
- templatevar:f735f8899c302e47
- pattern:da422b9d35790bf1: ORCA coordinate input block | SyntaxPattern | 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
- pattern:b6a6415e622b9aff: Cartesian coordinate input | SyntaxPattern | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: atom
- matched: atom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- templatevar:27dfff4a042b549e: <atom>

### Related alternatives

- param:b21b9212597519b2: atom(s)
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern
- param:bc92551c654dd204: atom list
- command:3677ab7adaf00725: Constraint

Sources:
{
  "citations": [
    {
      "uid": "templatevar:27dfff4a042b549e"
    },
    {
      "uid": "param:b21b9212597519b2"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "param:bc92551c654dd204"
    },
    {
      "uid": "command:3677ab7adaf00725"
    },
    {
      "uid": "templatevar:f735f8899c302e47"
    },
    {
      "uid": "pattern:da422b9d35790bf1",
      "name": "ORCA coordinate input block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b6a6415e622b9aff",
      "name": "Cartesian coordinate input",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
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
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "atom"
    ],
    "matched": [
      "atom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "templatevar:27dfff4a042b549e",
      "name": "<atom>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0",
      "matched_literals": [
        "atom"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "param:b21b9212597519b2",
      "name": "atom(s)",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:bc92551c654dd204",
      "name": "atom list",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:3677ab7adaf00725",
      "name": "Constraint",
      "kind": "SyntaxCommand",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110607_749d5f02/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110607_749d5f02/answer.md
Question: freq block temperature pressure T P thermochemistry Gibbs free energy correction options
Answer excerpt:
# ORCA manual KG answer

## Question

freq block temperature pressure T P thermochemistry Gibbs free energy correction options

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: correction. This is identity coverage, not a completeness/correctness decision.

Same-section conceptual context (interpretation only; it does not establish or fill any missing literal):

## [Conceptual context] The use of vibrational frequency calculations is fairly simple: @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
The use of vibrational frequency calculations is fairly simple:

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxCommand] ! Freq @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0
! AnFreq # or just ``! Freq''

## [SyntaxBlock] %FREQ @ 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
%FREQ

## [SyntaxCommand] !BP86 Freq @ 8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0
!BP86 Freq

## [SyntaxCommand] !def2-SVP Opt Freq @ 5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0
!def2-SVP Opt Freq

## [SyntaxPattern] %freq XTBVPT2 False end @ 5 Spectroscopy and Properties / 5.18 Vibrational Spectroscopy / 5.18.2 Overtones, Combination Bands and Near IR Spectra via NEARIR / ORCA_manual_6_1_0
%freq XTBVPT2 False end

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- workflowstep:8b638ffb520d16f1
- command:ba28612b2c09d451
- block:bb2095243d57b0bf
- command:3092f000a0c8ab5f
- command:9451f4dd14b598c2
- pattern:75e41e19accab328
- command:73657df2dca5dbff: !BP86 | SyntaxCommand | 3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0
- pattern:891287490b572656: %freq QuasiRRHO false / CutOffFreq <value> / end | SyntaxPattern | 4 Structure and Reactivity / 4.8 Thermochemistry / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: freq, correction
- matched: freq
- missing: correction
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- block:bb2095243d57b0bf: %FREQ
- command:3092f000a0c8ab5f: !BP86 Freq
- command:ba28612b2c09d451: ! Freq
- command:9451f4dd14b598c2: !def2-SVP Opt Freq

Sources:
{
  "citations": [
    {
      "uid": "workflowstep:8b638ffb520d16f1"
    },
    {
      "uid": "command:ba28612b2c09d451"
    },
    {
      "uid": "block:bb2095243d57b0bf"
    },
    {
      "uid": "command:3092f000a0c8ab5f"
    },
    {
      "uid": "command:9451f4dd14b598c2"
    },
    {
      "uid": "pattern:75e41e19accab328"
    },
    {
      "uid": "command:73657df2dca5dbff",
      "name": "!BP86",
      "kind": "SyntaxCommand",
      "source": "3 Model Chemistries / 3.4 Density Functional Theory (DFT) / 3.4.3 Gradient Corrected Functionals_ (meta-)GGAs / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:891287490b572656",
      "name": "%freq QuasiRRHO false / CutOffFreq <value> / end",
      "kind": "SyntaxPattern",
      "source": "4 Structure and Reactivity / 4.8 Thermochemistry / ORCA_manual_6_1_0"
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
      "freq",
      "correction"
    ],
    "matched": [
      "freq"
    ],
    "missing": [
      "correction"
    ],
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
      "uid": "command:3092f000a0c8ab5f",
      "name": "!BP86 Freq",
      "kind": "SyntaxCommand",
      "source": "8 Workflows and Automatization / 8.3 More Details on Compound / 8.3.1 Commands / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:ba28612b2c09d451",
      "name": "! Freq",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / ORCA_manual_6_1_0",
      "matched_literals": [
        "freq"
      ]
    },
    {
      "uid": "command:9451f4dd14b598c2",
      "name": "!def2-SVP Opt Freq",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.6 Excited States via RPA, CIS, TD-DFT and SF-TDA / 5.6.16 Excited State Geometry Optimization / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110625_2495b061/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110625_2495b061/answer.md
Question: M atom mass isotope percentage atom block geometry mass modification AlsoMass NewMass
Answer excerpt:
# ORCA manual KG answer

## Question

M atom mass isotope percentage atom block geometry mass modification AlsoMass NewMass

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: partial; missing: alsomass, newmass. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [TemplateVariable] <atom> @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
S 0.0 0.0 0.0 NewECP "SDD" end

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxPattern] Manage_Colvar Define 2 Angle Atom 0 Atom 1 Atom 2 @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
Example block: 'Manage_Colvar Define 2 Angle Atom 0 Atom 1 Atom 2'.

## [SyntaxOption] QMAtoms @ 6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.1 Additive QMMM / ORCA_manual_6_1_0
QMAtoms {0 1 2 27 28} end

## [TemplateVariable] atom label @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0
Examples use atom labels C, O, H, and P in AddGTO/NewGTO/NewAuxJKGTO snippets.

## [SyntaxPattern] ORCA coordinate input block @ 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
* xyz 0 1 ... *

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 16
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- templatevar:27dfff4a042b549e
- pattern:1bba026a60dd5e39
- pattern:42cf438c06dd7c8e
- option:63281f941eced0b7
- templatevar:f735f8899c302e47
- pattern:da422b9d35790bf1
- pattern:b6a6415e622b9aff: Cartesian coordinate input | SyntaxPattern | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0
- command:bd0a337ca157fb10: Manage_Colvar | SyntaxCommand | 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.5 Discussion of Features / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: partial
- reason: some_requested_literals_are_missing
- requested: alsomass, newmass, atom
- matched: atom
- missing: alsomass, newmass
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- templatevar:27dfff4a042b549e: <atom>
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern
- pattern:42cf438c06dd7c8e: Manage_Colvar Define 2 Angle Atom 0 Atom 1 Atom 2
- option:63281f941eced0b7: QMAtoms

Sources:
{
  "citations": [
    {
      "uid": "templatevar:27dfff4a042b549e"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "pattern:42cf438c06dd7c8e"
    },
    {
      "uid": "option:63281f941eced0b7"
    },
    {
      "uid": "templatevar:f735f8899c302e47"
    },
    {
      "uid": "pattern:da422b9d35790bf1"
    },
    {
      "uid": "pattern:b6a6415e622b9aff",
      "name": "Cartesian coordinate input",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:bd0a337ca157fb10",
      "name": "Manage_Colvar",
      "kind": "SyntaxCommand",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.5 Discussion of Features / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 16,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "partial",
    "reason": "some_requested_literals_are_missing",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "alsomass",
      "newmass",
      "atom"
    ],
    "matched": [
      "atom"
    ],
    "missing": [
      "alsomass",
      "newmass"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "templatevar:27dfff4a042b549e",
      "name": "<atom>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0",
      "matched_literals": [
        "atom"
      ]
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:42cf438c06dd7c8e",
      "name": "Manage_Colvar Define 2 Angle Atom 0 Atom 1 Atom 2",
      "kind": "SyntaxPattern",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "option:63281f941eced0b7",
      "name": "QMAtoms",
      "kind": "SyntaxOption",
      "source": "6 Multiscale Simulations / 6.2 Multiscale Simulations of molecular systems / 6.2.1 Additive QMMM / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110643_c3d84695/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110643_c3d84695/answer.md
Question: %atom block list of options percent atom block section documentation
Answer excerpt:
# ORCA manual KG answer

## Question

%atom block list of options percent atom block section documentation

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.

Direct evidence for the complete requested literal set:

## [TemplateVariable] <atom> @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0
S 0.0 0.0 0.0 NewECP "SDD" end

Related or per-literal evidence (must not be combined into the requested structure):

## [SyntaxParameter] atom(s) @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
atom(s) | word<br>Integer | Rigid

## [SyntaxPattern] ORCA Cartesian coordinate input pattern @ 1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0
```\n! HF DEF2-SVP\n* XYZ 0 1\nO 0.0000 0.0000 0.0626\nH -0.7920 0.0000 -0.4973\nH 0.7920 0.0000 -0.4973\n*\n```

## [SyntaxParameter] atom list @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0
The integer arguments after active are the numbers of the atoms to be contained in the region

## [SyntaxCommand] Constraint @ 7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0
Added two new constraint types which keeps centers of mass fixed or keep complete groups of atoms rigid, see *Constraint* command.

## [TemplateVariable] atom label @ 2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.7 Assigning or Adding Basis Functions to Individual Atoms / ORCA_manual_6_1_0
Examples use atom labels C, O, H, and P in AddGTO/NewGTO/NewAuxJKGTO snippets.

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 13
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- templatevar:27dfff4a042b549e
- param:b21b9212597519b2
- pattern:1bba026a60dd5e39
- param:bc92551c654dd204
- command:3677ab7adaf00725
- templatevar:f735f8899c302e47
- pattern:da422b9d35790bf1: ORCA coordinate input block | SyntaxPattern | 5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0
- pattern:b6a6415e622b9aff: Cartesian coordinate input | SyntaxPattern | 3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: direct
- reason: one_item_covers_all_requested_literals
- requested: atom
- matched: atom
- missing: none
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Direct exact evidence

- templatevar:27dfff4a042b549e: <atom>

### Related alternatives

- param:b21b9212597519b2: atom(s)
- pattern:1bba026a60dd5e39: ORCA Cartesian coordinate input pattern
- param:bc92551c654dd204: atom list
- command:3677ab7adaf00725: Constraint

Sources:
{
  "citations": [
    {
      "uid": "templatevar:27dfff4a042b549e"
    },
    {
      "uid": "param:b21b9212597519b2"
    },
    {
      "uid": "pattern:1bba026a60dd5e39"
    },
    {
      "uid": "param:bc92551c654dd204"
    },
    {
      "uid": "command:3677ab7adaf00725"
    },
    {
      "uid": "templatevar:f735f8899c302e47"
    },
    {
      "uid": "pattern:da422b9d35790bf1",
      "name": "ORCA coordinate input block",
      "kind": "SyntaxPattern",
      "source": "5 Spectroscopy and Properties / 5.19 Anharmonic Analysis and Vibrational Corrections using VPT2_GVPT2 and orca__vpt2 / 5.19.1 Vibrational corrections of molecular properties using VPT2 / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:b6a6415e622b9aff",
      "name": "Cartesian coordinate input",
      "kind": "SyntaxPattern",
      "source": "3 Model Chemistries / 3.21 Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) / 3.21.1 A Simple MR-EOM-CC Calculation / ORCA_manual_6_1_0"
    }
  ],
  "manual_source_versions": [
    "ORCA_manual_6_1_0"
  ],
  "version_evidence": [],
  "stats": {
    "source_count": 13,
    "item_count": 8,
    "evidence_path_count": 4,
    "section_group_count": 6
  },
  "literal_match": {
    "status": "direct",
    "reason": "one_item_covers_all_requested_literals",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "atom"
    ],
    "matched": [
      "atom"
    ],
    "missing": [],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [
    {
      "uid": "templatevar:27dfff4a042b549e",
      "name": "<atom>",
      "kind": "TemplateVariable",
      "source": "2 Essential Calculation Elements / 2.7 Basis Sets / 2.7.5 Effective Core Potentials / ORCA_manual_6_1_0",
      "matched_literals": [
        "atom"
      ]
    }
  ],
  "related_evidence": [
    {
      "uid": "param:b21b9212597519b2",
      "name": "atom(s)",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1bba026a60dd5e39",
      "name": "ORCA Cartesian coordinate input pattern",
      "kind": "SyntaxPattern",
      "source": "1 Quickstart Guide / 1.5 Hello water! Your first ORCA calculation / ORCA_manual_6_1_0"
    },
    {
      "uid": "param:bc92551c654dd204",
      "name": "atom list",
      "kind": "SyntaxParameter",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.6 Command List / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:3677ab7adaf00725",
      "name": "Constraint",
      "kind": "SyntaxCommand",
      "source": "7 Molecular Dynamics / 7.1 Ab initio Molecular Dynamics / 7.1.2 Changes in ORCA 4.2 (Aug 2019) / ORCA_manual_6_1_0"
    }
  ]
}


## output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110833_dfd8b290/answer.md

Literature/reference evidence retained by the candidate workflow
Source: output/candidate_run_para-substituted_benzyl_chloride_20260910_190321_b9ae551a/artifacts/evidence/kg_queries/20260910_110833_dfd8b290/answer.md
Question: %isotopes block isotope substitution mass vibrational frequency
Answer excerpt:
# ORCA manual KG answer

## Question

%isotopes block isotope substitution mass vibrational frequency

## Answer

Manual source version(s): ORCA_manual_6_1_0

The manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.

Exact canonical literal coverage: missing; missing: isotopes. This is identity coverage, not a completeness/correctness decision.

Related or per-literal evidence (must not be combined into the requested structure):

## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0
No complete input template is stored for this section; the following are literal, same-section fragments and must not be treated as a complete input.

- [workflow] Table 4.6: Simple input keywords for vibrational frequency calculation: Table 4.6: Simple input keywords for vibrational frequency calculation
- [SyntaxOption] Mass2016: Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes instead of atomic weights
- [SyntaxOption] T: TABLE[H | - | one electron matrix] :: HMO | - | one electron matrix in MO basis ; S | - | overlap matrix ; T | - | kinetic energy matrix
- [SyntaxOption] Temp: Temp 298.15 # run the thermochemistry calculations at user-defined temperatures (max 16 temperatures, separated by ',')
- [SyntaxOption] QRRHORefFreq: QRRHORefFreq 25 # reference frequency used in the QuasiRRHO in cm-1 default value is 100 from original paper
- [SyntaxOption] QuasiRRHO: QuasiRRHO true # Evaluate Vibrational Entropy with Quasi-Rigid Rotor Harmonic Oscillator
- [TemplateVariable] Temp: Temp 298.15 # run the thermochemistry calculations at user-defined temperatures (max 16 temperatures, separated by ',')
T 290, 292, 295 # same as Temp
- [SyntaxOpti

## [SyntaxOption] Mass2016 @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0
Mass2016 | Use the latest (2016) atomic masses of the most abundant or most stable isotopes
...CONTENT_TRUNCATED...
ain element.

## [SyntaxPattern] Non-standard isotope or nuclear charge statement @ 2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.3 Special definitions / ORCA_manual_6_1_0
Non-standard isotopes or nuclear charges are specified with the statements "M = …" and "Z = …", respectively, after the atomic coordinate definition.

## [SyntaxOption] ist @ 5 Spectroscopy and Properties / 5.21 Nuclear Magnetic Resonance (NMR) Parameters / 5.21.2 NMR Spin-Spin Coupling Constants / ORCA_manual_6_1_0
using the ist flag

## [FileType] .hess file @ 4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.2 Scaling factors for computed frequencies / ORCA_manual_6_1_0
After that, a .hess file can be found on disk. This file contains a line with the frequency scaling factor... then, running orca_vib is required: orca_vib myjob_scaled_freq.hess

## Evidence boundary

This KG output is ORCA/manual/method guidance unless supported by parsed ORCA outputs.

## Retrieval stats

- source_count: 14
- item_count: 8
- evidence_path_count: 4
- section_group_count: 6

## Citations

- section:cf8403c4f0d291a0
- option:5e46804b01ff8e3b
- command:6de15fe01fd9c723
- pattern:1a0c573bd3c12605
- option:e5a93371cfc7eab4
- filetype:bf1c3a15ac56c12d
- block:bb2095243d57b0bf: %FREQ | SyntaxBlock | 2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0
- command:4509dd8d760bcf9f: ! HF pcSseg-1 Mass2016 Bohrs | SyntaxCommand | 5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0

## Manual source versions

- ORCA_manual_6_1_0

## Exact canonical literal coverage

- status: missing
- reason: no_requested_literal_has_an_exact_canonical_match
- requested: isotopes
- matched: none
- missing: isotopes
- boundary: Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness.

### Related alternatives

- option:5e46804b01ff8e3b: Mass2016
- command:6de15fe01fd9c723: !Mass2016
- section:cf8403c4f0d291a0: Same-section syntax evidence
- pattern:1a0c573bd3c12605: Non-standard isotope or nuclear charge statement

Sources:
{
  "citations": [
    {
      "uid": "section:cf8403c4f0d291a0"
    },
    {
      "uid": "option:5e46804b01ff8e3b"
    },
    {
      "uid": "command:6de15fe01fd9c723"
    },
    {
      "uid": "pattern:1a0c573bd3c12605"
    },
    {
      "uid": "option:e5a93371cfc7eab4"
    },
    {
      "uid": "filetype:bf1c3a15ac56c12d"
    },
    {
      "uid": "block:bb2095243d57b0bf",
      "name": "%FREQ",
      "kind": "SyntaxBlock",
      "source": "2 Essential Calculation Elements / 2.10 Details on the Numerical Integration Grids / 2.10.6 Changing TD-DFT, CP-SCF and Hessian Grids / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:4509dd8d760bcf9f",
      "name": "! HF pcSseg-1 Mass2016 Bohrs",
      "kind": "SyntaxCommand",
      "source": "5 Spectroscopy and Properties / 5.23 Spin-rotation Constants / ORCA_manual_6_1_0"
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
    "status": "missing",
    "reason": "no_requested_literal_has_an_exact_canonical_match",
    "basis": "exact_canonical_literal_identity",
    "requested": [
      "isotopes"
    ],
    "matched": [],
    "missing": [
      "isotopes"
    ],
    "boundary": "Direct requires one canonical graph item to cover every requested literal; separate items are not combined. This does not certify answer correctness."
  },
  "direct_evidence": [],
  "related_evidence": [
    {
      "uid": "option:5e46804b01ff8e3b",
      "name": "Mass2016",
      "kind": "SyntaxOption",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0"
    },
    {
      "uid": "command:6de15fe01fd9c723",
      "name": "!Mass2016",
      "kind": "SyntaxCommand",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.1 Mass dependencies / ORCA_manual_6_1_0"
    },
    {
      "uid": "section:cf8403c4f0d291a0",
      "name": "Same-section syntax evidence",
      "kind": "Section",
      "source": "4 Structure and Reactivity / 4.7 Vibrational Frequencies / 4.7.4 Frequencies keyword list / ORCA_manual_6_1_0"
    },
    {
      "uid": "pattern:1a0c573bd3c12605",
      "name": "Non-standard isotope or nuclear charge statement",
      "kind": "SyntaxPattern",
      "source": "2 Essential Calculation Elements / 2.2 Input of Coordinates / 2.2.3 Special definitions / ORCA_manual_6_1_0"
    }
  ]
}

