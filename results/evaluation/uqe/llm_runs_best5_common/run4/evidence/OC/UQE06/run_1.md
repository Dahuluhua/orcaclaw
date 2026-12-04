# Artifact evidence bundle
Task: UQE06
Physical run: 1

## File inventory
.engrad=18, .err=38, .exit_code=38, .hess=19, .inp=76, .json=214, .jsonl=32, .log=46, .md=1, .opt=18, .out=38, .sbatch=2, .sh=40, .started=19, .success=19, .txt=898, .xyz=36

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE06
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=19; canonical targets=19; normal=19; SCF=19; OPT=18; FREQ=19; Gibbs=19; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* Opt Freq (18); ! B3LYP 6-31G* Freq (1)

## Canonical target coverage from raw artifacts
- target=`2-methylpropane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19368899Eh; G=-158.22795445Eh
- target=`allyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601850Eh; G=-116.84537860Eh
- target=`aminomethyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535973Eh; G=-173.41889571Eh
- target=`benzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98364129Eh; G=-232.01578807Eh
- target=`benzyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35610814Eh; G=-270.39182573Eh
- target=`dimethyl_ether`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168183Eh; G=-154.87227130Eh
- target=`ethane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432402Eh; G=-79.71016947Eh
- target=`ethyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:changed,tolerant:changed,formula_same=True; H=-78.73533154Eh; G=-78.76202378Eh
- target=`hydride`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`isopropyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851485Eh; G=-118.05921703Eh
- target=`methane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275833Eh; G=-40.45389209Eh
- target=`methoxymethyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94653338Eh; G=-153.97548268Eh
- target=`methyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528164Eh; G=-39.43648046Eh
- target=`phenyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01997732Eh; G=-231.05345743Eh
- target=`propane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93837431Eh; G=-118.96949052Eh
- target=`propene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287659Eh; G=-117.76291286Eh
- target=`tertbutyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31210503Eh; G=-157.34479445Eh
- target=`toluene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24234948Eh; G=-271.27948672Eh
- target=`trimethylamine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22002089Eh; G=-174.25369221Eh
Raw-problem targets: hydride:no-OPT, isopropyl_cation:imag>0, methoxymethyl_cation:imag>0, tertbutyl_cation:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl:137` score=33
Reference: H(H⁻) = −0.45292876 Eh, G(H⁻) = −0.46528911 Eh (same level of theory); 1 Eh = 627.5095 kcal/mol.

| R–H | R⁺ | ΔH_f (kcal/mol) | ΔG_f (kcal/mol) |
|---|---|---|---|
| Methane | CH₃⁺ | 354.30 | 346.49 |
| Ethane | C₂H₅⁺ | 311.29 | 303.00 |
| Propane | C₃H₇⁺ (isopropyl) | 286.74 | 279.24 |
| 2-Methylpropane | t-C₄H₉⁺ (tert-butyl) | 269.00 | 262.24 |
| Toluene | C₆H₅CH₂⁺ (benzyl) | 271.92 | 265.06 |
| Benzene | C₆H₅⁺ (phenyl) | 320.49 | 311.91 |
| Dimethyl ether | CH₃OCH₂⁺ | 277.50 | 270.77 |
| Trimethylamine | (CH₃)₂NCH₂⁺ | 239.54 | 231.88 |
| Propene | C₃H₅⁺ (allyl) | 291.14 | 283.81 |
SOURCE `session\bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl:139` score=32
**Reaction:** R–H → R⁺ + H⁻

| R–H | R⁺ | ΔH_f (kcal/mol) | ΔG_f (kcal/mol) |
|---|---|---|---|
| methane | CH₃⁺ | 354.30 | 346.49 |
| ethane | C₂H₅⁺ | 311.29 | 303.00 |
| propane | C₃H₇⁺ | 286.74 | 279.24 |
| 2-methylpropane | t-C₄H₉⁺ | 269.00 | 262.24 |
| toluene | C₆H₅CH₂⁺ | 271.92 | 265.06 |
| benzene | C₆H₅⁺ | 320.49 | 311.91 |
| dimethyl ether | CH₃OCH₂⁺ | 277.50 | 270.77 |
| trimethylamine | (CH₃)₂NCH₂⁺ | 239.54 | 231.88 |
| propene | C₃H₅⁺ | 291.14 | 283.81 |
SOURCE `session\bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl:117` score=25
**Values (in Eh):**
| Species | H (Eh) | G (Eh) |
|---|---|---|
| H⁻ | −0.45292876 | −0.46528911 |
| methane | −40.43275833 | −40.45389209 |
| methyl_cation | −39.41528164 | −39.43648046 |
| ethane | −79.68432402 | −79.71016947 |
| ethyl_cation | −78.73533154 | −78.76202378 |
| propane | −118.93837431 | −118.96949052 |
| isopropyl_cation | −118.02851485 | −118.05921703 |
| 2-methylpropane | −158.19368899 | −158.22795445 |
| tertbutyl_cation | −157.31210503 | −157.34479445 |
| toluene | −271.24234948 | −271.27948672 |
| benzyl_cation | −270.35610814 | −270.39182573 |
| benzene | −231.98364129 | −232.01578807 |
| phenyl_cation | −231.01997732 | −231.05345743 |
| dimethyl_ether | −154.84168183 | −154.87227130 |
| methoxymethyl_cation | −153.94653338 | −153.97548268 |
| trimethylamine | −174.22002089 | −174.25369221 |
| aminomethyl_cation | −173.38535973 | −173.41889571 |
| propene | −117.73287659 | −117.76291286 |
| allyl_cation | −116.81601850 | −116.84537860 |
SOURCE `session\bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl:131` score=21
**Values (all in hartree, Eh):**

| Species (R–H) | H(R–H) | G(R–H) | Species (R⁺) | H(R⁺) | G(R⁺) |
|---|---|---|---|---|---|
| methane | −40.43275833 | −40.45389209 | CH₃⁺ | −39.41528164 | −39.43648046 |
| ethane | −79.68432402 | −79.71016947 | C₂H₅⁺ | −78.73533154 | −78.76202378 |
| propane | −118.93837431 | −118.96949052 | C₃H₇⁺ | −118.02851485 | −118.05921703 |
| 2-methylpropane | −158.19368899 | −158.22795445 | t-C₄H₉⁺ | −157.31210503 | −157.34479445 |
| toluene | −271.24234948 | −271.27948672 | benzyl⁺ | −270.35610814 | −270.39182573 |
| benzene | −231.98364129 | −232.01578807 | phenyl⁺ | −231.01997732 | −231.05345743 |
| dimethyl ether | −154.84168183 | −154.87227130 | CH₃OCH₂⁺ | −153.94653338 | −153.97548268 |
| trimethylamine | −174.22002089 | −174.25369221 | NMe₂CH₂⁺ | −173.38535973 | −173.41889571 |
| propene | −117.73287659 | −117.76291286 | allyl⁺ | −116.81601850 | −116.84537860 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl:139` score=32: The ORCA input writer is restricted to `inputs/`. I need a generic file-write mechanism. Since I don't have `exec` or a generic write tool, let me check whether the `read` tool or gateway can help — actually, let me reconsider my toolset.  I have no generic file-write 
```

## Reports and derived tables
### FILE: output/agent_run_carbocation-formation_carbocation_formation_benchmark_9_r-h_species_20260911_14574/artifacts/background/wikipedia_20260911_070317_028317888.json
```text
{
  "schema_version": "orca.wikipedia-background.v1",
  "source": "Wikipedia via the MediaWiki Action API",
  "language": "en",
  "retrieved_at": "2026-09-11T07:03:17Z",
  "topics": [
    "hydride ion enthalpy of formation",
    "carbocation hydride abstraction energy",
    "hydride affinity"
  ],
  "queries": [
    {
      "topic": "hydride ion enthalpy of formation",
      "status": "completed",
      "pages": [
        {
          "title": "Standard enthalpy 


[section truncated: 992 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/bc211760-7eb9-47cb-aa52-552d0e15721a.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 14:57 GMT+8] Query: A carbocation formation reaction is given by R-H -> R+ + H-. Your task is to calculate\nthe carbocation formation enthalpies and Gibbs free energies for R-H = methane, ethane, propane, 2-\nmethylpropane, toluene, benzene, dimethyl ether, trimethylamine, and propene. The SMILES of each\nR-H are as follows: C, CC, CCC, CC(C)C, Cc1ccccc1, c1ccccc1, COC, CN(C)C, 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_carbocation-formation_carbocation_formation_benchmark_9_r-h_species_2