# Compact forensic evidence index: UQE07
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=13; canonical targets=12; normal=12; SCF=13; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G(d) (13)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=2; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750620Eh; G=-157.00875126Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661839Eh; G=-274.80524601Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319491Eh; G=-235.54940022Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064700Eh; G=-314.05190430Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976041Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529021Eh; G=-196.26988374Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01498741Eh; G=-314.05692134Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.77956824Eh; G=-274.81821703Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51670625Eh; G=-235.55442040Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97713515Eh; G=-157.00924504Eh
Raw-problem targets: cyclobutane_xtb:imag>0

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `report.md:32`: ### Reaction Energies and Ring Strain
- `report.md:33`: | Ring size (n) | ΔH_rxn (kcal mol⁻¹) | ΔG_rxn (kcal mol⁻¹) | Ring strain ΔH (kcal mol⁻¹) | Ring strain ΔG (kcal mol⁻¹) |
- `report.md:43`: The results show that cyclohexane (n=6) has the lowest ring strain, as expected, which is why it was chosen as the reference point. Cyclopropane (n=3) has the highest ring strain, followed by cyclobutane (n=4), which is consistent with established chemical pri
- `report.md:46`: The ring strain energies for cycloalkanes have been successfully calculated using DFT methods. The results follow the expected pattern, with cyclohexane exhibiting minimal strain and smaller rings showing significant strain due to angle deformation. The strain
