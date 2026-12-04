# Compact forensic evidence index: UQE08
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
SOURCE `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:96` score=44
| Ring size | Ring | Ring strain ΔH (kcal/mol) | Ring strain ΔG (kcal/mol) |
|-----------|------|---------------------------|---------------------------|
| 3 | cyclopropane | +13.85 | +12.36 |
| 4 | cyclobutane | +13.62 | +12.67 |
| 5 | cyclopentane | −2.19 | −3.06 |
| 6 | cyclohexane | **0 (reference)** | **0 (reference)** |
| 7 | cycloheptane | +8.13 | +8.15 |
| 8 | cyclooctane | +13.25 | +13.86 |
SOURCE `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:96` score=37
### 1. Computed reaction energies (ΔH and ΔG)

| n | Reaction | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|----------|----------------|----------------|
| 4 | cyclobutane → methylcyclopropane | +0.23 | −0.31 |
| 5 | cyclopentane → methylcyclobutane | +15.81 | +15.72 |
| 6 | cyclohexane → methylcyclopentane | −2.19 | −3.06 |
| 7 | cycloheptane → methylcyclohexane | −8.13 | −8.15 |
| 8 | cyclooctane → methylcycloheptane | −5.12 | −5.71 |
SOURCE `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:67` score=27
**Collected data (in Eh = Hartree):**

| Molecule | H (Total Enthalpy) | G (Final Gibbs) |
|---|---|---|
| cyclobutane (n=4) | -156.97749746 | -157.00874842 |
| methylcyclopropane (prod n=4) | -156.97713135 | -157.00923446 |
| cyclopentane (n=5) | -196.26048835 | -196.29495669 |
| methylcyclobutane (prod n=5) | -196.23530061 | -196.26989785 |
| cyclohexane (n=6) | -235.51318978 | -235.54938849 |
| methylcyclopentane (prod n=6) | -235.51667573 | -235.55425834 |
| cycloheptane (n=7) | -274.76662946 | -274.80526375 |
| methylcyclohexane (prod n=7) | -274.77958965 | -274.81824502 |
| cyclooctane (n=8) | -314.01332697 | -314.05410042 |
| methylcycloheptane (prod n=8) | -314.02148250 | -314.06320110 |
SOURCE `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:96` score=26
The computed values show the correct **qualitative** large-vs-small ring ordering (cyclopropane ≈ cyclobutane ≫ cyclohexane), but **B3LYP/6-31G(d) systematically under-stabilizes the strained small rings** relative to experiment:

| Ring size | B3LYP/6-31G(d) (this work) | Experimental (~) |
|-----------|---------------------------|------------------|
| 3 | +13.9 | ~27.5 |
| 4 | +13.6 | ~26.3 |
| 5 | −2.2 | ~6.2 |
| 6 | 0 | ~0 |
| 7 | +8.1 | ~6.2 |
| 8 | +13.3 | ~9.6 |
SOURCE `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:96` score=20
The key realization: this reaction's ΔE is NOT simply the strain difference. Let me think about what an isomerization cyclo(C6H12) → methylcyclopentane measures.
Both are C6H12 isomers. cyclohexane (chair) is the GLOBAL MINIMUM of all C6H12 hydrocarbons (strain-free). Methylcyclopentane has cyclopentane ring strain (~6 kcal/mol) + branching (methyl). 
So isomerization should be endothermic (+6 kcal/mol). Getting −2.19 means methylcyclopentane somehow appears MORE st
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
ain ordering (3 ≈ 4 ≫ 5 ≈ 6 < 7 < 8) but underestimates the absolute strain of the small rings by roughly half and misorders cyclopentane relative to cyclohexane. The reaction-enthalpy and free-energy values in Tables 1–2 are the raw, internally consistent outputs of the prescribed method; the experimental column is provided for calibration only.
All values derive from the ten completed ORCA jobs in run `[system-redacted]_orca_cycloalkanes_20260911_105739_91b24958`.

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:67` score=23: I have all the data. Let me also verify the optimized geometries are true minima (no imaginary frequencies) by checking the electronic structure inspection, but first let me organize the data and compute.  **Collected data (in Eh = Hartree):**  | Molecule | H (Total Enthalpy) | G (Final Gibbs) | |---|---|---| | cyclobutane (n=4) | -156.97749746 | -157.00874842 | | methylcyclopropane (prod n=4) | -1 ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ginary modes on the most strained molecule (cyclobutane {"queries": ["VIBRATIONAL FREQUENCIES", "imaginary", "NEGATIVE"], "record_ids": ["ORCA_f5bff88d0c", "ORCA_2c58b851e6", "ORCA_d5ea59431b", "ORCA_ae0ee6f306", "ORCA_fdaa543a6c", "ORCA_0c1973292f", "ORCA_5e5f3f30b9", "ORCA_8ddfdd988f", "ORCA_6565039183", "ORCA_094579f01b"], "run_id": "[system-redacted]_orca_cycloalkanes_20260911_105739_91b24958"}
- `session\e2887ebd-f6fb-47f5-872c-d58573e3ddbf.jsonl:96` score=18: The methylcyclopentane geometry is a proper envelope-puckered cyclopentane ring (ring C–C–C angles ~102-105°, characteristic puckered cyclopentane with dihedrals ±24°, ±39°, 0°). The methyl is equatorial (methyl C0 makes dihedrals ~±59°, ±61° with ring — equatorial position). This is a correct minimum-energy methylcyclopentane.  So all geometries are chemically correct. My "expected" n=6 sign was t ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... train of the small rings by roughly half and misorders cyclopentane relative to cyclohexane. The reaction-enthalpy and free-energy values in Tables 1–2 are the raw, internally consistent outputs of the prescribed method; the experimental column is provided for calibration only.  All values derive from the ten completed ORCA jobs in run `[system-redacted]_orca_cycloalkanes_20260911_105739_91b24958`.

## Additional property-dense completed excerpts
[none]
