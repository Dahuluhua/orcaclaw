# Artifact evidence bundle
Task: UQE06
Physical run: 9

## File inventory
.bibtex=24, .densities=24, .densitiesinfo=24, .engrad=23, .gbw=24, .ges=1, .hess=24, .inp=24, .opt=23, .out=73, .sh=1, .txt=32, .xyz=135

Images present: 0

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE06
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=24; canonical targets=24; normal=24; SCF=24; OPT=23; FREQ=24; Gibbs=24; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ (23); ! B3LYP 6-31G* SP FREQ (1)

## Canonical target coverage from raw artifacts
- target=`2methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19369036Eh; G=-158.22795529Eh
- target=`allylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81602096Eh; G=-116.84472777Eh
- target=`benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98363976Eh; G=-232.01409527Eh
- target=`benzylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612162Eh; G=-270.39183523Eh
- target=`dimethylaminomethylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535373Eh; G=-173.41888693Eh
- target=`dimethylether_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168991Eh; G=-154.87227692Eh
- target=`ethane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432322Eh; G=-79.71016848Eh
- target=`ethylcation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73532667Eh; G=-78.76201800Eh
- target=`ethylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73223986Eh; G=-78.75883679Eh
- target=`hydride_initial`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`methane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275670Eh; G=-40.45389043Eh
- target=`methoxymethylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752488Eh; G=-153.97757426Eh
- target=`methylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528202Eh; G=-39.43648084Eh
- target=`phenylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01997961Eh; G=-231.05345909Eh
- target=`propane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838012Eh; G=-118.96949938Eh
- target=`propene_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287474Eh; G=-117.76290986Eh
- target=`propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73055274Eh; G=-117.75963494Eh
- target=`propylcation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771910Eh; G=-118.05959600Eh
- target=`propylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02850965Eh; G=-118.05921174Eh
- target=`tertbutylcation_distorted_mode6`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31022549Eh; G=-157.34647372Eh
- target=`tertbutylcation_distorted_mode7`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31115745Eh; G=-157.34550329Eh
- target=`tertbutylcation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.30987086Eh; G=-157.34291307Eh
- target=`toluene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24235237Eh; G=-271.27951971Eh
- target=`trimethylamine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001428Eh; G=-174.25367543Eh
Raw-problem targets: ethylcation_xtb:imag>0, hydride_initial:no-OPT, propene_xtb:imag>0, propylcation_xtb:imag>0, tertbutylcation_xtb:imag>0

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
### FILE: calculations/extracted_data.txt
```text
file_name                                                                    enthalpy       gibbs_free_energy
2methylpropane_optfreq_2methylpropane.out                                    -158.19369036  -158.22795529
allylcation_optfreq_allylcation.out                                          -116.81602096  -116.84472777
benzene_optfreq_benzene.out                                                  -231.98363976  -232.01409527
benzylcation_optfreq_benzylcation.out                                        -270.35612162  -270.39183523
dimethylaminomethylcation_optfreq_dimethylaminomethylcation.out   


[section truncated: 2 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
calculations/2methylpropane_optfreq/2methylpropane.inp | .inp | ! B3LYP 6-31G* OPT FREQ | 0,1 | N | N | N | N | N |  |  |  | 
calculations/2methylpropane_optfreq/2methylpropane.out | .out |  |  | Y | Y | Y | Y | N | -158.332617241835 |