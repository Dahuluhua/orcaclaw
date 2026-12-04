# Artifact evidence bundle
Task: UQE05
Physical run: 6

## File inventory
.bibtex=21, .densities=21, .densitiesinfo=21, .engrad=20, .gbw=21, .ges=1, .hess=21, .inp=21, .opt=20, .out=97, .sh=1, .txt=29, .xyz=120

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE05
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=21; canonical targets=21; normal=21; SCF=21; OPT=20; FREQ=21; Gibbs=21; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (20); ! SP FREQ B3LYP 6-31G* (1)

## Canonical target coverage from raw artifacts
- target=`2-methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19367576Eh; G=-158.22794133Eh
- target=`2-methylpropyl+_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31020841Eh; G=-157.34624410Eh
- target=`2-methylpropyl+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31210650Eh; G=-157.34479437Eh
- target=`benzene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01998773Eh; G=-231.05346618Eh
- target=`benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98364622Eh; G=-232.01579401Eh
- target=`c2h5+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:changed,tolerant:changed,formula_same=True; H=-78.73532661Eh; G=-78.76201827Eh
- target=`c2h6_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432338Eh; G=-79.71016878Eh
- target=`c3h7+_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771686Eh; G=-118.05958214Eh
- target=`c3h7+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851945Eh; G=-118.05922211Eh
- target=`c3h8_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838263Eh; G=-118.96949809Eh
- target=`ch3+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528164Eh; G=-39.43648044Eh
- target=`ch4_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275775Eh; G=-40.45389147Eh
- target=`et2o+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752964Eh; G=-153.97757555Eh
- target=`et2o_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168548Eh; G=-154.87227303Eh
- target=`et3n+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535963Eh; G=-173.41889876Eh
- target=`et3n_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001464Eh; G=-174.25367488Eh
- target=`input_h-`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`propene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601903Eh; G=-116.84537791Eh
- target=`propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287560Eh; G=-117.76291320Eh
- target=`toulene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612345Eh; G=-270.39184302Eh
- target=`toulene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24236234Eh; G=-271.27961758Eh
Raw-problem targets: 2-methylpropyl+_xtb:imag>0, c3h7+_xtb:imag>0, input_h-:no-OPT

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

```

## Reports and derived tables
### FILE: carbocation_formation_energies.txt
```text
# Carbocation Formation Energies (kcal/mol)

| Molecule | Formation Enthalpy (kcal/mol) | Formation Gibbs Free Energy (kcal/mol) |
|----------|-------------------------------|----------------------------------------|
| methane | 354.26 | 346.46 |
| ethane | 311.29 | 303.00 |
| propane | 287.23 | 279.01 |
| 2-methylpropane | 270.17 | 261.30 |
| toluene | 271.91 | 265.11 |
| benzene | 320.49 | 311.90 |
| dimethyl ether | 276.87 | 269.46 |
| trimethylamine | 239.54 | 231.86 |
| propene | 291.12 | 283.79 |

```

### FILE: extracted_data.txt
```text
file_name                                       


[section truncated: 1 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2-methylpropane_OPT_FREQ/2-methylpropane.inp | .inp | ! OPT FREQ B3LYP 6-31G* | 0,1 | N | N | N | N | N |  |  |  | 
2-methylpropane_OPT_FREQ/2-methylpropane.out | .out |  |  | Y | Y | Y | Y | N | -158.332606869439 | -158.19367576 | -15