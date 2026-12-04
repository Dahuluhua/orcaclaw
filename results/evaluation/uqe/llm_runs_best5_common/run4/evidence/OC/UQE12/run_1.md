# Artifact evidence bundle
Task: UQE12
Physical run: 1

## File inventory
.err=12, .exit_code=12, .failed=3, .inp=24, .json=105, .jsonl=19, .lock=107, .log=22, .md=3, .out=12, .sbatch=2, .sh=14, .started=6, .success=3, .txt=68, [no_suffix]=1

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE12
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=3; normal=3; SCF=4; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! RI-wB2PLYP def2-mSVP AutoAux TightSCF (4)

## Canonical target coverage from raw artifacts
- target=`structure_2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.135/1.787/0.34799999999999986eV; S1_fosc(P2)=0.081708783 state=1-1A rawline=2287
- target=`structure_3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.130439348 state=1-1A rawline=2154
- target=`structure_5`; records=2; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196/2.898/0.29800000000000004eV; S1_fosc(P2)=0.014659475 state=1-1A rawline=2634
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:67` score=39
Single-point vertical excitation energies at the supplied geometries. S1 = lowest singlet (`1-1A`), T1 = lowest triplet (`1-3A`). The S1–T1 gap is the adiabatic-free vertical singlet–triplet splitting ΔE(S1−T1).

| Structure | S1 energy | S1–T1 gap | f(S1) |
|-----------|-----------|-----------|-------|
| **2** | 2.135 eV (580.6 nm) | 0.349 eV | 0.0444 |
| **3** | 1.698 eV (730.1 nm) | 0.257 eV | 0.0240 |
| **5** | 3.196 eV (387.9 nm) | 0.298 eV | 0.0776 |
SOURCE `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:67` score=18
I have all the data. The states are labeled `0-1A` (ground), `1-3A` (T1), `1-1A` (S1). Let me record the values:
**Structure 2:**
- S1 (1-1A) = 2.135271 eV, f = 0.044428873
- T1 (1-3A) = 1.786551 eV
- S1–T1 = 2.135271 − 1.786551 = 0.34872 eV
**Structure 3:**
- S1 (1-1A) = 1.698221 eV, f = 0.023963647
- T1 (1-3A) = 1.441564 eV
- S1–T1 = 0.256657 eV
**Structure 5:**
- S1 (1-1A) = 3.195935 eV, f = 0.077552024
- T1 (1-3A) = 2.898277 eV
- S1–T1 = 0.297658 eV
The data is complete and consistent. Here is the report.
Single-point vertical excitation energies at the supplied geometries. S1 = lowest singlet (`1-1A`), T1 = lowest triplet (`1-3A`). The S1–T1 gap is the adiabatic-free vertical singlet–triplet splitting ΔE(S1−T1).
| Structure | S1 energy | S1–T1 gap | f(S1) |
|-----------|-----------|-----------|-------|
| **2** | 2.135 eV (580.6 nm) | 0.349 eV | 0.0444 |
**Structure 2** (C₁₄H₁₁N₃, 116 e⁻, E₀ = −702.0050 Ha)
- T1 (`1-3A`): 1.787 eV (14409.5 cm⁻¹)
- S1 (`1-1A`): 2.135 eV (17222.1 cm⁻¹), **f = 0.04443**
- S1–T1 gap = **0.349 eV**
**Structure 3** (C₁₃H₁₀N₂, 102 e⁻, E₀ = −608.8004 Ha)
- T1 (`1-3A`): 1.442 eV (11627.0 cm⁻¹)
- S1 (`1-1A`): 1.698 eV (13697.1 cm⁻¹), **f = 0.02396**
- S1–T1 gap = **0.257 eV**
**Structure 5** (C₁₈H₁₃N₅, 156 e⁻, E₀ = −964.2835 Ha)
- T1 (`1-3A`): 2.898 eV (23376.2 cm⁻¹)
- S1 (`1-1A`): 3.196 eV (25777.0 cm⁻¹), **f = 0.07755**
- S1–T1 gap = **0.298 eV**
### Notes
- All three jobs terminated normally (exit code 0).
- The `triplet` keyword in the initial submission was corrected to `triplets` (ORCA 6.0 plural form) after the first failed attempt; results above are from the corrected runs.
- All S1 states are dark-to-weak absorbers (low oscillator strength); structure 5's S1 is the brightest of the three at f ≈ 0.078.
- These are single-point vertical excitations at the supplied (previously optimized) geometries; the S1–T1 values are vertical singlet–triplet energy differences, not relaxed/adiabatic gaps.
SOURCE `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:39` score=16
The three single-point TDDFT jobs (RI-wB2PLYP/def2-mSVP/AutoAux, singlet + triplet roots) for structures 2, 3, and 5 have been submitted to the remote Slurm queue and are uploading. I'll report the S1 energy, S1–T1 gap, and S1 oscillator strength once the results come back.
SOURCE `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:27` score=14
For the input, I'll write geometry directly into the ORCA input (avoiding the XYZ parsing issue). Since the calculation is a singl
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
9516331      0.22970703988160      0.11327830016807\nN          -5.61821435684972     -0.40351427035697      1.00013075016876\n*"}

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:67` score=14: I have all the data. The states are labeled `0-1A` (ground), `1-3A` (T1), `1-1A` (S1). Let me record the values:  **Structure 2:** - S1 (1-1A) = 2.135271 eV, f = 0.044428873 - T1 (1-3A) = 1.786551 eV - S1–T1 = 2.135271 − 1.786551 = 0.34872 eV  **Structure 3:** - S1 (1-1A) = 1.698221 eV, f = 0.023963647 - T1 (1-3A) = 1.441564 eV - S1–T1 = 0.256657 eV  **Structure 5:** - S1 (1-1A) = 3.195935 eV, f =  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... orm) after the first failed attempt; results above are from the corrected runs. - All S1 states are dark-to-weak absorbers (low oscillator strength); structure 5's S1 is the brightest of the three at f ≈ 0.078. - These are single-point vertical excitations at the supplied (previously optimized) geometries; the S1–T1 values are vertical singlet–triplet energy differences, not relaxed/adiabatic gaps.
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:63` score=7: All three jobs completed normally. Now let me extract the electronic structure data (S1 energy, T1 energy, and S1 oscillator strength) for each structure.   {"run_id": "[system-redacted]_orca_structures_2_3_5_20260911_153019_11ad06f9", "record_id": "ORCA_d0fad5568b"} {"run_id": "[system-redacted]_orca_structures_2_3_5_20260911_153019_11ad06f9", "record_id": "ORCA_7850408bc5"} {"run_id": "[system-redacted]_orca_structures_2_3_5_20260911_153019_11ad06f9", "record_id": "ORCA_d4aac783a4"}

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:62` [toolResult]: "status": "completed", | "summary": "Remote submission is completed.", | "state": "completed", | "completed": 3 | "state": "completed",
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:63` [assistant]: All three jobs completed normally. Now let me extract the electronic structure data (S1 energy, T1 energy, and S1 oscillator strength) for each structure.
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:64` [toolResult]: "status": "completed", | "tool_status_completed_means": "fact_extraction_completed", | "does_not_establish": "source_calculation_completed_normally", | "reported_exit_code": 0, | "job_state": "completed",
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:65` [toolResult]: "status": "completed", | "tool_status_completed_means": "fact_extraction_completed", | "does_not_establish": "source_calculation_completed_normally", | "reported_exit_code": 0, | "job_state": "completed",
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:66` [toolResult]: "status": "completed", | "tool_status_completed_means": "fact_extraction_completed", | "does_not_establish": "source_calculation_completed_normally", | "reported_exit_code": 0, | "job_state": "completed",
- `session\a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl:67` [assistant]: I have all the data. The states are labeled `0-1A` (ground), `1-3A` (T1), `1-1A` (S1). Let me record the values: | - S1 (1-1A) = 2.135271 eV, f = 0.044428873 | - T1 (1-3A) = 1.786551 eV | - S1–T1 = 2.135271 − 1.786551 = 0.34872 eV | - S1 (1-1A) = 1.698221 eV, 
- `output\agent_run_structures_2_3_5_20260911_153019_11ad06f9\artifacts\remote\submissions\sub_b1ded7e9ca9a\submission_state.j
```

## Reports and derived tables
### FILE: output/agent_run_structures_2_3_5_20260911_153019_11ad06f9/artifacts/background_tasks/bg_kg_query_17b553a32476f025/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness d


[section truncated: 9 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/a8a2d6d8-d704-4717-a9ea-d70490dc107c.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 15:30 GMT+8] Query: Compute the energy level of S1, the energy difference between S1 and T1, and the oscillator\nstrength to the S1 state for the following structures: 2, 3, and 5. Perform a single-point\nTDDFT calculation with RI-wB2PLYP/def2-mSVP and AutoAux in the keyword line.\n\nstructures 2\nCoordinates from ORCA-job ./2 E -704.001459882708\n  C          -3.89941038406959 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_structures_2_3_5_20260911_153019_11ad06f9/artifacts/inputs/structure_2_tddft.inp | .inp | ! RI-wB2P