# Artifact evidence bundle
Task: UQE08
Physical run: 1

## File inventory
.bibtex=12, .densities=12, .densitiesinfo=12, .engrad=12, .gbw=12, .hess=12, .inp=12, .md=1, .opt=12, .out=24, .txt=14, .xyz=59

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE08
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=12; canonical targets=12; normal=12; SCF=12; OPT=12; FREQ=12; Gibbs=12; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G(d) OPT FREQ (12)

## Canonical target coverage from raw artifacts
- target=`cyclobutane_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97750622Eh; G=-157.00875131Eh
- target=`cyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H8; H=-156.97718898Eh; G=-157.00737197Eh
- target=`cycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76661839Eh; G=-274.80524601Eh
- target=`cyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51319492Eh; G=-235.54940022Eh
- target=`cyclooctane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.01064699Eh; G=-314.05190426Eh
- target=`cyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.26052391Eh; G=-196.29560537Eh
- target=`cyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; H=-117.71976041Eh; G=-117.74770206Eh
- target=`methylcyclobutane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H10; H=-196.23529273Eh; G=-196.26989288Eh
- target=`methylcycloheptane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H16; H=-314.02115681Eh; G=-314.06284948Eh
- target=`methylcyclohexane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H14; H=-274.76906039Eh; G=-274.80836012Eh
- target=`methylcyclopentane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H12; H=-235.51668407Eh; G=-235.55421961Eh
- target=`methylcyclopropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H8; H=-156.97712906Eh; G=-157.00923721Eh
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
- `report.md:69`: | Methylcyclobutane | -196.23529273 | -196.26989288 |
- `report.md:70`: | Methylcyclopentane | -235.51668407 | -235.55421961 |
- `report.md:71`: | Methylcyclohexane | -274.76906039 | -274.80836012 |
- `report.md:72`: | Methylcycloheptane | -314.02115681 | -314.06284948 |

```

## Reports and derived tables
### FILE: report.md
```text
# Ring Strain Energies of Cycloalkanes (C3 to C8)

## Summary

This report presents the computational investigation of ring strain energies for cycloalkanes ranging from cyclopropane (C3H6) to cyclooctane (C8H16). The calculations were performed using the B3LYP/6-31G(d) level of theory, with all structures fully optimized and verified as true energy minima through frequency calculations.

## Methodology

1. The geometries of cycloalkanes (C3H6 to C8H16) and their corresponding methylcycloalkanes were optimized at the B3LYP/6-31G(d) level.
2. The reaction energies for the transformation: cyclo(CnH2n) → cyclo(Cn-1H2n

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
cyclobutane/cyclobutane_initial.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane/cyclobutane_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 12/C4H8
cyclobutane_distorted_OPT_FREQ/cyclobutane_distorted.inp | .inp