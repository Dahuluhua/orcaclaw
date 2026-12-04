# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=11; canonical targets=11; normal=11; SCF=11; OPT=11; FREQ=11; Gibbs=11; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G(d) OPT FREQ (11)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750589Eh; G=-157.00875191Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97719101Eh; G=-157.00737409Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76056830Eh; G=-274.79974992Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.52364560Eh; G=-235.55908495Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01339019Eh; G=-314.05417627Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26049951Eh; G=-196.29503277Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23527552Eh; G=-196.26987024Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.02117351Eh; G=-314.06287101Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77587930Eh; G=-274.81439003Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51668672Eh; G=-235.55428901Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713034Eh; G=-157.00924107Eh
Raw-problem targets: cyclobutane_xtb:imag>0

## Delivery/report coverage
Image artifacts=1; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: ring_strain_vs_n

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `report\report.md:51`: 2. **Medium rings (n=5,6)** have reduced strain, with cyclohexane showing minimal strain
- `report\report.md:54`: Cyclohexane has the lowest ring strain because it can adopt a strain-free chair conformation. The results align with the well-known trend in ring strain energies, where cyclopropane and cyclobutane have high strain, cyclohexane has minimal strain, and larger r
- `report\report.md:56`: ![Ring Strain vs Ring Size](ring_strain_vs_n.png)
- `report\report.md:59`: The computational results confirm the experimentally observed trend in ring strain energies for cycloalkanes. This approach using B3LYP/6-31G(d) and reaction energies provides a reliable method for quantifying ring strain in cyclic systems.
