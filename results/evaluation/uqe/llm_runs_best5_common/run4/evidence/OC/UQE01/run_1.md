# Artifact evidence bundle
Task: UQE01
Physical run: 1

## File inventory
.engrad=3, .err=12, .exit_code=12, .failed=3, .inp=24, .json=155, .jsonl=27, .lock=158, .log=30, .md=3, .opt=3, .out=12, .png=3, .sbatch=6, .sh=18, .started=6, .success=3, .txt=197, .xyz=6, [no_suffix]=1

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=3; normal=3; SCF=4; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt TightOpt (4)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.184800/11.700700eV; dipole=2.307465060D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000003,H:21/sum=0.000008
- target=`caffeine`; records=2; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733800/3.052300/11.786100eV; dipole=4.290751678D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=-0.000073
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845100/2.963700/11.808800eV; dipole=4.908539723D; PG=not printed; charges=M:21/sum=0.0000000,L:21/sum=0.000000,H:21/sum=0.000060
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_optimized_structure, caffeine_optimized_structure, theobromine_optimized_structure

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:133` score=35
## Molecular Orbital (MO) Energy Table
51 doubly occupied orbitals + 10 printed virtual orbitals (61 total; virtual space truncated at 10).
| MO | OCC | E (Eh) | E (eV) |
|---|---|---|---|
| 0 | 2 | −20.528813 | −558.617 |
| 1 | 2 | −20.520624 | −558.395 |
| 2 | 2 | −15.647129 | −425.780 |
| 3 | 2 | −15.616134 | −424.937 |
| 4 | 2 | −15.612639 | −424.842 |
| 5 | 2 | −15.562130 | −423.467 |
| 6 | 2 | −11.397782 | −310.149 |
| 7 | 2 | −11.375385 | −309.540 |
| 8 | 2 | −11.331242 | −308.339 |
| 9 | 2 | −11.321156 | −308.064 |
| 10 | 2 | −11.297925 | −307.432 |
| 11 | 2 | −11.269826 | −306.668 |
| 12 | 2 | −11.263945 | −306.508 |
| 13 | 2 | −11.260001 | −306.400 |
| 14 | 2 | −1.424336 | −38.758 |
| 15 | 2 | −1.395435 | −37.972 |
| 16 | 2 | −1.379453 | −37.537 |
| 17 | 2 | −1.286460 | −35.006 |
| 18 | 2 | −1.241190 | −33.775 |
| 19 | 2 | −1.201225 | −32.687 |
| 20 | 2 | −1.062591 | −28.915 |
| 21 | 2 | −0.986360 | −26.840 |
| 22 | 2 | −0.976753 | −26.579 |
| 23 | 2 | −0.950499 | −25.864 |
| 24 | 2 | −0.879322 | −23.928 |
| 25 | 2 | −0.864299 | −23.519 |
| 26 | 2 | 
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
| 2 | −0.694223 | −18.891 |
| 31 | 2 | −0.666577 | −18.139 |
| 32 | 2 | −0.663533 | −18.056 |
| 33 | 2 | −0.649051 | −17.662 |
| 34 | 2 | −0.634090 | −17.255 |
| 35 | 2 | −0.627506 | −17.075 |
| 36 | 2 | −0.621049 | −16.900 |
| 37 | 2 | −0.600402 | −16.338 |
| 38 | 2 | −0.589736 | −16.048 |
| 39 | 2 | −0.582158 | −15.841 |
| 40 | 2 | −0.556612 | −15.146 |
| 41 | 2 | −0.554609 | −15.092 |
| 42 | 2 | −0.550660 | −14.984 |
| 43 | 2 | −0.549795 | −14.961 |
| 44 | 2 | −0.479629 | −13.051 |
| 45 | 2 | −0.464652 | −12.644 |
| 46 | 2 | −0.464410 | −12.637 |
| 47 | 2 | −0.436819 | −11.887 |
| 48 | 2 | −0.412920 | −11.236 |
| 49 | 2 | −0.399175 | −10.862 |
| **50 (HOMO)** | 2 | **−0.320960** | **−8.734** |
| **51 (LUMO)** | 0 | **+0.112170** | **+3.052** |
| 52 | 0 | +0.170177 | +4.631 |
| 53 | 0 | +0.194256 | +5.286 |
| 54 | 0 | +0.197937 | +5.386 |
| 55 | 0 | +0.204061 | +5.553 |
| 56 | 0 | +0.205420 | +5.590 |
| 57 | 0 | +0.214260 | +5.830 |
| 58 | 0 | +0.248050 | +6.750 |
| 59 | 0 | +0.251833 | +6.853 |
| 60 | 0 |
...CONTENT_TRUNCATED...
446 |
SOURCE `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:133` score=35
## Atomic Charge Analysis
| Atom (idx) | Mulliken | Löwdin | Hirshfeld |
|---|---|---|---|
| C (0) | +0.19336 | +0.09140 | +0.01856 |
| N (1) | −0.71333 | −0.12495 | −0.09252 |
| C (2) | +0.60731 | +0.16581 | +0.23715 |
| O (3) | −0.40595 | −0.28173 | −0.36183 |
| C (4) | −0.10392 | −0.13137 | −0.03200 |
| C (5) | +0.39995 | +0.08348 | +0.11677 |
| N (6) | −0.38967 | −0.20268 
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
0.07613 | +0.02872 | +0.03458 |
| H (17) | +0.06405 | +0.02523 | +0.06061 |
| H (18) | +0.04128 | +0.02358 | +0.03870 |
| H (19) | +0.06973 | +0.03177 | +0.04207 |
| H (20) | +0.06978 | +0.03179 | +0.04207 |
| H (21) | +0.08198 | +0.03418 | +0.04038 |
| H (22) | +0.04811 | +0.02182 | +0.03093 |
| H (23) | +0.04811 | +0.02182 | +0.03094 |
| **Σ** | 0.00000 | ~0.000 | −0.00007 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:133` score=9: All three optimizations are complete. Theobromine's report was delivered above; here are the remaining two reports (caffeine, then acetylsalicylic acid). --- # ORCA Calculation Report — Caffeine **Method:** Hartree–Fock (RHF) | **Basis set:** def2-SVP | **Phase:** gas | **Job type:** Geometry optimization (`Opt TightOpt`) **Molecular formula:** C₈H₁₀N₄O₂ | **Charge / multiplicity:** 0 / 1 (singlet) ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ll occupied set plus only the first 10 virtual orbitals (`*Only the first 10 virtual orbitals were printed.`), so the virtual portion of each table is truncated. - **Charge analyses:** all three schemes (Mulliken, Löwdin, Hirshfeld) requested via `%output` and sum to ≈ 0 as expected for neutral closed-shell singlets. - All three jobs terminated normally (exit code 0) with `SUCCESS / SCF CONVERGED`.
- `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:132` score=9: All three optimizations are complete. Theobromine's report was delivered above; here are the remaining two reports (caffeine, then acetylsalicylic acid).  ---  # ORCA Calculation Report — Caffeine  **Method:** Hartree–Fock (RHF) | **Basis set:** def2-SVP | **Phase:** gas | **Job type:** Geometry optimization (`Opt TightOpt`) **Molecular formula:** C₈H₁₀N₄O₂ | **Charge / multiplicity:** 0 / 1 (singl ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ll occupied set plus only the first 10 virtual orbitals (`*Only the first 10 virtual orbitals were printed.`), so the virtual portion of each table is truncated. - **Charge analyses:** all three schemes (Mulliken, Löwdin, Hirshfeld) requested via `%output` and sum to ≈ 0 as expected for neutral closed-shell singlets. - All three jobs terminated normally (exit code 0) with `SUCCESS / SCF CONVERGED`.

## Additional property-dense completed excerpts
- `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:133` density=23: All three optimizations are complete. Theobromine's report was delivered above; here are the remaining two reports (caffeine, then acetylsalicylic acid). --- # ORCA Calculation Report — Caffeine **Method:** Hartree–Fock (RHF) | **Basis set:** def2-SVP | **Phase:** gas | **Job type:** Geometry optimization (`Opt TightOpt`) ** ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... 0 virtual orbitals were printed.`), so the virtual portion of each table is truncated. - **Charge analyses:** all three schemes (Mulliken, Löwdin, Hirshfeld) requested via `%output` and sum to ≈ 0 as expected for neutral closed-shell singlets. - All three jobs terminated normally (exit code 0) with `SUCCESS / SCF CONVERGED`.
- `session\94307acb-6de2-4530-aec3-8161e5f5058b.jsonl:132` density=23: All three optimizations are complete. Theobromine's report was delivered above; here are the remaining two reports (caffeine, then acetylsalicylic acid).  ---  # ORCA Calculation Report — Caffeine  **Method:** Hartree–Fock (RHF) | **Basis set:** def2-SVP | **Phase:** gas | *
```

## Reports and derived tables
### FILE: output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_150251_19295a31/artifacts/background_tasks/bg_kg_query_1b85d985a134138b/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a c


[section truncated: 13 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/94307acb-6de2-4530-aec3-8161e5f5058b.jsonl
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
output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_15