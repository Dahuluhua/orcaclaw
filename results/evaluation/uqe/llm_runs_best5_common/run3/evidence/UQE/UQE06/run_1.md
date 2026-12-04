# Artifact evidence bundle
Task: UQE06
Physical run: 1

## File inventory
.bibtex=23, .densities=23, .densitiesinfo=23, .engrad=22, .gbw=23, .hess=23, .inp=23, .opt=22, .out=72, .png=1, .sh=1, .txt=31, .xyz=110

Images present: 1

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE06
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=23; canonical targets=23; normal=23; SCF=23; OPT=22; FREQ=23; Gibbs=23; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* OPT FREQ (22); ! B3LYP 6-31G* SP FREQ (1)

## Canonical target coverage from raw artifacts
- target=`2-methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19369035Eh; G=-158.22795526Eh
- target=`allyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81602206Eh; G=-116.84538326Eh
- target=`benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98363978Eh; G=-232.01409528Eh
- target=`benzyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612459Eh; G=-270.39118343Eh
- target=`dimethyl_ether_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168992Eh; G=-154.87227693Eh
- target=`dimethylaminomethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535374Eh; G=-173.41888694Eh
- target=`ethane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432322Eh; G=-79.71016848Eh
- target=`ethyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73532814Eh; G=-78.76201997Eh
- target=`ethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73223986Eh; G=-78.75883679Eh
- target=`hydride_ion_initial`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`methane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275670Eh; G=-40.45389043Eh
- target=`methoxymethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752488Eh; G=-153.97757426Eh
- target=`methyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528202Eh; G=-39.43648084Eh
- target=`phenyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01997718Eh; G=-231.05345581Eh
- target=`propane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838012Eh; G=-118.96949938Eh
- target=`propene_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287474Eh; G=-117.76290986Eh
- target=`propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73055274Eh; G=-117.75963494Eh
- target=`propyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771775Eh; G=-118.05969331Eh
- target=`propyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851841Eh; G=-118.05922394Eh
- target=`tert-butyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31022549Eh; G=-157.34647341Eh
- target=`tert-butyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.30987087Eh; G=-157.34291308Eh
- target=`toluene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24235237Eh; G=-271.27951974Eh
- target=`trimethylamine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001427Eh; G=-174.25367542Eh
Raw-problem targets: ethyl_cation_xtb:imag>0, hydride_ion_initial:no-OPT, propene_xtb:imag>0, propyl_cation_xtb:imag>0, tert-butyl_cation_xtb:imag>0

## Delivery/report coverage
Image artifacts=1; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: tert-butyl_cation_distorted_v006

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\carbocation_formation_energies.txt:5`: | R-H Molecule | R+ Carbocation | ΔH (kcal/mol) | ΔG (kcal/mol) |

```

## Reports and derived tables
### FILE: extracted_data.txt
```text
file_name                                                                 enthalpy       gibbs_free_energy
2-methylpropane_B3LYP_opt_freq_2-methylpropane.out                        -158.19369035  -158.22795526
allyl_cation_B3LYP_opt_freq_allyl_cation.out                              -116.81602206  -116.84538326
benzene_B3LYP_opt_freq_benzene.out                                        -231.98363978  -232.01409528
benzyl_cation_B3LYP_opt_freq_benzyl_cation.out                            -270.35612459  -270.39118343
dimethylaminomethyl_cation_B3LYP_opt_freq_dimethylaminomethyl_cation.out  -173.38535374  -173.


[section truncated: 2 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2-methylpropane_B3LYP_opt_freq/2-methylpropane.inp | .inp | ! B3LYP 6-31G* OPT FREQ | 0,1 | N | N | N | N | N |  |  |  | 
2-methylpropane_B3LYP_opt_freq/2-methylpropane.out | .out |  |  | Y | Y | Y | Y | N | -158.332617243372 | -158.19