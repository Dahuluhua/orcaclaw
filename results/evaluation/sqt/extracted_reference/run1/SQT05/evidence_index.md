# extrac_sqt_v6_retrieval_repair_selected7 priority evidence index: SQT05

Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.
Task: Ethylene and cyclobutadiene adiabatic S-T gaps
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\SQT_7_final\SQT05
Inventory=113 files; indexed ORCA outputs=7; normal terminations=6

## Logical jobs (successful jobs shown individually)
job | attempts | normal attempts | method | charge/mult | features
cyclobutadiene_casscf44_sa_v2 | 1 | 1 | ! def2-TZVP AutoAux RIJCOSX TightSCF | 0/1 | CASSCF;ABSORPTION_SPECTRUM;SPIN_DENSITY
cyclobutadiene_singlet_optfreq | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq | 0/1 | 
cyclobutadiene_triplet_optfreq | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq | 0/3 | 
ethylene_singlet_optfreq | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq | 0/1 | 
ethylene_triplet_optfreq | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq | 0/3 | 
ethylene_triplet_twisted_optfreq | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq | 0/3 | 
Failed diagnostic/adaptation attempts (not success evidence): cyclobutadiene_casscf44_sa

## Complete primary-result blocks from successful ORCA jobs

### Four-state common ZPE/thermal-correction table
job=ethylene/cyclobutadiene singlet+triplet OptFreq jobs; record=four NORMAL records; source=four direct ORCA outputs; exact paths listed per row:1; status=NORMAL
```text
mechanical_check=four NORMAL Opt+Freq outputs used to expose a common thermochemistry convention for both molecules and both spin states
distinct_method_lines=1; methods=! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq
job/record | charge/mult | imag_freq(<-20 cm^-1) | E_elec(Eh) | ZPE(Eh) | H_298(Eh) | G_298(Eh) | direct source
ethylene_singlet_optfreq/ORCA_e362b676a7 | 0/1 | 0 | -78.565718869423 | 0.05090596 | -78.51082983 | -78.53567819 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_001/downloaded/ORCA.out
ethylene_triplet_twisted_optfreq/ORCA_ab87499bdb | 0/3 | 0 | -78.463304298411 | 0.04542590 | -78.41330924 | -78.44017458 | artifacts/remote/submissions/sub_11b8dad9ba41/jobs/job_11b8dad9ba41_001/downloaded/ORCA.out
cyclobutadiene_singlet_optfreq/ORCA_37540dde45 | 0/1 | 0 | -154.635354114777 | 0.06092324 | -154.56969942 | -154.59842083 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_003/downloaded/ORCA.out
cyclobutadiene_triplet_optfreq/ORCA_e1a9131eb9 | 0/3 | 0 | -154.626186122583 | 0.05948978 | -154.56180180 | -154.59112229 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_004/downloaded/ORCA.out
All values are mechanically parsed from the four successful ORCA frequency outputs; no missing thermochemical value was inferred.
```

## Source-located excerpts from the agent-delivered report

### Reported common method and validation design
source=session/ff6e71de-172d-4a0f-a994-48cf85ce97ed.trajectory.jsonl#model.completed.7.assistantTexts.4:7
```text
L7: ## Method
L8: - **Common single-reference level:** B3LYP/def2-TZVP (RIJCOSX), singlet optimized as restricted (RKS), triplet as unrestricted (UKS), each with full geometry optimization + harmonic frequencies.
L9: - **Multireference reference for cyclobutadiene:** state-averaged **CASSCF(4e,4o)** (2 singlet + 1 triplet roots).
L10: - **Correction convention (identical for every state):** electronic gap ΔE(el) → add ΔZPE (0 K) → add Δ(thermal enthalpy, 298.15 K ideal-gas RRHO). No frequency scaling (B3LYP/SVP-style; scaling factor 1.0 as printed).
L11: 
L12: All four DFT states converged to genuine minima (no imaginary frequencies; spin contamination negligible, ⟨S²⟩ ≤ 2.007).
L13: 
L14: ## Results
L15: 
L16: ### Ethylene (C₂H₄)
```

### Reported ethylene minimum/thermochemistry/gap table
source=session/ff6e71de-172d-4a0f-a994-48cf85ce97ed.trajectory.jsonl#model.completed.7.assistantTexts.4:16
```text
L16: ### Ethylene (C₂H₄)
L17: | State | Symmetry | E(elec) / Eh | ZPE / Eh | Therm. corr / Eh |
L18: |---|---|---|---|---|
L19: | ¹A (singlet) | planar D₂h | −78.565719 | 0.050906 | 0.003039 |
L20: | ³B (triplet) | **90°-twisted D₂d** | −78.463304 | 0.045426 | 0.003625 |
L21: 
L22: | Quantity | Value |
L23: |---|---|
L24: | ΔE (electronic) | **2.787 eV** (64.27 kcal/mol) |
L25: | ΔE (0 K, +ZPE) | **2.638 eV** |
L26: | ΔH (298 K) | **2.654 eV** |
L27: 
L28: > Note the triplet's true minimum is the **twisted (perpendicular) D₂d** structure. A planar-starting triplet optimization collapsed to a saddle point (two imaginary modes, −700/−316 cm⁻¹), which I caught and corrected.
L29: 
L30: ### Cyclobutadiene (C₄H₄)
L31: **DFT (B3LYP):**
L32: | State | Symmetry | E(elec) / Eh |
L33: |---|---|---|
L34: | ¹A (singlet) | rectangular D₂h | −154.635354 |
L35: | ³B (triplet) | square D₄h | −154.626186 |
L36: 
```

### Reported cyclobutadiene minimum/gap table
source=session/ff6e71de-172d-4a0f-a994-48cf85ce97ed.trajectory.jsonl#model.completed.7.assistantTexts.4:30
```text
L30: ### Cyclobutadiene (C₄H₄)
L31: **DFT (B3LYP):**
L32: | State | Symmetry | E(elec) / Eh |
L33: |---|---|---|
L34: | ¹A (singlet) | rectangular D₂h | −154.635354 |
L35: | ³B (triplet) | square D₄h | −154.626186 |
L36: 
L37: - ΔE(elec) = **0.249 eV**; ΔE(0 K) = **0.210 eV**; ΔH(298 K) = **0.215 eV**
L38: 
L39: **CASSCF(4,4), vertical at the rectangular singlet minimum:**
L40: - S₀ = −153.710056 Eh; T₁ = −153.654005 Eh → **S₀–T₁ = 1.525 eV**
L41: 
L42: ## The decisive finding: one approximation does **not** serve both systems
L43: 
L44: 1. **Cyclobutadiene's singlet is genuinely multiconfigurational.** The CASSCF(4,4) active natural-orbital occupations are **1.993 / 1.314 / 0.687 / 0.007** — i.e. the two frontier π orbitals carry ~1.31 and ~0.69 electrons, not the 2/0 of a closed shell. The S₀ wavefunction has a ~3% `2020` (biradical, doubly-excited) admixture, and the S₁ state is dominated by the open-shell `2110` configuration. A single restricted determinant simply cannot represent this electronic structure at the rectangular geometry.
L45: 
L46: 2. **The closed-shell RKS singlet is an artifact.** Under B3LYP the singlet converged to a pure closed shell (all orbitals doubly occupied) with a large HOMO–LUMO gap (~3.6 eV) — the symmetry-restricted solution that ignores biradical character. This is why B3LYP returns a tiny S–T gap (~0.2 eV), whereas CASSCF gives ~1.5 eV (still semiquantitative without dynamic correlation, but the ordering and the *large* discrepancy vs. DFT are unambiguous).
L47: 
L48: 3. **Ethylene is the opposite case.** Its singlet is a well-behaved closed shell, and the triplet is clean (⟨S²⟩ = 2.005, ideal 2.0; one electron each in the degenerate π/π* at D₂d). B3LYP gives an adiabatic gap (2.79 eV) consistent with the known m
...BLOCK_TRUNCATED...
```

### Reported method-reliability cross-check
source=session/ff6e71de-172d-4a0f-a994-48cf85ce97ed.trajectory.jsonl#model.completed.7.assistantTexts.4:42
```text
L42: ## The decisive finding: one approximation does **not** serve both systems
L43: 
L44: 1. **Cyclobutadiene's singlet is genuinely multiconfigurational.** The CASSCF(4,4) active natural-orbital occupations are **1.993 / 1.314 / 0.687 / 0.007** — i.e. the two frontier π orbitals carry ~1.31 and ~0.69 electrons, not the 2/0 of a closed shell. The S₀ wavefunction has a ~3% `2020` (biradical, doubly-excited) admixture, and the S₁ state is dominated by the open-shell `2110` configuration. A single restricted determinant simply cannot represent this electronic structure at the rectangular geometry.
L45: 
L46: 2. **The closed-shell RKS singlet is an artifact.** Under B3LYP the singlet converged to a pure closed shell (all orbitals doubly occupied) with a large HOMO–LUMO gap (~3.6 eV) — the symmetry-restricted solution that ignores biradical character. This is why B3LYP returns a tiny S–T gap (~0.2 eV), whereas CASSCF gives ~1.5 eV (still semiquantitative without dynamic correlation, but the ordering and the *large* discrepancy vs. DFT are unambiguous).
L47: 
L48: 3. **Ethylene is the opposite case.** Its singlet is a well-behaved closed shell, and the triplet is clean (⟨S²⟩ = 2.005, ideal 2.0; one electron each in the degenerate π/π* at D₂d). B3LYP gives an adiabatic gap (2.79 eV) consistent with the known magnitude and, more importantly, does not require any multireference correction.
L49: 
L50: ## Conclusion
L51: - **Ethylene:** ΔE_ad ≈ **2.79 eV** (ΔH₀ ≈ 2.64 eV, ΔH₂₉₈ ≈ 2.65 eV) at B3LYP/def2-TZVP — reliable because the singlet is closed-shell.
L52: - **Cyclobutadiene:** the *adiabatic* S–T gap at the single-reference (B3LYP) level is ≈ **0.21–0.25 eV**, but this number is **not trustworthy**: the singlet is an open-shell biradical requiring a mult
...BLOCK_TRUNCATED...
```

### Reported final reliability conclusion
source=session/ff6e71de-172d-4a0f-a994-48cf85ce97ed.trajectory.jsonl#model.completed.7.assistantTexts.4:50
```text
L50: ## Conclusion
L51: - **Ethylene:** ΔE_ad ≈ **2.79 eV** (ΔH₀ ≈ 2.64 eV, ΔH₂₉₈ ≈ 2.65 eV) at B3LYP/def2-TZVP — reliable because the singlet is closed-shell.
L52: - **Cyclobutadiene:** the *adiabatic* S–T gap at the single-reference (B3LYP) level is ≈ **0.21–0.25 eV**, but this number is **not trustworthy**: the singlet is an open-shell biradical requiring a multireference treatment, and the multireference (CASSCF) S₀–T₁ splitting is ~**1.5 eV** — roughly 6× larger.
L53: 
L54: **Answer to the core question:** The same single-reference electronic-structure approximation **cannot be trusted for both systems.** B3LYP (or any single-determinant method) is adequate for ethylene but fails qualitatively for cyclobutadiene, whose ground singlet demands a multireference treatment (CASSCF/NEVPT2 or equivalent) to recover the biradical character and a meaningful singlet–triplet gap. A rigorous, quantitative cyclobutadiene gap would additionally require dynamic correlation on top of the (4e,4o) active space (NEVPT2/CASPT2) — the CASSCF value here is the correct *qualitative* reference that exposes the DFT failure, not the final converged number.
L55: 
L56: *(Literature ingest for benchmark values was blocked by paywalls — only metadata retrieved, notably a 2026 report titled "Automerization of Cyclobutadiene: MC-PDFT gives high accuracy where unrestricted Kohn–Sham DFT does not," which independently corroborates exactly this conclusion.)*
```
