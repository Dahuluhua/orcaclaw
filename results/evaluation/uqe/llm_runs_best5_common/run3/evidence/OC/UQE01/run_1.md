# Artifact evidence bundle
Task: UQE01
Physical run: 1

## File inventory
.engrad=3, .err=6, .exit_code=6, .inp=12, .json=109, .jsonl=20, .lock=109, .log=20, .md=4, .opt=3, .out=6, .png=3, .sbatch=3, .sh=9, .started=3, .success=3, .txt=169, .xyz=6, [no_suffix]=1

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt HIRSHFELD (3)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.185100/11.701000eV; dipole=2.307945691D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000002,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052400/11.786300eV; dipole=4.290093077D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=-0.000073
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845300/2.964000/11.809300eV; dipole=4.907231955D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000000,H:21/sum=0.000059
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=3. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_optimized_structure, caffeine_optimized_structure, theobromine_optimized_structure
Report headings: #1 Caffeine | #2 Theobromine | #3 Acetylsalicylic acid (aspirin)

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:109` score=35
**HOMO–LUMO gap:** 0.433140 Eh = **11.786 eV**
Full MO energy table (all occupied + first 10 virtual orbitals; * = only first 10 virtual printed):
| MO | Occ | E (eV) | | MO | Occ | E (eV) |
|---|---|---|---|---|---|---|
| 0 | 2 | −558.617 | | 32 | 2 | −18.056 |
| 1 | 2 | −558.395 | | 33 | 2 | −17.662 |
| 2 | 2 | −425.780 | | 34 | 2 | −17.255 |
| 3 | 2 | −424.937 | | 35 | 2 | −17.075 |
| 4 | 2 | −424.842 | | 36 | 2 | −16.900 |
| 5 | 2 | −423.467 | | 37 | 2 | −16.338 |
| 6 | 2 | −310.150 | | 38 | 2 | −16.048 |
| 7 | 2 | −309.540 | | 39 | 2 | −15.841 |
| 8 | 2 | −308.338 | | 40 | 2 | −15.146 |
| 9 | 2 | −308.064 | | 41 | 2 | −15.092 |
| 10 | 2 | −307.432 | | 42 | 2 | −14.984 |
| 11 | 2 | −306.668 | | 43 | 2 | −14.960 |
| 12 | 2 | −306.508 | | 44 | 2 | −13.052 |
| 13 | 2 | −306.400 | | 45 | 2 | −12.644 |
| 14 | 2 | −38.758 | | 46 | 2 | −12.637 |
| 15 | 2 | −37.972 | | 47 | 2 | −11.887 |
| 16 | 2 | −37.537 | | 48 | 2 | −11.236 |
| 17 | 2 | −35.007 | | 49 | 2 | −10.862 |
| 18 | 2 | −33.775 | | **50 (HOMO)** | 2 | **−8.734** |
| 19 | 2 | −32.687 | | **51 (LUMO)** | 0 | **+3.052** |
| 20 | 2 | −28.915 | | 52 | 0 | +4.631 |
| 21 | 2 | −26.840 | | 53 | 0 | +5.286 |
| 22 | 2 | −26.579 | | 54 | 0 | +5.386 |
| 23 | 2 | −25.865 | | 55 | 0 | +5.553 |
| 24 | 2 | −23.927 | | 56 | 0 | +5.589 |
| 25 | 2 | −23.519 | | 57 | 0 | +5.830 |
| 26 | 2 | −22.248 | | 58 | 0 | +6.751 |
| 27 | 2 | −21.518 | | 59 | 0 | +6.853 |
| 28 | 2 | −19.688 | | 60 | 0 | +7.357 |
| 29 | 2 | −19.030 | | 61 | 0 | +7.446* |
| 30 | 2 | −18.890 | | | | |
| 31 | 2 | −18.139 | | | | |
SOURCE `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:109` score=35
### Atomic charge analysis
| # | Atom | Mulliken | Löwdin | Hirshfeld |
|---|---|---|---|---|
| 0 | C | +0.193 | +0.091 | +0.019 |
| 1 | N | −0.713 | −0.125 | −0.093 |
| 2 | C | +0.607 | +0.166 | +0.237 |
| 3 | O | −0.406 | −0.282 | −0.362 |
| 4 | C | −0.104 | −0.131 | −0.032 |
| 5 | C | +0.400 | +0.083 | +0.117 |
| 6 | N | −0.390 | −0.203 | −0.274 |
| 7 | C | +0.314 | +0.120 | +0.133 |
| 8 | N | −0.511 | +0.001 | −0.043 |
| 9 | C | +0.201 | +0.095 | +0.038 |
| 10 | N | −0.654 | −0.097 | −0.083 |
| 11 | C | +0.194 | +0.095 | +0.026 |
| 12 | C | +0.697 | +0.208 | +0.297 |
| 13 | O | −0.425 | −0.285 | −0.363 |
| 14–23 | H (10) | +0.041…+0.082 | +0.022…+0.034 | +0.030…+0.061 |
SOURCE `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:109` score=35
**HOMO–LUMO gap:** 0.433985 Eh = **11.809 eV**
Full MO energy table (* = only first 10 virtual printed):
| MO | Occ | E (eV) | | MO | Occ | E (eV) |
|---|---|---|---|---|---|---|
| 0 | 2 | −558.722 | | 29 | 2 | −18.634 |
| 1 | 2 | −558.480 | | 30 | 2 | −18.012 |
| 2 | 2 | −425.880 | | 31 | 2 | −17.769 |
| 3 | 2 | −425.041 | | 32 | 2 | −17.561 |
| 4 | 2
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
940 | | 49 | 0 | +5.277 |
| 21 | 2 | −26.416 | | 50 | 0 | +5.430 |
| 22 | 2 | −24.755 | | 51 | 0 | +5.488 |
| 23 | 2 | −23.955 | | 52 | 0 | +5.515 |
| 24 | 2 | −22.293 | | 53 | 0 | +5.824 |
| 25 | 2 | −21.540 | | 54 | 0 | +6.675 |
| 26 | 2 | −20.593 | | 55 | 0 | +6.877 |
| 27 | 2 | −19.014 | | 56 | 0 | +7.302 |
| 28 | 2 | −19.006 | | 57 | 0 | +7.414* |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:109` score=13: All three optimizations completed successfully (normal termination, exit code 0). Below are the individual reports, one per molecule, in the requested order. --- # Report 1 — Caffeine **Method:** Hartree–Fock / def2-SVP, gas phase, geometry optimization (singlet, closed-shell RHF) **Formula:** C₈H₁₀N₄O₂ · 24 atoms · 102 electrons **Point group symmetry:** C₁ (no symmetry adaptation was applied; ORC ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... the first 10 virtual orbitals; the tables above are therefore complete through the occupied manifold and truncated in the virtual space as noted. - **Charges:** The three population schemes (Mulliken, Löwdin, Hirshfeld) were all extracted from the same converged HF density in each calculation. All artifacts (inputs, parsed outputs, XYZ geometries, and PNG images) are stored under the run workspace.
- `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:108` score=13: All three optimizations completed successfully (normal termination, exit code 0). Below are the individual reports, one per molecule, in the requested order.  ---  # Report 1 — Caffeine  **Method:** Hartree–Fock / def2-SVP, gas phase, geometry optimization (singlet, closed-shell RHF) **Formula:** C₈H₁₀N₄O₂ · 24 atoms · 102 electrons **Point group symmetry:** C₁ (no symmetry adaptation was applied;  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... he first 10 virtual orbitals; the tables above are therefore complete through the occupied manifold and truncated in the virtual space as noted. - **Charges:** The three population schemes (Mulliken, Löwdin, Hirshfeld) were all extracted from the same converged HF density in each calculation.  All artifacts (inputs, parsed outputs, XYZ geometries, and PNG images) are stored under the run workspace.

## Additional property-dense completed excerpts
- `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:109` density=23: All three optimizations completed successfully (normal termination, exit code 0). Below are the individual reports, one per molecule, in the requested order. --- # Report 1 — Caffeine **Method:** Hartree–Fock / def2-SVP, gas phase, geometry optimization (singlet, closed-shell RHF) **Formula:** C₈H₁₀N₄O₂ · 24 atoms · 102 elec ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ugh the occupied manifold and truncated in the virtual space as noted. - **Charges:** The three population schemes (Mulliken, Löwdin, Hirshfeld) were all extracted from the same converged HF density in each calculation. All artifacts (inputs, parsed outputs, XYZ geometries, and PNG images) are stored under the run workspace.
- `session\52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl:108` density=23: All three optimizations completed successfully (normal termination, exit code 0). Below are the individual reports, 
```

## Reports and derived tables
### FILE: output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_135629_479cbfe5/artifacts/background_tasks/bg_kg_query_332ef58a2a06710e/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.\n\nDirect evidence for the co


[section truncated: 12 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/52f2ef29-795f-4d1c-9252-0da3814b45c4.jsonl
```text
[user]
Query: Perform in parallel geometry optimization of the [compounds below] using ORCA with the
Hartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been
successfully completed, please generate individual reports for each of the molecules listed below, one at
a time. Each report should include the final Cartesian coordinates (in Å), total energy (in Hartrees),
point group symmetry, d


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_13