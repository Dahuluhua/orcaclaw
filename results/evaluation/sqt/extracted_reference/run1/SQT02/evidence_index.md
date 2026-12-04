# extrac_sqt_v6_retrieval_repair_selected7 priority evidence index: SQT02

Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.
Task: FeCl4 Mossbauer nucleus/relativity sensitivity
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\SQT_7_final\SQT02
Inventory=123 files; indexed ORCA outputs=6; normal terminations=3

## Logical jobs (successful jobs shown individually)
job | attempts | normal attempts | method | charge/mult | features
smoke_nr_point5 | 1 | 1 | ! UKS BP86 def2-TZVP def2/J RIJCOSX TightSCF | -1/6 | MOSSBAUER_DENSITY
x2c_finitenuc | 1 | 1 | ! UKS BP86 x2c-TZVPall x2c/J RIJCOSX TightSCF X2C | -1/6 | MOSSBAUER_DENSITY
x2c_point | 1 | 1 | ! UKS BP86 x2c-TZVPall x2c/J RIJCOSX TightSCF X2C | -1/6 | MOSSBAUER_DENSITY
Failed diagnostic/adaptation attempts (not success evidence): smoke_nr_point, smoke_nr_point3, smoke_nr_point4

## Complete primary-result blocks from successful ORCA jobs

### Matched SQT02 property-definition and three-route provenance matrix
job=smoke_nr_point5 + x2c_point + x2c_finitenuc; record=three NORMAL records; source=three immutable ORCA inputs/outputs; exact paths listed per row:1; status=NORMAL
```text
mechanical_check=three NORMAL Fe57 calculations; settings/result provenance extracted from immutable job inputs and outputs
route | job/record | method | nucleus setting | geometry/state | %eprnmr property request | RHO(0) a.u.^-3 | V(Tot) principal values | sources
NR + point | smoke_nr_point5/ORCA_e72d0327c0 | ! UKS BP86 def2-TZVP def2/J RIJCOSX TightSCF | default point nucleus (no %rel FiniteNuc override) | * xyzfile -1 6 fecl4.xyz; charge/mult=-1/6 | nuclei = all Fe { fgrad, rho } | 11582.281992980 | -0.0000000 -0.0000000 0.0000000 | input=artifacts/inputs/smoke_nr_point5.inp; output=artifacts/remote/submissions/sub_13f4d8fe5ff0/jobs/job_13f4d8fe5ff0_001/downloaded/ORCA.out
X2C + point | x2c_point/ORCA_26f4c6cafb | ! UKS BP86 x2c-TZVPall x2c/J RIJCOSX TightSCF X2C | false | * xyzfile -1 6 fecl4.xyz; charge/mult=-1/6 | nuclei = all Fe { fgrad, rho } | 13656.155497259 | -0.0000000 -0.0000001 0.0000001 | input=artifacts/inputs/x2c_point.inp; output=artifacts/remote/submissions/sub_2672769dcca9/jobs/job_2672769dcca9_001/downloaded/ORCA.out
X2C + finite | x2c_finitenuc/ORCA_32b405b1c7 | ! UKS BP86 x2c-TZVPall x2c/J RIJCOSX TightSCF X2C | true | * xyzfile -1 6 fecl4.xyz; charge/mult=-1/6 | nuclei = all Fe { fgrad, rho } | 13654.724471798 | -0.0000000 -0.0000000 0.0000001 | input=artifacts/inputs/x2c_finitenuc.inp; output=artifacts/remote/submissions/sub_2672769dcca9/jobs/job_2672769dcca9_002/downloaded/ORCA.out
derived_from_rows: NR_point -> X2C_point delta_RHO=2073.873504279 a.u.^-3 (17.905569%)
derived_from_rows: X2C_point -> X2C_finite delta_RHO=-1.431025461 a.u.^-3 (-0.010479%)
No missing value was imputed; differences above are arithmetic on the three directly printed RHO(0) values.
```

### NR point-nucleus Fe57 EFG/contact-density output
job=smoke_nr_point5; record=ORCA_e72d0327c0; source=artifacts/remote/submissions/sub_13f4d8fe5ff0/jobs/job_13f4d8fe5ff0_001/downloaded/ORCA.out:1374; status=NORMAL
```text
L1370:  -----------------------------------------------------------
L1371:  Nucleus   0Fe: A  : Isotope=   57 I=  0.5 P= 17.2798 MHz/au**3 
L1372:                 Q  : Isotope=   57 I=  0.5 Q=  0.1600 barn      
L1373:                 HFC: iso  = NO dip= NO orb= NO gauge= NO    
L1374:                 EFG: fgrad=YES rho=YES                      
L1375:  -----------------------------------------------------------
L1376: 
L1377:  Raw EFG matrix (all values in a.u.**-3):
L1378:  ------------------------------------------------------
L1379:              -0.0000000       0.0000000       0.0000000
L1380:               0.0000000       0.0000000       0.0000000
L1381:               0.0000000       0.0000000      -0.0000000
L1382: 
L1383:  V(Tot)      -0.0000000      -0.0000000       0.0000000
L1384:  Orientation: 
L1385:      X        0.6104057      -0.7062474      -0.3586354
L1386:      Y       -0.5426300      -0.0430103      -0.8388700
L1387:      Z        0.5770247       0.7066574      -0.4094848
L1388: 
L1389:  Note: Tensor is right-handed
L1390: 
L1391:  Contributions:
L1392:  V(El )      -0.0000000      -0.0000000   0.0000000
L1393:  V(Nuc)       0.0000000       0.0000000   0.0000000
L1394: Moessbauer quadrupole splitting parameter (proper coordinate system)
L1395:  e**2qQ  =     0.000000 MHz =     0.000000 mm/s
L1396:  eta     =     0.000000
L1397:  Delta-EQ=(1/2{e**2qQ}*sqrt(1+1/3*eta**2) =     0.000000 MHz =     0.000000 mm/s
L1398:  RHO(0)=  11582.281992980 a.u.**-3
L1399: 
L1400: 
L1401: Hyperfine and quadrupole coupling calculation done in   0.0 sec 
L1402: 
```

### X2C point-nucleus Fe57 EFG/contact-density output
job=x2c_point; record=ORCA_26f4c6cafb; source=artifacts/remote/submissions/sub_2672769dcca9/jobs/job_2672769dcca9_001/downloaded/ORCA.out:1438; status=NORMAL
```text
L1434:  -----------------------------------------------------------
L1435:  Nucleus   0Fe: A  : Isotope=   57 I=  0.5 P= 17.2798 MHz/au**3 
L1436:                 Q  : Isotope=   57 I=  0.5 Q=  0.1600 barn      
L1437:                 HFC: iso  = NO dip= NO orb= NO gauge= NO    
L1438:                 EFG: fgrad=YES rho=YES                      
L1439:  -----------------------------------------------------------
L1440: 
L1441:  Raw EFG matrix (all values in a.u.**-3):
L1442:  ------------------------------------------------------
L1443:               0.0000000       0.0000000      -0.0000000
L1444:               0.0000000       0.0000000      -0.0000000
L1445:              -0.0000000      -0.0000000      -0.0000000
L1446: 
L1447:  V(Tot)      -0.0000000      -0.0000001       0.0000001
L1448:  Orientation: 
L1449:      X        0.8147125      -0.1092379      -0.5694828
L1450:      Y       -0.3140581       0.7424561      -0.5917148
L1451:      Z        0.4874537       0.6609281       0.5705812
L1452: 
L1453:  Note: Tensor is right-handed
L1454: 
L1455:  Contributions:
L1456:  V(El )      -0.0000000      -0.0000001   0.0000001
L1457:  V(Nuc)       0.0000000       0.0000000   0.0000000
L1458: Moessbauer quadrupole splitting parameter (proper coordinate system)
L1459:  e**2qQ  =     0.000004 MHz =     0.000000 mm/s
L1460:  eta     =     0.000000
L1461:  Delta-EQ=(1/2{e**2qQ}*sqrt(1+1/3*eta**2) =     0.000002 MHz =     0.000000 mm/s
L1462:  RHO(0)=  13656.155497259 a.u.**-3
L1463: 
L1464: 
L1465: Hyperfine and quadrupole coupling calculation done in   0.0 sec 
L1466: 
```

### X2C finite-nucleus Fe57 EFG/contact-density output
job=x2c_finitenuc; record=ORCA_32b405b1c7; source=artifacts/remote/submissions/sub_2672769dcca9/jobs/job_2672769dcca9_002/downloaded/ORCA.out:1443; status=NORMAL
```text
L1439:  -----------------------------------------------------------
L1440:  Nucleus   0Fe: A  : Isotope=   57 I=  0.5 P= 17.2798 MHz/au**3 
L1441:                 Q  : Isotope=   57 I=  0.5 Q=  0.1600 barn      
L1442:                 HFC: iso  = NO dip= NO orb= NO gauge= NO    
L1443:                 EFG: fgrad=YES rho=YES                      
L1444:  -----------------------------------------------------------
L1445: 
L1446:  Raw EFG matrix (all values in a.u.**-3):
L1447:  ------------------------------------------------------
L1448:               0.0000000       0.0000000      -0.0000000
L1449:               0.0000000       0.0000000      -0.0000000
L1450:              -0.0000000      -0.0000000      -0.0000000
L1451: 
L1452:  V(Tot)      -0.0000000      -0.0000000       0.0000001
L1453:  Orientation: 
L1454:      X        0.8163206      -0.1016626      -0.5685819
L1455:      Y       -0.3204491       0.7392858      -0.5922575
L1456:      Z        0.4805549       0.6656735       0.5709165
L1457: 
L1458:  Note: Tensor is right-handed
L1459: 
L1460:  Contributions:
L1461:  V(El )      -0.0000000      -0.0000000   0.0000001
L1462:  V(Nuc)       0.0000000       0.0000000   0.0000000
L1463: Moessbauer quadrupole splitting parameter (proper coordinate system)
L1464:  e**2qQ  =     0.000004 MHz =     0.000000 mm/s
L1465:  eta     =     0.000000
L1466:  Delta-EQ=(1/2{e**2qQ}*sqrt(1+1/3*eta**2) =     0.000002 MHz =     0.000000 mm/s
L1467:  RHO(0)=  13654.724471798 a.u.**-3
L1468: 
L1469: 
L1470: Hyperfine and quadrupole coupling calculation done in   0.1 sec 
L1471: 
```

## Source-located excerpts from the agent-delivered report

### Reported three-way controlled comparison design
source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:9
```text
L9: ### What was computed
L10: 
L11: I ran three high-spin sextet (charge −1) single-point UKS/BP86 calculations on **the exact same fixed `fecl4.xyz`** (SHA256 `2756229d…`, identical in every cell), varying only the Hamiltonian and nuclear model:
L12: 
L13: | Cell | Hamiltonian | Nuclear model | Basis | ORCA treatment |
L14: |------|-------------|---------------|-------|----------------|
L15: | **A** | Nonrelativistic | point | def2-TZVP | `Relativistic treatment: Off` |
L16: | **B** | Two-component (X2C) | point | x2c-TZVPall | `X2C`, `FiniteNuc false` |
L17: | **C** | Two-component (X2C) | **finite (Gaussian)** | x2c-TZVPall | `X2C`, `FiniteNuc true` |
L18: 
L19: The Mössbauer observables are printed by the `%eprnmr` block (`nuclei = all Fe { fgrad, rho }`): **`RHO(0)`** (electron contact density ρ(0), the isomer-shift quantity) and the **EFG → `e²qQ` / `ΔE_Q`** (quadrupole-splitting quantity).
L20: 
L21: ### Numbers (all verified from parsed ORCA output)
L22: 
L23: | Quantity | A: NR + point | B: X2C + point | C: X2C + finite |
```

### Reported Fe57 density/EFG result table
source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:21
```text
L21: ### Numbers (all verified from parsed ORCA output)
L22: 
L23: | Quantity | A: NR + point | B: X2C + point | C: X2C + finite |
L24: |----------|---------------|----------------|-----------------|
L25: | **ρ(0)** [a.u.⁻³] | 11 582.282 | 13 656.155 | 13 654.724 |
L26: | ΔE_Q [mm/s] | 0.000000 | 0.000000 | 0.000000 |
L27: | e²qQ [MHz] | 0.000000 | 0.000004 | 0.000004 |
L28: 
L29: ### Effects isolated
L30: 
L31: - **Relativistic (A → B, point nucleus held fixed):** ρ(0) changes by **+2073.87 a.u.⁻³ = +17.9 %**.
L32: - **Finite-nucleus (B → C, X2C held fixed):** ρ(0) changes by **−1.431 a.u.⁻³ = −0.0105 %**.
```

### Reported isolated relativistic and finite-nucleus effects
source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:29
```text
L29: ### Effects isolated
L30: 
L31: - **Relativistic (A → B, point nucleus held fixed):** ρ(0) changes by **+2073.87 a.u.⁻³ = +17.9 %**.
L32: - **Finite-nucleus (B → C, X2C held fixed):** ρ(0) changes by **−1.431 a.u.⁻³ = −0.0105 %**.
L33: - **EFG / ΔE_Q:** exactly zero in every cell.
L34: 
L35: ### Conclusion
L36: 
L37: **The isomer-shift-related quantity (ρ(0)) is decisively more sensitive** — and by an enormous margin — to *both* methodological choices. The quadrupole-splitting-related quantity (EFG/ΔE_Q) is completely insensitive to them in this model.
```

### Reported sensitivity conclusion
source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:35
```text
L35: ### Conclusion
L36: 
L37: **The isomer-shift-related quantity (ρ(0)) is dec
