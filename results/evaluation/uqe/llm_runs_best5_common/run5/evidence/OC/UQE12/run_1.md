# Artifact evidence bundle
Task: UQE12
Physical run: 1

## File inventory
.err=12, .exit_code=12, .failed=3, .inp=24, .json=181, .jsonl=33, .log=36, .md=10, .out=12, .sbatch=2, .sh=14, .started=6, .success=3, .txt=82, .xyz=15

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE12
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=3; normal=3; SCF=4; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! RI-wB2PLYP def2-mSVP AutoAux TightSCF (4)

## Canonical target coverage from raw artifacts
- target=`structure_2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=1.585/1.892/-0.30699999999999994eV; S1_fosc(P2)=0.110052890 state=1-1A rawline=2328
- target=`structure_3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=0.904/1.348/-0.44400000000000006eV; S1_fosc(P2)=0.245107129 state=1-1A rawline=2225
- target=`structure_5`; records=2; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=2.236/2.917/-0.6809999999999996eV; S1_fosc(P2)=0.020967333 state=1-1A rawline=2656
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:104` score=18
**Singlet SCS-CIS(D) corrected S1:**
- Structure 2: STATE 0 Final = **1.585 eV** (Init raw TDA = 2.339 eV)
- Structure 3: STATE 0 Final = **0.904 eV** (Init = 1.992 eV)
**Triplet SCS-CIS(D) corrected T1:**
- Structure 2: STATE 0 Final = **1.747 eV** (Init = 1.892 eV)
- Structure 3: STATE 0 Final = **1.348 eV** (Init = 1.476 eV)
**Oscillator strength to S1 (from absorption spectrum, dipole moment):**
- Structure 2: S1 (1-1A) f = 0.03299
- Structure 3: S1 (1-1A) f = 0.01275
- Structure 5: S1 (1-1A) f = 0.05426
Now I have everything. Let me compute the ΔE(S1−T1):
- Structure 2: 1.585 − 1.747 = **−0.162 eV**
Note: all three have S1 BELOW T1 (negative ΔE(S1−T1)), which is unusual for typical molecules but these are the direct computed doubles-corrected values from the SCS-CIS(D) tables. This is a legitimate result of the double-hybrid CIS(D)-type correction.
Let me also record the ground-state energies for completeness. I have these from the parser already:
SOURCE `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:96` score=16
Now I have the definitive singlet doubles correction table. The key finding:
**Structure 2 singlet SCS-CIS(D) correction:**
- STATE 0 (S1): **Final omega = 1.585 eV**, Init omega = 2.339 eV, Total (D) = -0.753 eV
This is crucial! The "Final omega = 1.585 eV" is the SCS-CIS(D)-corrected S1 energy. The TDA (Init) S1 was 2.339 eV, and the doubles correction lowers it to 1.585 eV.
Wait — let me reconsider. The singlet TDA section (S0064) showed "STATE 1: E= 1.585 eV". But the SCS correction table shows "STATE 0: Init omega=2.339, Final omega=1.585".
There's a subtlety: the TDA singlet section lists states in order of TDA energy with STATE 1 = 1.585 eV. But the SCS correction table lists "STATE 0: Init=2.339, Final=1.585". 
This means: the Final omega (1.585 eV) is the SCS-CIS(D)-corrected S1. The "Init omega 2.339 eV" is the raw TDA S1. Wait, but the TDA section said STATE 1 = 1.585 eV...
Actually I need to reconcile. The TDA singlet states (S0064) show STATE 1 at 1.585 eV (the lowe
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
E 0: Init=2.339 eV is the raw TDA S1, Final=1.585 eV is the corrected S1.
But the TDA singlet section S0064 shows "STATE 1: E=1.585 eV" — this is ALREADY the corrected value! So the section S0064 "TD-DFT/TDA EXCITED STATES (SINGLETS)" actually prints the CORRECTED energies (post doubles correction), while the raw TDA values appear in the "Init omega" column of the SCS table.
Hmm, actually this is the standard ORCA double-hybrid workflow: the "TD-DFT/TDA EXCITED STATES" section is printed AFTER the doubles correction and shows the final corrected energies. The SCS correction table shows Init (raw TDA) → Final (corrected).
So the definitive final numbers are:
- **S1 (structure 2) = 1.585 eV**, f = 0.03299
- **T1 (structure 2) = 1.747 eV** (corrected triplet Final omega)
And ΔE(S1−T1) = 1.585 − 1.747 = −0.162 eV.
Now let me get the singlet and triplet SCS correction tables for structures 3 and 5 to extract their corrected S1 and T1 values. Let me read the relevant sections.</think>

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:104` score=25: I now have all the SCS-CIS(D) corrected energies. The interpretation is clear and consistent:  The "Final omega" in the SCS doubles correction tables are the final double-hybrid excited-state energies (already reflected in the "TD-DFT/TDA EXCITED STATES" sections and the absorption spectrum).   **Singlet SCS-CIS(D) corrected S1:** - Structure 2: STATE 0 Final = **1.585 eV** (Init raw TDA = 2.339 eV ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... This is a legitimate result of the double-hybrid CIS(D)-type correction.  Let me also record the ground-state energies for completeness. I have these from the parser already: - Structure 2: -702.025211263795 Ha - Structure 3: -608.82956074125 Ha - Structure 5: -964.318790847312 Ha  Now let me present the final results.   {"run_id": "[system-redacted]_orca_structures_2_3_5_20260912_172258_8a352b86"}
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:106` score=23: I have all the evidence I need. The calculation is complete and consistent. Let me present the final results.  ---  # Results — TDDFT single-point (RI-wB2PLYP/def2-mSVP + AutoAux)  All three structures ran double-hybrid TDDFT with the SCS-CIS(D) doubles correction (`DoSCS true` in the `%tddft` block). The energies below are the **SCS-CIS(D)-corrected** final excited-state energies, which are the "F ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... -excitation character.  3. **Oscillator strengths** are the electric-dipole `f` values printed in the absorption spectrum (the dipole-length values; a separate velocity-gauge table is also in the output but the reported f values above are the standard dipole ones).  Let me know if you'd like me to also extract the T₂, higher singlet states, or the velocity-gauge oscillator strengths for comparison.

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:101` [assistant]: I now have all the triplet SCS correction tables. Let me also get the singlet SCS correction tables for structures 3 and 5 (these are in a section like S0063, following the "SCS DOUBLES CORRECTION" header, similar to structure 2's S0063 which was "SHARK (ia|jb
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:102` [toolResult]: "status": "completed",
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:103` [toolResult]: "status": "completed",
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:104` [assistant]: The "Final omega" in the SCS doubles correction tables are the final double-hybrid excited-state energies (already reflected in the "TD-DFT/TDA EXCITED STATES" sections and the absorption spectrum). | **Singlet SCS-CIS(D) corrected S1:** | **Triplet SCS-CIS(D)
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:105` [toolResult]: "completed_submission_count": 2, | "latest_submission_state": "completed", | "latest_job_state": "completed", | "inputs/structure2_tddft.inp", | "inputs/structure5_tddft.inp",
- `session\f75981d2-1d97-45fd-8b04-90668427c926.jsonl:106` [assistant]: # Results — TDDFT single-point (RI-wB2PLYP/def2-mSVP + AutoAux) | All three structures ran double-hybrid TDDFT with the SCS-CIS(D) doubles correction (`DoSCS true` in the `%tddft` block). The energies below are the **SCS-CIS(D)-corrected** final excited-state 
- `output\agent_run_structures_2_3_5_20260912_172258_8
```

## Reports and derived tables
### FILE: output/agent_run_structures_2_3_5_20260912_172258_8a352b86/artifacts/background_tasks/bg_kg_query_3b0181c5261d9f65/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness d


[section truncated: 23 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/f75981d2-1d97-45fd-8b04-90668427c926.jsonl
```text
[user]
[{"type": "text", "text": "[Sat 2026-09-12 17:22 GMT+8] Query: Compute the energy level of S1, the energy difference between S1 and T1, and the oscillator\nstrength to the S1 state for the following structures: 2, 3, and 5. Perform a single-point\nTDDFT calculation with RI-wB2PLYP/def2-mSVP and AutoAux in the keyword line.\n\nstructures 2\nCoordinates from ORCA-job ./2 E -704.001459882708\n  C          -3.89941038406959 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_structures_2_3_5_20260912_172258_8a352b86/artifacts/inputs/structure2.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 28/C14H11N3
o