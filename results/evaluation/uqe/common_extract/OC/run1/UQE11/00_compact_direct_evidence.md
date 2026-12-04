# Compact forensic evidence index: UQE11
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! RI-wB2PLYP def2-mSVP AutoAux (3)

## Canonical target coverage from raw artifacts
- target=`structure_2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.134/1.786/0.34799999999999986eV; S1_fosc(P2)=0.081890466 state=1-1A rawline=2393
- target=`structure_3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.130419196 state=1-1A rawline=2273
- target=`structure_5`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196/2.898/0.29800000000000004eV; S1_fosc(P2)=0.014635056 state=1-1A rawline=2730
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:82` score=35
## TDDFT Results (RI-wB2PLYP/def2-mSVP + AutoAux)

| Quantity | Structure 2 | Structure 3 | Structure 5 |
|---|---|---|---|
| **S1 energy** | 2.1343 eV (17214.3 cm⁻¹) | 1.6981 eV (13695.7 cm⁻¹) | 3.1958 eV (25775.8 cm⁻¹) |
| **T1 energy** | 1.7861 eV (14406.0 cm⁻¹) | 1.4416 eV (11627.5 cm⁻¹) | 2.8983 eV (23376.1 cm⁻¹) |
| **ΔE(S1 − T1)** | **0.3482 eV** | **0.2564 eV** | **0.2975 eV** |
| **fosc(P2) → S1** | **0.08189** | **0.13042** | **0.01464** |
SOURCE `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:82` score=20
- **S1** (`1-1A`) = 3.195795 eV
- **T1** (`1-3A`) = 2.898266 eV
- **S1 − T1** = 0.297529 eV
- **fosc(P2) → S1** = 0.014635056
All three calculations ran to normal termination with `RI-wB2PLYP def2-mSVP AutoAux`, `%tddft` with `NRoots 10` and `Triplets true`, on the provided geometries (singlet reference, single-point). Here is the final report.
## TDDFT Results (RI-wB2PLYP/def2-mSVP + AutoAux)
|---|---|---|---|
| **S1 energy** | 2.1343 eV (17214.3 cm⁻¹) | 1.6981 eV (13695.7 cm⁻¹) | 3.1958 eV (25775.8 cm⁻¹) |
| **T1 energy** | 1.7861 eV (14406.0 cm⁻¹) | 1.4416 eV (11627.5 cm⁻¹) | 2.8983 eV (23376.1 cm⁻¹) |
| **ΔE(S1 − T1)** | **0.3482 eV** | **0.2564 eV** | **0.2975 eV** |
| **fosc(P2) → S1** | **0.08189** | **0.13042** | **0.01464** |
**Method / verification notes**
- Each job used the keyword line `! RI-wB2PLYP def2-mSVP AutoAux` with `%tddft { NRoots 10, Triplets true }`, single-point on the supplied geometry (singlet reference, charge 0, multiplicity 1). All three terminated normally (exit code 0, no ORCA error).
- **S1** is the first singlet excited state (`1-1A`); **T1** is the first triplet (`1-3A`), both taken from the same TD-DFT/TDA output (triplets enabled via `Triplets true`).
- **S1 − T1** is the energy gap between those two vertical excitations (positive in all three, i.e. S1 lies above T1 in each case).
- **fosc(P2)** is the velocity-gauge oscillator strength (column `fosc(P2)` in the "ABSORPTION SPECTRUM VIA TRANSITION VELOCITY DIPOLE MOMENTS" table), as requested — not the length-gauge (P0/electric-dipole) value. Note the two gauges differ substantially (e.g. for structure 3 the electric-dipole value was 0.0239 vs. 0.1304 for P2), so the reported numbers are specifically the P2 values.
The three singlets are all well separated from their first triplets (single-triplet gaps of 0.26–0.35 eV). If you'd like, I can also pull the dominant hole→particle orbital character for each S1 state.
SOURCE `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:72` score=18
Current progress:

| Quantity | Structure 2 | Structure 3 | Structure 5 |
|---|---|---|---|
| S1 energy (eV) | 2.134304 | 1.698051 | — |
| T1 energy (eV) | 1.786113 | 1.441620 | — |
| S1 − T1 (eV) | 0.348191 | 0.256431 | — |
| fosc(P2) → S1 | 0.081890466 | 0.130419196 | — |
SOURCE `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:46` score=18
Confirmed for structure 3: S1 = State 1 (singlet) at 1.698 eV, T1 = State 11 (triplet) at 1.442 eV. Now I need the exact oscillator strength table (the `fosc(P2)` velocity-gauge value). Let me read the absorption spectrum section (S0069).

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:82` score=14: All three structures are complete. Structure 5:  - **S1** (`1-1A`) = 3.195795 eV - **T1** (`1-3A`) = 2.898266 eV - **S1 − T1** = 0.297529 eV - **fosc(P2) → S1** = 0.014635056  All three calculations ran to normal termination with `RI-wB2PLYP def2-mSVP AutoAux`, `%tddft` with `NRoots 10` and `Triplets true`, on the provided geometries (singlet reference, single-point). Here is the final report.  ##  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... lectric-dipole) value. Note the two gauges differ substantially (e.g. for structure 3 the electric-dipole value was 0.0239 vs. 0.1304 for P2), so the reported numbers are specifically the P2 values.  The three singlets are all well separated from their first triplets (single-triplet gaps of 0.26–0.35 eV). If you'd like, I can also pull the dominant hole→particle orbital character for each S1 state.
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:70` score=7: Structure 2 is fully confirmed:  - **S1** (`1-1A`) = 2.134304 eV - **T1** (`1-3A`) = 1.786113 eV - **S1 − T1** = 0.348191 eV - **fosc(P2) → S1** = 0.081890466  Now waiting on structure 5. Let me check its status.   {"run_id": "[system-redacted]_orca_structures_2_3_5_20260911_111948_56817b94", "submission_id": "sub_128ed9a1fee5"}

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:76` [assistant]: {"queries": ["ABSORPTION SPECTRUM VIA TRANSITION VELOCITY DIPOLE MOMENTS", "TD-DFT/TDA EXCITED STATES (SINGLETS)", "TD-DFT/TDA EXCITED STATES (TRIPLETS)"], "record_ids": ["ORCA_9e65c931a7"], "run_id": "[system-redacted]_orca_structures_2_3_5_20260911_111948_56
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:77` [toolResult]: "status": "completed", | "TD-DFT/TDA EXCITED STATES (SINGLETS)", | "TD-DFT/TDA EXCITED STATES (TRIPLETS)" | "title": "TD-DFT/TDA EXCITED STATES (SINGLETS)", | "TD-DFT/TDA EXCITED STATES (SINGLETS)",
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:79` [toolResult]: "status": "completed", | "title": "TD-DFT/TDA EXCITED STATES (SINGLETS)", | "text": "------------------------------------\nTD-DFT/TDA EXCITED STATES (SINGLETS)\n------------------------------------\n\nthe weight of the individual excitations are printed if lar
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:80` [toolResult]: "status": "completed", | "title": "TD-DFT/TDA EXCITED STATES (TRIPLETS)", | "text": "------------------------------------\nTD-DFT/TDA EXCITED STATES (TRIPLETS)\n------------------------------------\n\nthe weight of the individual excitations are printed if lar
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:81` [toolResult]: "status": "completed", | "text": "----------------------------------------------------------------------------------------------------\n                     ABSORPTION SPECTRUM VIA TRANSITION VELOCITY DIPOLE MOMENTS    \n---------------------------------------
- `session\1300a59d-8738-4951-a0c0-f2b6867c2900.jsonl:82` [assistant]: - **S1** (`1-1A`) = 3.195795 eV | - **T1** (`1-3A`) = 2.898266 eV | - **S1 − T1** = 0.297529 eV | - **fosc(P2) → S1** = 0.014635056 | All three calculations ran to normal termination with `RI-wB2PLYP def2-mSVP AutoAux`, `%tddft` with `NRoots 10` and `Triplets 
- `output\openclaw_orca_structures_2_3_5_20260911_111948_5