# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt TightOpt (3)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.184800/11.700700eV; dipole=2.307465060D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000003,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733800/3.052300/11.786100eV; dipole=4.290751678D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=-0.000073
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845100/2.963700/11.808800eV; dipole=4.908539723D; PG=not printed; charges=M:21/sum=0.0000000,L:21/sum=0.000000,H:21/sum=0.000060
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=1. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_optimized_structure, caffeine_optimized_structure, theobromine_optimized_structure
Report headings: #3 Acetylsalicylic Acid (Aspirin)

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:124` score=35
*(Full table spans MO 0–57; only the first 10 virtual orbitals were printed.)*
## Atomic Charge Analysis
| # | Atom | Mulliken | Löwdin | Hirshfeld |
|---|------|----------|--------|-----------|
| 0 | C | −0.018 | −0.044 | −0.040 |
| 1 | C | +0.423 | +0.191 | +0.311 |
| 2 | O | −0.365 | −0.223 | −0.337 |
| 3 | O | −0.517 | −0.137 | −0.178 |
| 4 | C | +0.339 | +0.124 | +0.128 |
| 5 | C | −0.065 | −0.040 | −0.036 |
| 6 | C | +0.022 | +0.021 | +0.002 |
| 7 | C | −0.046 | −0.043 | −0.034 |
| 8 | C | +0.053 | +0.032 | −0.004 |
| 9 | C | −0.323 | −0.114 | −0.027 |
| 10 | C | +0.586 | +0.194 | +0.302 |
| 11 | O | −0.386 | −0.249 | −0.340 |
| 12 | O | −0.316 | −0.070 | −0.209 |
| 13 | H | +0.061 | +0.035 | +0.037 |
| 14 | H | +0.084 | +0.050 | +0.045 |
| 15 | H | +0.058 | +0.037 | +0.035 |
| 16 | H | +0.041 | +0.035 | +0.038 |
| 17 | H | +0.051 | +0.033 | +0.039 |
| 18 | H | +0.045 | +0.030 | +0.033 |
| 19 | H | +0.063 | +0.037 | +0.038 |
| 20 | H | +0.209 | +0.097 | +0.195 |
SOURCE `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:123` score=35
## Atomic Charge Analysis

| # | Atom | Mulliken | Löwdin | Hirshfeld |
|---|------|----------|--------|-----------|
| 0 | C | −0.018 | −0.044 | −0.040 |
| 1 | C | +0.423 | +0.191 | +0.311 |
| 2 | O | −0.365 | −0.223 | −0.337 |
| 3 | O | −0.517 | −0.137 | −0.178 |
| 4 | C | +0.339 | +0.124 | +0.128 |
| 5 | C | −0.065 | −0.040 | −0.036 |
| 6 | C | +0.022 | +0.021 | +0.002 |
| 7 | C | −0.046 | −0.043 | −0.034 |
| 8 | C | +0.053 | +0.032 | −0.004 |
| 9 | C | −0.323 | −0.114 | −0.027 |
| 10 | C | +0.586 | +0.194 | +0.302 |
| 11 | O | −0.386 | −0.249 | −0.340 |
| 12 | O | −0.316 | −0.070 | −0.209 |
| 13 | H | +0.061 | +0.035 | +0.037 |
| 14 | H | +0.084 | +0.050 | +0.045 |
| 15 | H | +0.058 | +0.037 | +0.035 |
| 16 | H | +0.041 | +0.035 | +0.038 |
| 17 | H | +0.051 | +0.033 | +0.039 |
| 18 | H | +0.045 | +0.030 | +0.033 |
| 19 | H | +0.063 | +0.037 | +0.038 |
| 20 | H | +0.209 | +0.097 | +0.195 |
SOURCE `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:124` score=34
**HOMO–LUMO gap:** 0.429992 Eh = **11.70 eV**
### MO Energy Table (frontier region)
| MO | Occ | E (Eh) | E (eV) |
|----|-----|--------|--------|
| 41 | 2 | −0.496503 | −13.511 |
| 42 | 2 | −0.480002 | −13.062 |
| 43 | 2 | −0.456573 | −12.424 |
| 44 | 2 | −0.450324 | −12.254 |
| 45 | 2 | −0.364017 | −9.905 |
| **46 (HOMO)** | 2 | **−0.349702** | **−9.516** |
| **47 (LUMO)** | 0 | **+0.080290** | **+2.185** |
| 48 | 0 | +0.123936 | +3.373 |
| 49 | 0 | +0.179813 | +4.893 |
| 50 | 0 | +0.192106 | +5.228 |
| 51 | 0 | +0.193861 | +5.275 |
| 52 | 0 | +0.200429 | +5.454 |
SOURCE `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:123` score=34
### MO Energy Table (frontier region)

| MO | Occ | E (Eh) | E (eV) |
|----|-----|--------|--------|
| 41 | 2 | −0.496503 | −13.511 |
| 42 | 2 | −0.480002 | −13.062 |
| 43 | 2 | −0.456573 | −12.424 |
| 44 | 2 | −0.450324 | −12.254 |
| 45 | 2 | −0.364017 | −9.905 |
| **46 (HOMO)** | 2 | **−0.349702** | **−9.516** |
| **47 (LUMO)** | 0 | **+0.080290** | **+2.185** |
| 48 | 0 | +0.123936 | +3.373 |
| 49 | 0 | +0.179813 | +4.893 |
| 50 | 0 | +0.192106 | +5.228 |
| 51 | 0 | +0.193861 | +5.275 |
| 52 | 0 | +0.200429 | +5.454 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:124` score=9: All three calculations are complete. Here is the final report. --- # Report 3: Acetylsalicylic Acid (Aspirin) **Method:** Hartree–Fock / def2-SVP (gas phase), TightOpt geometry optimization **Molecular formula:** C₉H₈O₄ · **Charge:** 0 · **Multiplicity:** singlet (47 occupied orbitals, 94 e⁻) ## Final Cartesian Coordinates (Å) | Atom | X (Å) | Y (Å) | Z (Å) | |------|--------|--------|--------| | C ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...  −675.836937 | 4.29 | −0.320960 | +0.112170 | 11.79 | | Acetylsalicylic acid | C₉H₈O₄ | −644.479446 | 2.31 | −0.349702 | +0.080290 | 11.70 | All three gas-phase HF/def2-SVP optimizations converged normally (all singlet, C₁ symmetry). The three large HOMO–LUMO gaps (≈11.7–11.8 eV) are characteristic of the Hartree–Fock level, which systematically overestimates the gap relative to correlated methods.
- `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:123` score=9: All three calculations are complete. Here is the final report.  ---  # Report 3: Acetylsalicylic Acid (Aspirin)  **Method:** Hartree–Fock / def2-SVP (gas phase), TightOpt geometry optimization **Molecular formula:** C₉H₈O₄ · **Charge:** 0 · **Multiplicity:** singlet (47 occupied orbitals, 94 e⁻)  ## Final Cartesian Coordinates (Å)  | Atom | X (Å) | Y (Å) | Z (Å) | |------|--------|--------|-------- ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... −675.836937 | 4.29 | −0.320960 | +0.112170 | 11.79 | | Acetylsalicylic acid | C₉H₈O₄ | −644.479446 | 2.31 | −0.349702 | +0.080290 | 11.70 |  All three gas-phase HF/def2-SVP optimizations converged normally (all singlet, C₁ symmetry). The three large HOMO–LUMO gaps (≈11.7–11.8 eV) are characteristic of the Hartree–Fock level, which systematically overestimates the gap relative to correlated methods.

## Additional property-dense completed excerpts
- `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:124` density=23: All three calculations are complete. Here is the final report. --- # Report 3: Acetylsalicylic Acid (Aspirin) **Method:** Hartree–Fock / def2-SVP (gas phase), TightOpt geometry optimization **Molecular formula:** C₉H₈O₄ · **Charge:** 0 · **Multiplicity:** singlet (47 occupied orbitals, 94 e⁻) ## Final Cartesian Coordinates ( ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... d | C₉H₈O₄ | −644.479446 | 2.31 | −0.349702 | +0.080290 | 11.70 | All three gas-phase HF/def2-SVP optimizations converged normally (all singlet, C₁ symmetry). The three large HOMO–LUMO gaps (≈11.7–11.8 eV) are characteristic of the Hartree–Fock level, which systematically overestimates the gap relative to correlated methods.
- `session\72672a87-c80c-46b2-914e-3c367425adee.jsonl:123` density=23: All three calculations are complete. Here is the final report.  ---  # Report 3: Acetyl