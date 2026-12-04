# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=10; canonical targets=10; normal=10; SCF=10; OPT=10; FREQ=10; Gibbs=10; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G(d) Opt Freq (10)

## Canonical target coverage from raw artifacts
- target=`cyclobutane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97749746Eh; G=-157.00874842Eh
- target=`cycloheptane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76662946Eh; G=-274.80526375Eh
- target=`cyclohexane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51318978Eh; G=-235.54938849Eh
- target=`cyclooctane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01332697Eh; G=-314.05410042Eh
- target=`cyclopentane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26048835Eh; G=-196.29495669Eh
- target=`methylcyclobutane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23530061Eh; G=-196.26989785Eh
- target=`methylcycloheptane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.02148250Eh; G=-314.06320110Eh
- target=`methylcyclohexane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77958965Eh; G=-274.81824502Eh
- target=`methylcyclopentane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51667573Eh; G=-235.55425834Eh
- target=`methylcyclopropane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713135Eh; G=-157.00923446Eh
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=39
Re-zero by subtracting the cyclohexane value (−13.25 H / −13.86 G):

| Ring size | ΔH strain (kcal/mol) | ΔG strain (kcal/mol) |
|---|---|---|
| 3 | **+13.85** | **+12.36** |
| 4 | **+13.62** | **+12.67** |
| 5 | **−2.19** | **−3.06** |
| 6 | **0.00** | **0.00** |
| 7 | **+8.13** | **+8.15** |
| 8 | **+13.25** | **+13.86** |
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=37
Δ = product − reactant (1 Eh = 627.51 kcal/mol):

| n | Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|---|
| 4 | cyclobutane → methylcyclopropane | **+0.23** | **−0.31** |
| 5 | cyclopentane → methylcyclobutane | **+15.81** | **+15.73** |
| 6 | cyclohexane → methylcyclopentane | **−2.19** | **−3.06** |
| 7 | cycloheptane → methylcyclohexane | **−8.13** | **−8.15** |
| 8 | cyclooctane → methylcycloheptane | **−5.12** | **−5.71** |
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=34
Accumulate per the hint: RS(n−1) = RS(n) + Δ(n):

| Ring size | ΔH strain (kcal/mol) | ΔG strain (kcal/mol) |
|---|---|---|
| 3 | +0.60 | −1.49 |
| 4 | +0.37 | −1.19 |
| 5 | −15.44 | −16.91 |
| 6 | −13.25 | −13.86 |
| 7 | −5.12 | −5.71 |
| 8 | 0.00 | 0.00 |
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=28
### Raw thermochemistry (Eh)

| Molecule | Ring | H (Total enthalpy) | G (Final Gibbs) |
|---|---|---|---|
| cyclopropane* | C3 | (from CH₃ analog) | — |
| cyclobutane | C4 | −156.977497 | −157.008748 |
| cyclopentane | C5 | −196.260488 | −196.294957 |
| cyclohexane | C6 | −235.513190 | −235.549388 |
| cycloheptane | C7 | −274.766629 | −274.805264 |
| cyclooctane | C8 | −314.013327 | −314.054100 |
| methylcyclopropane | C3+Me | −156.977131 | −157.009234 |
| methylcyclobutane | C4+Me | −196.235301 | −196.269898 |
| methylcyclopentane | C5+Me | −235.516676 | −235.554258 |
| methylcyclohexane | C6+Me | −274.779590 | −274.818245 |
| methylcycloheptane | C7+Me | −314.021483 | −314.063201 |
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=26
**Full dataset (B3LYP/6-31G(d), 298.15 K):**

| Molecule | H (Eh) | G (Eh) |
|---|---|---|
| cyclobutane (n=4) | -156.977497 | -157.008748 |
| cyclopentane (n=5) | -196.260488 | -196.294957 |
| cyclohexane (n=6) | -235.513190 | -235.549388 |
| cycloheptane (n=7) | -274.766629 | -274.805264 |
| cyclooctane (n=8) | -314.013327 | -314.054100 |
| methylcyclopropane | -156.977131 | -157.009234 |
| methylcyclobutane | -196.235301 | -196.269898 |
| methylcyclopentane | -235.516676 | -235.554258 |
| methylcyclohexane | -274.779590 | -274.818245 |
| methylcycloheptane | -314.021483 | -314.063201 |
SOURCE `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=20
| cyclopentane (n=5) | -196.260488 | -196.294957 |
| cyclohexane (n=6) | -235.513190 | -235.549388 |
| cycloheptane (n=7) | -274.766629 | -274.805264 |
| cyclooctane (n=8) | -314.013327 | -314.054100 |
| methylcyclopentane | -235.516676 | -235.554258 |
| methylcyclohexane | -274.779590 | -274.818245 |
| methylcyclohep
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
like, I can improve this by (a) running a conformational search on the methylcycloalkanes (especially methylcyclobutane/methylcyclopentane) to ensure the global minimum is used, and/or (b) switching the thermochemistry reference so the isodesmic chain is anchored differently. Just let me know which direction you want.

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:147` score=36: All 10 molecules complete. Now I have all thermochemistry data. Let me compute the results.  **Full dataset (B3LYP/6-31G(d), 298.15 K):**  | Molecule | H (Eh) | G (Eh) | |---|---|---| | cyclobutane (n=4) | -156.977497 | -157.008748 | | cyclopentane (n=5) | -196.260488 | -196.294957 | | cyclohexane (n=6) | -235.513190 | -235.549388 | | cycloheptane (n=7) | -274.766629 | -274.805264 | | cyclooctane ( ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... a *relative*, method-dependent estimate, not an accurate strain energy.  If you'd like, I can improve this by (a) running a conformational search on the methylcycloalkanes (especially methylcyclobutane/methylcyclopentane) to ensure the global minimum is used, and/or (b) switching the thermochemistry reference so the isodesmic chain is anchored differently. Just let me know which direction you want.
- `session\01c82793-5005-43c2-a354-bf35f77b286b.jsonl:144` score=10: Both n=8 results resolved and converged. Let me extract their thermochemistry {"fields": [{"name": "total_enthalpy", "pattern": "Total Enthalpy\\s+\\.\\.\\.\\s+(?<value>-?\\d+\\.\\d+)\\s+Eh", "unit": "Eh", "value_type": "number"}, {"name": "final_gibbs", "pattern": "Final Gibbs free energy\\s+\\.\\.\\.\\s+(?<value>-?\\d+\\.\\d+)\\s+Eh", "unit": "Eh", "value_type": "number"}], "record_id": "ORCA_747 ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... otal_enthalpy", "pattern": "Total Enthalpy\\s+\\.\\.\\.\\s+(?<value>-?\\d+\\.\\d+)\\s+Eh", "unit": "Eh", "value_type": "number"}, {"name": "final_gibbs", "pattern": "Final Gibbs free energy\\s+\\.\\.\\.\\s+(?<value>-?\\d+\\.\\d+)\\s+Eh", "unit": "Eh", "value_type": "number"}], "record_id": "ORCA_c02f093318", "run_id": "[system-redacted]_orca_cycloalkanes_c3-c8_ring_strain_20260911_105500_e8baa049"}

## Additional property-dense completed excerpts
[none]
