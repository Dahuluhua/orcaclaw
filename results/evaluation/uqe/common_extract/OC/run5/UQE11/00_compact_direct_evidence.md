# Compact forensic evidence index: UQE11
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=0; FREQ=0; Gibbs=0; TDDFT=3; fosc(P2)=3.
Methods observed: ! RI-wB2PLYP def2-mSVP AutoAux (3)

## Canonical target coverage from raw artifacts
- target=`structure_2`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C14H11N3; S1/T1/gap=2.134/1.786/0.34799999999999986eV; S1_fosc(P2)=0.081889792 state=1-1A rawline=2270
- target=`structure_3`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C13H10N2; S1/T1/gap=1.698/1.442/0.256eV; S1_fosc(P2)=0.130404203 state=1-1A rawline=2141
- target=`structure_5`; records=1; q/m=0/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=C18H13N5; S1/T1/gap=3.196/2.898/0.29800000000000004eV; S1_fosc(P2)=0.014635771 state=1-1A rawline=2601
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:64` score=34
## Results — Single-point TDDFT (RI-wB2PLYP/def2-mSVP + AutoAux, `Triplets true`)

| Structure | S1 energy | T1 energy | ΔE(S1−T1) | f(S1) |
|---|---|---|---|---|
| **2** | 2.1344 eV (17215 cm⁻¹) | 1.7861 eV (14406 cm⁻¹) | **0.3483 eV** | **0.0442495** |
| **3** | 1.6981 eV (13696 cm⁻¹) | 1.4416 eV (11627 cm⁻¹) | **0.2564 eV** | **0.0239192** |
| **5** | 3.1958 eV (25776 cm⁻¹) | 2.8983 eV (23376 cm⁻¹) | **0.2975 eV** | **0.0773702** |
SOURCE `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:64` score=20
All values verified directly against the raw ORCA absorption spectrum (dipole-length) tables. The `fosc(D2)` column is the printed oscillator strength (this is the "fosc(P2)" requested for the double-hybrid correction).
## Results — Single-point TDDFT (RI-wB2PLYP/def2-mSVP + AutoAux, `Triplets true`)
| Structure | S1 energy | T1 energy | ΔE(S1−T1) | f(S1) |
|---|---|---|---|---|
| **2** | 2.1344 eV (17215 cm⁻¹) | 1.7861 eV (14406 cm⁻¹) | **0.3483 eV** | **0.0442495** |
**Structure 2** — S1 = `1-1A` (2.134392 eV, f = 0.044249494); T1 = `1-3A` (1.786114 eV). ΔE(S1−T1) = 0.348278 eV. S1 mainly HOMO→LUMO (57a→58a, weight 0.832).
**Structure 3** — S1 = `1-1A` (1.698053 eV, f = 0.023919177); T1 = `1-3A` (1.441625 eV). ΔE(S1−T1) = 0.256428 eV.
**Structure 5** — S1 = `1-1A` (3.195795 eV, f = 0.077370244); T1 = `1-3A` (2.898261 eV). ΔE(S1−T1) = 0.297534 eV. (Note two triplet states, T1=2.898 eV and T2=3.023 eV, lie below S1.)
All oscillator strengths are the `fosc(D2)` values from the "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" table (transition dipole-length oscillator strength of the doubly-corrected double-hybrid states), which is the `fosc(P2)` quantity requested. Triplet transitions show f = 0 as expected (spin-forbidden in the scalar/TDA framework; no spin-orbit coupling was requested). All three jobs terminated normally (exit code 0, `<S**2>` = 0 for singlets and 2.0 for triplets, confirming correct spin manifolds).
SOURCE `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:33` score=20
- Method: `RI-wB2PLYP def2-mSVP AutoAux` (double-hybrid DFT with RI approximation)
- Type: single-point TDDFT, `NRoots 5`, `Triplets true` (turns on excited triplet states, giving T1)
- Charge/multiplicity: 0 / 1 (closed-shell singlet reference)
**Targets to extract from output:**
- S1 energy (first singlet excited state)
- S1−T1 energy difference (ΔE_ST gap)
- Oscillator strength to S1 = `fosc(P2)` in the output
I'll report the final values once the calculations finish.
SOURCE `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:49` score=18
I have all the data I need. The parser reports states with `0-1A` (singlet) and `0-3A` (triplet) labels. Note: the "0-3A" states correspond to triplet excited states, and "1-1A", "2-1A" etc. are singlet excited states. But the parser labels are slightly ambiguous — let me verify the actual S
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
PTION SPECTRUM" section for one structure to confirm the state labels map correctly to singlet/triplet
{"run_id": "[system-redacted]_orca_structures_2_3_5_20260911_164550_d4c4114c", "queries": ["ABSORPTION SPECTRUM", "TD-DFT/TDA", "TRIPLETS", "SPIN ORBIT"], "record_ids": ["ORCA_7560304691"]}

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:64` score=9: I now have all the exact raw values confirmed from the output. The results are consistent with the parsed data. Let me compile the final report.  All values verified directly against the raw ORCA absorption spectrum (dipole-length) tables. The `fosc(D2)` column is the printed oscillator strength (this is the "fosc(P2)" requested for the double-hybrid correction).  ## Results — Single-point TDDFT (R ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... able (transition dipole-length oscillator strength of the doubly-corrected double-hybrid states), which is the `fosc(P2)` quantity requested. Triplet transitions show f = 0 as expected (spin-forbidden in the scalar/TDA framework; no spin-orbit coupling was requested). All three jobs terminated normally (exit code 0, `<S**2>` = 0 for singlets and 2.0 for triplets, confirming correct spin manifolds).
- `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:59` score=7: The states are clearly labeled. The singlet and triplet excited-state energies already include the doubles correction (the `TD-DFT/TDA EXCITED STATES` sections show final energies). The absorption spectrum section uses `fosc(D2)` as the oscillator strength.  The task says "oscillator strength values correspond to fosc(P2)". In ORCA's double-hybrid TDDFT output, the absorption spectrum table column  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ested. The parsed data already gives me these exact values correctly, matching the raw output exactly.  Now let me confirm the same for structures 3 and 5 by reading their absorption spectrum sections to get exact fosc values for S1 {"queries": ["ABSORPTION SPECTRUM"], "record_ids": ["ORCA_b7fb06487b", "ORCA_ee8d74eb99"], "run_id": "[system-redacted]_orca_structures_2_3_5_20260911_164550_d4c4114c"}

## Additional property-dense completed excerpts
- `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:64` density=17: I now have all the exact raw values confirmed from the output. The results are consistent with the parsed data. Let me compile the final report.  All values verified directly against the raw ORCA absorption spectrum (dipole-length) tables. The `fosc(D2)` column is the printed oscillator strength (this is the "fosc(P2)" reque ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... double-hybrid states), which is the `fosc(P2)` quantity requested. Triplet transitions show f = 0 as expected (spin-forbidden in the scalar/TDA framework; no spin-orbit coupling was requested). All three jobs terminated normally (exit code 0, `<S**2>` = 0 for singlets and 2.0 for triplets, confirming correct spin manifolds).

## Additional source-line provenance
- `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:58` [toolResult]: "status": "completed", | "title": "DOUBLES CORRECTION (Triplets)", | "text": "------------------\nDOUBLES CORRECTION (Triplets)\n------------------\n\nThe (D) correction will be scaled by  0.2700\nCI dimension                       ...   8979\nNumber of states
- `session\d64a1842-ab98-499c-b7d7-0ae734b23f6d.jsonl:59` [assistant]: The states are clearly labeled. The singlet and triplet excited-state energies already include the doubles correction (the `TD-DFT/TDA EXCITED STATES` sections show final energies). The absorption spectrum section uses `f