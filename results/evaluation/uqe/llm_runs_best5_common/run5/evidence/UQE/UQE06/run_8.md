# Artifact evidence bundle
Task: UQE06
Physical run: 8

## File inventory
.bas0=1, .bas1=1, .bas2=1, .bas3=1, .bas4=1, .bas5=1, .bibtex=23, .densities=23, .densitiesinfo=23, .engrad=22, .gbw=23, .hess=23, .inp=23, .md=1, .opt=22, .out=70, .png=2, .sh=1, .tmp=1, .txt=32, .xyz=126

Images present: 2

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE06
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=23; canonical targets=23; normal=23; SCF=23; OPT=22; FREQ=23; Gibbs=23; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ (22); ! B3LYP 6-31G* SP FREQ (1)

## Canonical target coverage from raw artifacts
- target=`benzene_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01997961Eh; G=-231.05345909Eh
- target=`benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98363977Eh; G=-232.01409528Eh
- target=`dimethylether_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752488Eh; G=-153.97757426Eh
- target=`dimethylether_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168991Eh; G=-154.87227692Eh
- target=`ethane_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73532667Eh; G=-78.76201800Eh
- target=`ethane_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73223986Eh; G=-78.75883679Eh
- target=`ethane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432322Eh; G=-79.71016848Eh
- target=`hydride_anion`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`methane_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528202Eh; G=-39.43648084Eh
- target=`methane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275670Eh; G=-40.45389043Eh
- target=`methylpropane_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31022549Eh; G=-157.34647366Eh
- target=`methylpropane_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.30987086Eh; G=-157.34291308Eh
- target=`methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19369035Eh; G=-158.22795526Eh
- target=`propane_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771910Eh; G=-118.05959600Eh
- target=`propane_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02850965Eh; G=-118.05921174Eh
- target=`propane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838012Eh; G=-118.96949938Eh
- target=`propene_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81602096Eh; G=-116.84472777Eh
- target=`propene_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287474Eh; G=-117.76290986Eh
- target=`propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73055274Eh; G=-117.75963494Eh
- target=`toluene_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612163Eh; G=-270.39183523Eh
- target=`toluene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24235236Eh; G=-271.27951977Eh
- target=`trimethylamine_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535373Eh; G=-173.41888688Eh
- target=`trimethylamine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001427Eh; G=-174.25367543Eh
Raw-problem targets: ethane_cation_xtb:imag>0, hydride_anion:no-OPT, methylpropane_cation_xtb:imag>0, propane_cation_xtb:imag>0, propene_xtb:imag>0

## Delivery/report coverage
Image artifacts=2; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: methylpropane_cation_distorted_geom, toluene_cation_geom

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\carbocation_formation_analysis.txt:3`: The formation of a carbocation from a neutral molecule (R-H -> R+ + H-) requires energy. The calculated enthalpies (ΔH) and Gibbs free energies (ΔG) in kcal/mol provide insight into the relative stability of different carbocations:
- `results\carbocation_formation_analysis.txt:5`: 1. **Stability Trend**: The enthalpy values decrease in the following order:
- `results\carbocation_formation_energies.md:3`: | Neutral Molecule | Neutral SMILES | Carbocation | Carbocation SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `results\carbocation_formation_energies.txt:5`: | Neutral Molecule   | Neutral SMILES | Carbocation                 | Carbocation SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |

```

## Reports and derived tables
### FILE: calculations/extracted_data.txt
```text
file_name                                                         enthalpy       gibbs_free_energy
benzene_cation_opt_freq_benzene_cation.out                        -231.01997961  -231.05345909
benzene_opt_freq_benzene.out                                      -231.98363977  -232.01409528
dimethylether_cation_opt_freq_dimethylether_cation.out            -153.94752488  -153.97757426
dimethylether_opt_freq_dimethylether.out                          -154.84168991  -154.87227692
ethane_cation_opt_freq_ethane_cation_distorted.out                -78.73532667   -78.76201800
ethane_cation_opt_freq_etha


[section truncated: 4 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
calculations/benzene_cation_opt_freq/benzene_cation.inp | .inp | ! B3LYP 6-31G* OPT FREQ | 1,1 | N | N | N | N | N |  |  |  | 
calculations/benzene_cation_opt_freq/benzene_cation.out | .out |  |  | Y | Y | Y | Y | N | -231.110904590501