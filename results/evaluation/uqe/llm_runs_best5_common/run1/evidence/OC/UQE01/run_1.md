# Artifact evidence bundle
Task: UQE01
Physical run: 1

## File inventory
.engrad=3, .err=6, .exit_code=6, .inp=12, .json=119, .jsonl=22, .lock=119, .log=22, .md=5, .opt=3, .out=6, .png=3, .sbatch=3, .sh=9, .started=3, .success=3, .txt=170, .xyz=6, [no_suffix]=1

Images present: 3

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE01
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt (3)

## Canonical target coverage from raw artifacts
- target=`acetylsalicylic_acid_hf_svp`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.185100/11.701000eV; dipole=2.307945691D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000002,H:21/sum=0.000008
- target=`caffeine_hf_svp`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052400/11.786300eV; dipole=4.290093077D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=-0.000073
- target=`theobromine_hf_svp`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845300/2.964000/11.809300eV; dipole=4.907231955D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000000,H:21/sum=0.000059
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=7. Counts are provenance only, not scientific validation.
Image stems: acetylsalicylic_acid_optimized_structure, caffeine_optimized_structure, theobromine_optimized_structure
Report headings: #1 Total Energy | #2 Point Group Symmetry | #3 Dipole Moment | #4 Molecular Orbital Analysis | #5 Atomic Charges | #6 Final Cartesian Coordinates (Å) | #7 Optimized Structure

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:130` score=35
- **HOMO–LUMO gap = 0.433140 Eh = 11.786 eV**
### MO Energy Table (final, at optimized geometry)
| NO | OCC | E (Eh) | E (eV) | | NO | OCC | E (Eh) | E (eV) |
|---|---|---|---|---|---|---|---|---|
| 0 | 2 | −20.528814 | −558.617 | | 31 | 2 | −0.666580 | −18.139 |
| 1 | 2 | −20.520625 | −558.395 | | 32 | 2 | −0.663530 | −18.056 |
| 2 | 2 | −15.647135 | −425.780 | | 33 | 2 | −0.649058 | −17.662 |
| 3 | 2 | −15.616146 | −424.937 | | 34 | 2 | −0.634100 | −17.255 |
| 4 | 2 | −15.612656 | −424.842 | | 35 | 2 | −0.627509 | −17.075 |
| 5 | 2 | −15.562126 | −423.467 | | 36 | 2 | −0.621055 | −16.900 |
| 6 | 2 | −11.397814 | −310.150 | | 37 | 2 | −0.600400 | −16.338 |
| 7 | 2 | −11.375401 | −309.540 | | 38 | 2 | −0.589740 | −16.048 |
| 8 | 2 | −11.331233 | −308.339 | | 39 | 2 | −0.582159 | −15.841 |
| 9 | 2 | −11.321155 | −308.064 | | 40 | 2 | −0.556599 | −15.146 |
| 10 | 2 | −11.297926 | −307.432 | | 41 | 2 | −0.554616 | −15.092 |
| 11 | 2 | −11.269829 | −306.668 | | 42 | 2 | −0.550667 | −14.984 |
| 12 | 2 | −11.263967 | −306.508 | | 43 | 2 | −0.549779 | −14.960 |
| 13 
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
| 2 | −1.395442 | −37.972 | | 46 | 2 | −0.464409 | −12.637 |
| 16 | 2 | −1.379445 | −37.537 | | 47 | 2 | −0.436825 | −11.887 |
| 17 | 2 | −1.286470 | −35.007 | | 48 | 2 | −0.412927 | −11.236 |
| 18 | 2 | −1.241189 | −33.775 | | 49 | 2 | −0.399181 | −10.862 |
| 19 | 2 | −1.201225 | −32.687 | | **50 (HOMO)** | 2 | **−0.320966** | **−8.734** |
| 20 | 2 | −1.062592 | −28.915 | | **51 (LUMO)** | 0 | **+0.112174** | **+3.052** |
| 21 | 2 | −0.986346 | −26.840 | | 52 | 0 | +0.170174 | +4.631 |
| 22 | 2 | −0.976756 | −26.579 | | 53 | 0 | +0.194241 | +5.286 |
| 23 | 2 | −0.950503 | −25.865 | | 54 | 0 | +0.197934 | +5.386 |
| 24 | 2 | −0.879310 | −23.927 | | 55 | 0 | +0.204059 | +5.553 |
| 25 | 2 | −0.864297 | −23.519 | | 56 | 0 | +0.205410 | +5.590 |
| 26 | 2 | −0.817615 | −22.248 | | 57 | 0 | +0.214255 | +5.830 |
| 27 | 2 | −0.790780 | −21.518 | | 58 | 0 | +0.248076 | +6.751 |
| 28 | 2 | −0.723539 | −19.689 | | 59 | 0 | +0.251828 | +6.853 |
| 29 | 2 | −0.699327 | −19.030 | | 60 | 0 | +0.270381 | +7.357 |
| 30 | 2 | −0.694213 | −18.891 | | 61 | 0 | +0.273643 | +7.446 |
SOURCE `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:130` score=35
## 5. Atomic Charges
Atom ordering follows the coordinate list below (0–23; 14–23 are hydrogens).
| # | Atom | Mulliken | Löwdin | Hirshfeld |
|---|---|---|---|---|
| 0 | C(methyl) | +0.1933 | +0.0914 | +0.0185 |
| 1 | N | −0.7134 | −0.1250 | −0.0925 |
| 2 | C | +0.6074 | +0.1658 | +0.2372 |
| 3 | O(carbonyl) | −0.4059 | −0.2817 | −0.3618 |
| 4 | C | −0.1039 | −0.1313 | −0.032
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
(CH₃) | +0.0485 / +0.0485 / +0.0761 | +0.0219 / +0.0219 / +0.0287 | +0.0301 / +0.0301 / +0.0346 |
| 17 | H(C–H) | +0.0640 | +0.0252 | +0.0606 |
| 18 | H(N–CH₃) | +0.0413 | +0.0236 | +0.0387 |
| 19–21 | H(CH₃) | +0.0697 / +0.0698 / +0.0820 | +0.0318 / +0.0318 / +0.0342 | +0.0421 / +0.0421 / +0.0404 |
| 22–23 | H(CH₃) | +0.0481 / +0.0481 | +0.0218 / +0.0218 | +0.0309 / +0.0309 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:130` score=13: Both remaining optimizations are complete. Here are the final two reports. --- # ORCA Report — Caffeine **Method:** Restricted Hartree–Fock (RHF) · **Basis:** def2-SVP · **Phase:** gas phase · **Charge:** 0 · **Multiplicity:** singlet (1) **Job:** geometry optimization (`! HF def2-SVP Opt`), 4 MPI processes — ORCA 6.0.0. Optimization converged. ## 1. Total Energy **E(total) = −675.83693673 Hartree* ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... Molecule | E(total) / Eh | μ / D | HOMO / eV | LUMO / eV | Gap / eV | |---|---|---|---|---|---| | Caffeine | −675.836937 | 4.290 | −8.734 | +3.052 | 11.786 | | Theobromine | −636.837756 | 4.907 | −8.845 | +2.964 | 11.809 | | Acetylsalicylic acid | −644.479446 | 2.308 | −9.516 | +2.185 | 11.701 | All three structures adopt C₁ computational point-group symmetry (no symmetry was imposed or exploited).
- `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:129` score=13: Both remaining optimizations are complete. Here are the final two reports.  ---  # ORCA Report — Caffeine  **Method:** Restricted Hartree–Fock (RHF) · **Basis:** def2-SVP · **Phase:** gas phase · **Charge:** 0 · **Multiplicity:** singlet (1) **Job:** geometry optimization (`! HF def2-SVP Opt`), 4 MPI processes — ORCA 6.0.0. Optimization converged.  ## 1. Total Energy  **E(total) = −675.83693673 Har ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... olecule | E(total) / Eh | μ / D | HOMO / eV | LUMO / eV | Gap / eV | |---|---|---|---|---|---| | Caffeine | −675.836937 | 4.290 | −8.734 | +3.052 | 11.786 | | Theobromine | −636.837756 | 4.907 | −8.845 | +2.964 | 11.809 | | Acetylsalicylic acid | −644.479446 | 2.308 | −9.516 | +2.185 | 11.701 |  All three structures adopt C₁ computational point-group symmetry (no symmetry was imposed or exploited).

## Additional property-dense completed excerpts
- `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:130` density=23: Both remaining optimizations are complete. Here are the final two reports. --- # ORCA Report — Caffeine **Method:** Restricted Hartree–Fock (RHF) · **Basis:** def2-SVP · **Phase:** gas phase · **Charge:** 0 · **Multiplicity:** singlet (1) **Job:** geometry optimization (`! HF def2-SVP Opt`), 4 MPI processes — ORCA 6.0.0. Opt ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ---|---|---|---|---| | Caffeine | −675.836937 | 4.290 | −8.734 | +3.052 | 11.786 | | Theobromine | −636.837756 | 4.907 | −8.845 | +2.964 | 11.809 | | Acetylsalicylic acid | −644.479446 | 2.308 | −9.516 | +2.185 | 11.701 | All three structures adopt C₁ computational point-group symmetry (no symmetry was imposed or exploited).
- `session\eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl:129` density=23: Both remaining optimizations are complete. Here are the final two re
```

## Reports and derived tables
### FILE: output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_134545_81456610/artifacts/background_tasks/bg_kg_query_0ed7b2ec5732a251/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: direct; missing: none. This is identity coverage, not a completeness/correctness decision.\n\nDirect evidence for the co


[section truncated: 15 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/eb7c3b48-0fbb-4374-96a5-ef950fb63077.jsonl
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
output/agent_run_caffeine_theobromine_acetylsalicylic_acid_20260915_134545_81456610/artifacts/