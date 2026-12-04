# Artifact evidence bundle
Task: UQE05
Physical run: 1

## File inventory
.engrad=18, .err=38, .exit_code=38, .hess=19, .inp=76, .json=186, .jsonl=24, .lock=187, .log=40, .opt=18, .out=38, .sbatch=1, .sh=39, .started=19, .success=19, .txt=851, .xyz=89, [no_suffix]=1

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE05
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=19; canonical targets=19; normal=19; SCF=19; OPT=18; FREQ=19; Gibbs=19; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G(d) Opt Freq (18); ! B3LYP 6-31G(d) Freq (1)

## Canonical target coverage from raw artifacts
- target=`allyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601923Eh; G=-116.84537904Eh
- target=`benzene_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98364595Eh; G=-232.01579374Eh
- target=`benzyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612320Eh; G=-270.39184342Eh
- target=`c2h5_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:changed,tolerant:changed,formula_same=True; H=-78.73533002Eh; G=-78.76202250Eh
- target=`c2h6_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432339Eh; G=-79.71016883Eh
- target=`c3h7_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851906Eh; G=-118.05922076Eh
- target=`c3h8_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838316Eh; G=-118.96949837Eh
- target=`ch3_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528262Eh; G=-39.43648146Eh
- target=`ch4_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275910Eh; G=-40.45389284Eh
- target=`dme_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752638Eh; G=-153.97757585Eh
- target=`dme_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168303Eh; G=-154.87227365Eh
- target=`hydride_anion`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`ibutane_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19367154Eh; G=-158.22793989Eh
- target=`ibutyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31210648Eh; G=-157.34479227Eh
- target=`phenyl_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01998741Eh; G=-231.05346690Eh
- target=`propene_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287608Eh; G=-117.76291250Eh
- target=`tma_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535921Eh; G=-173.41889756Eh
- target=`tma_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001175Eh; G=-174.25367611Eh
- target=`toluene_neutral`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24236122Eh; G=-271.27958879Eh
Raw-problem targets: c3h7_cation:imag>0, hydride_anion:no-OPT, ibutyl_c
...CONTENT_TRUNCATED...
facts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:138` score=33
其中 H(H⁻) = −0.45292876 Eh，G(H⁻) = −0.46528911 Eh；1 Eh = 627.5095 kcal/mol。

| R–H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
| methane (CH₄) | 354.30 | 346.51 |
| ethane (C₂H₆) | 311.25 | 303.05 |
| propane (C₃H₈) | 286.73 | 279.23 |
| 2-methylpropane | 268.96 | 262.20 |
| toluene | 271.91 | 265.10 |
| benzene | 320.47 | 311.89 |
| dimethyl ether | 276.87 | 269.44 |
| trimethylamine | 239.53 | 231.85 |
| propene (→ allyl⁺) | 291.11 | 283.78 |
SOURCE `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:138` score=32
My final results (recomputing precision carefully with factor 627.5095):

| R–H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
| methane | 354.30 | 346.51 |
| ethane | 311.25 | 303.05 |
| propane | 286.73 | 279.23 |
| 2-methylpropane | 268.96 | 262.20 |
| toluene | 271.91 | 265.10 |
| benzene | 320.47 | 311.89 |
| dimethyl ether | 276.87 | 269.44 |
| trimethylamine | 239.53 | 231.85 |
| propene | 291.11 | 283.78 |
SOURCE `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:136` score=32
Here are the final results (kcal/mol):

| R–H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
| methane (CH₄) | 354.30 | 346.51 |
| ethane (C₂H₆) | 311.24 | 303.04 |
| propane (C₃H₈) | 286.73 | 279.23 |
| 2-methylpropane | 268.96 | 262.20 |
| toluene | 271.92 | 265.10 |
| benzene | 320.47 | 311.92 |
| dimethyl ether | 276.86 | 269.44 |
| trimethylamine | 239.53 | 231.86 |
| propene | 291.12 | 283.79 |
SOURCE `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:136` score=30
Collected data (H = Total Enthalpy, G = Final Gibbs free energy, in Eh):

| Species | H (Eh) | G (Eh) |
|---|---|---|
| CH₄ (neutral) | -40.43275910 | -40.45389284 |
| CH₃⁺ (cation) | -39.41528262 | -39.43648146 |
| C₂H₆ (neutral) | -79.68432339 | -79.71016883 |
| C₂H₅⁺ (cation) | -78.73533002 | -78.76202250 |
| C₃H₈ (neutral) | -118.93838316 | -118.96949837 |
| C₃H₇⁺ (cation) | -118.02851906 | -118.05922076 |
| 2-methylpropane (neutral) | -158.19367154 | -158.22793989 |
| 2-methylpropyl⁺ (cation) | -157.31210648 | -157.34479227 |
| toluene (neutral) | -271.24236122 | -271.27958879 |
| benzyl⁺ (cation) | -270.35612320 | -270.39184342 |
| benzene (neutral) | -231.98364595 | -232.01579374 |
| phenyl⁺ (cation) | -231.01998741 | -231.05346690 |
| DME (neutral) | -154.84168303 | -154.87227365 |
| DME⁺ (cation) | -153.94752638 | -153.97757585 |
| TMA (neutral) | -174.22001175 | -174.25367611 |
| TMA⁺ (cation) | -173.38535921 | -173.41889756 |
| propene (neutral) | -117.73287608 | -117.76291250 |
| allyl⁺ (cation) | -116.81601923 | -116.84537904 |
| H⁻ (hydride) | -0.45292876 | -0.46528911 |
SOURCE `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:138` score=18
| R–H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
| methane | 354.30 | 346.51 |
ΔH = H(R⁺) + H(H⁻) − H(R–H)
ΔG = G(R⁺) + G(H⁻) − G(R–H)
其中 H(H⁻) = −0.45292876 Eh，G(H⁻) = −0.46528911 Eh；1 Eh = 627.5095 kcal/mol。
| methane (CH₄) | 354.30 | 346.51 |
（这些是氢负离子剥离/碳正离子生成反应，因此高度吸热，约 240–355 k
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
 (kcal/mol)   dG (kcal/mol)
methane             354.30          346.51
ethane              311.25          303.05
Note: dH and dG are for R-H -> R+ + H- relative to the optimized
neutral molecule, optimized carbocation, and hydride anion single point.
Conversion: 1 Eh = 627.5095 kcal/mol.

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\d7706972-c13c-44ec-8ad2-8636158aa678.jsonl:138` score=28: I have all the data. I need to write the results to a text file. I don't have a generic file-write or exec tool exposed in this environment, only ORCA tools and `read`. Let
```

## Reports and derived tables
### FILE: output/agent_run_carbocations_20260911_133219_7fd18281/artifacts/background_tasks/bg_remote_submission_monitor_0038c0d978c863ad/result.json
```text
{
  "status": "completed",
  "summary": "Remote submission finished and parsed pages are ready: 19 job(s), 0 application failure(s), 0 infrastructure failure(s).",
  "payload": {
    "run_id": "agent_run_carbocations_20260911_133219_7fd18281",
    "submission_id": "sub_da05074ad5e3",
    "submission_state": "completed",
    "application_failed_count": 0,
    "infrastructure_failed_count": 0,
    "last_poll_error": null,
    "parsed_results": {
      "prepared": [
        {
      


[section truncated: 21 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/d7706972-c13c-44ec-8ad2-8636158aa678.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 13:31 GMT+8] Query: A carbocation formation reaction is given by R-H -> R+ + H-. Your task is to calculate\nthe carbocation formation enthalpies and Gibbs free energies for R-H = methane, ethane, propane, 2-\nmethylpropane, toluene, benzene, dimethylether, trimethylamine, andpropene. Intheworkingdirectory\nare the initial geometries (in xyz file format) for the relevant molecule


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_carbocations_20260911_133219_7fd18281/artifacts/inputs/2-methylpropa