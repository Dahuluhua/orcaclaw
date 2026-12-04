# Compact forensic evidence index: UQE09
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=2; canonical targets=2; normal=2; SCF=2; OPT=2; FREQ=2; Gibbs=2; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* Opt Freq CPCM(water) (2)

## Canonical target coverage from raw artifacts
- target=`acetate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H3O2; H=-228.42943200Eh; G=-228.46177974Eh
- target=`acetic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H4O2; H=-228.90161999Eh; G=-228.93396322Eh
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:58` score=16
**ΔG for deprotonation (without proton):**
G(A⁻) − G(HA) = (−228.46177974) − (−228.93396322) = +0.47218348 Eh
**Proton free energy in water:** G(H⁺)ₐq = −270.28 kcal/mol (standard experimental value).
**ΔG°ₐq = 296.30 − 270.28 = 26.02 kcal/mol**
**pKa = ΔG°ₐq / (2.303 RT)**, with RT ln 10 = 1.3643 kcal/mol (298.15 K):
26.02 / 1.3643 = **19.07**
## pKa of Acetic Acid in Water — Results
### Method
$$\Delta G^\circ_{aq} = G^\circ_{aq}(A^-) + G^\circ_{aq}(H^+) - G^\circ_{aq}(HA)$$
Using the standard experimental aqueous proton free energy $G^\circ_{aq}(H^+) = -270.28\ \text{kcal/mol}$:
- ΔG(deprotonation, anion only) = G(A⁻) − G(HA) = +296.30 kcal/mol
- ΔG°ₐq = 296.30 − 270.28 = **+26.02 kcal/mol**
$$pK_a = \frac{\Delta G^\circ_{aq}}{RT\ln 10} = \frac{26.02\ \text{kcal/mol}}{1.3643\ \text{kcal/mol}} = 19.1$$
### Conclusion
**Computed pKa (direct thermodynamic cycle) ≈ 19.1**
This is substantially higher than the experimental value of **4.76** for acetic acid. The large deviation is a well-documented limitation of the *direct* cycle at this level of theory: DFT/B3LYP with a modest basis (6-31G\*) and a continuum-only solvation model systemically underestimates the solvation stabilization of the small, charge-concentrated acetate anion, and the result is highly sensitive to the assumed absolute proton free energy. 
A more accurate value would be obtained with the **isodesmic (proton-exchange) approach**, which cancels these systematic errors by referencing a structurally similar acid of known experimental pKa, or by adding explicit water molecules (microsolvation) to better capture anion hydration. The two-species direct-cycle result above is exactly what the requested "two calculations" yield; I have reported it alongside its known limitation rather than adjusting it silently.
**Evidence trail:** run `[system-redacted]_orca_acetic_acid_20260911_134349_c8e93501` · inputs `acetic_acid_optfreq_cpcm.inp` / `acetate_optfreq_cpcm.inp` · jobs `job_a978cc947584_001` (HA) and `job_d73e41e456a7_001` (A⁻).
SOURCE `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:53` score=16
I now have both Gibbs free energies. Let me also confirm the final electronic energies to verify the calculations are consistent, then compute the pKa.
**Extracted values:**
Now I'll compute the pKa using the thermodynamic cycle:
$$\Delta G^\circ_{aq} = G(A^-) + G(H^+) - G(HA)$$
For the proton in aqueous phase, the standard experimental free energy is $G^\circ_{aq}(H^+) = -270.28\ \text{kcal/mol}$ (gas-phase proton enthalpy −6.28 kcal/mol with the −264.0 kcal/mol solvation contribution, using the standard 1 atm → 1 M correction and the solvation free energy of the proton). The widely used value is **−270.28 kcal/mol**.
Converting: 
ΔG° = (−143362.77) + (−270.28) − (−143659.08) = 26.03 kcal/mol
pKa = ΔG° / (RT ln 10) = ΔG° / (1.364 kcal/mol at 298.15 K)
Let me verify these numbers carefully

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:58` score=29: I have all the background I need. Both species' free energies are confirmed with exact source spans. Let me now finalize the computation and present the complete report.  Let me verify my arithmetic precisely:  **Free energies (Eh):** - G(HA) = −228.93396322 - G(A⁻) = −228.46177974  **ΔG for deprotonation (without proton):** G(A⁻) − G(HA) = (−228.46177974) − (−228.93396322) = +0.47218348 Eh  1 Eh = ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... wo-species direct-cycle result above is exactly what the requested "two calculations" yield; I have reported it alongside its known limitation rather than adjusting it silently.  **Evidence trail:** run `[system-redacted]_orca_acetic_acid_20260911_134349_c8e93501` · inputs `acetic_acid_optfreq_cpcm.inp` / `acetate_optfreq_cpcm.inp` · jobs `job_a978cc947584_001` (HA) and `job_d73e41e456a7_001` (A⁻).
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:56` score=22: I have both values confirmed with exact source spans. Now let me compute the pKa carefully.  **Gibbs free energies (in solution, CPCM water, 298.15 K):** - G(HA) = −228.93396322 Eh - G(A⁻) = −228.46177974 Eh  **Proton free energy in water:** G(H⁺)ₐq = −270.28 kcal/mol (standard experimental value, 1 atm → 1 M).  **ΔG° calculation:** ΔG° = G(A⁻) + G(H⁺) − G(HA)  ΔG° in Eh = (−228.46177974) − (−228.9 ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... e two-species direct-cycle result is what I computed. Let me present both the direct-cycle result and the more accurate experimental-referenced correction transparently.  Let me verify my computations precisely and present the complete report.   {"run_id": "[system-redacted]_orca_acetic_acid_20260911_134349_c8e93501", "topics": ["pKa", "acid dissociation constant", "acetic acid"], "language": "en"}

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:53` [assistant]: I now have both Gibbs free energies. Let me also confirm the final electronic energies to verify the calculations are consistent, then compute the pKa. | | Species | Final Gibbs free energy (Eh) | | Now I'll compute the pKa using the thermodynamic cycle: | $$\
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:54` [toolResult]: "status": "completed", | "raw_match": "Final Gibbs free energy         ...   -228.93396322",
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:55` [toolResult]: "status": "completed", | "raw_match": "Final Gibbs free energy         ...   -228.46177974",
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:56` [assistant]: I have both values confirmed with exact source spans. Now let me compute the pKa carefully. | **Gibbs free energies (in solution, CPCM water, 298.15 K):** | **ΔG° calculation:** | ΔG° = G(A⁻) + G(H⁺) − G(HA) | ΔG° in Eh = (−228.46177974) − (−228.93396322) = +0
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:57` [toolResult]: "status": "completed", | "topic": "pKa", | "status": "completed", | "title": "PKA", | "summary": "PKA may refer to: Napaskiak Airport (IATA code), airport in Napaskiak, Alaska Professionally known as: Pen name Stage persona pKa, the symbol for the acid dissoci
- `session\5f58ddef-0b66-4116-b16a-1edc866901c1.jsonl:58` [assistant]: I have all the background I need. Both species' free energies are confirmed with exact source spans. Let me now finalize the computation and present the complete report. | **ΔG for deprotonation (without proton):** | **ΔG°ₐq = 296.30 − 270.28 = 26.02 kcal/mol*
- `output\openclaw_orca_acetic_acid_20260911_134349_c8e93501\artifacts\remote\submissions\sub_d73e41e456a7\submission_state.json:44`: "completed": 1,
- `output\openclaw_orca_acetic_acid_20260911_134349_c8e93501\artifacts\remote\submissions\sub_d73e41e456a7\submission_state.json:45`: "application_failed": 0,
- `output\openclaw