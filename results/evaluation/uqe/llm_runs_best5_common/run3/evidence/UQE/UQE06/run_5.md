# Artifact evidence bundle
Task: UQE06
Physical run: 5

## File inventory
.bibtex=25, .densities=25, .densitiesinfo=25, .engrad=24, .gbw=25, .hess=25, .inp=25, .md=2, .opt=24, .out=95, .png=5, .sh=1, .txt=32, .xyz=152

Images present: 5

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE06
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=25; canonical targets=25; normal=25; SCF=25; OPT=24; FREQ=25; Gibbs=25; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (24); ! SP FREQ B3LYP 6-31G* (1)

## Canonical target coverage from raw artifacts
- target=`2-methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19369034Eh; G=-158.22795525Eh
- target=`allyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601770Eh; G=-116.84472327Eh
- target=`benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98363977Eh; G=-232.01409528Eh
- target=`benzyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35611825Eh; G=-270.39183299Eh
- target=`dimethylether_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168991Eh; G=-154.87227693Eh
- target=`ethane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432323Eh; G=-79.71016849Eh
- target=`ethyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73532166Eh; G=-78.76201270Eh
- target=`ethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C2H5; topology=strict:same,tolerant:same,formula_same=True; H=-78.73224215Eh; G=-78.75883986Eh
- target=`hydride_initial`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`methane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275670Eh; G=-40.45389043Eh
- target=`methoxymethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752304Eh; G=-153.97756605Eh
- target=`methyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528213Eh; G=-39.43648095Eh
- target=`phenyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01997735Eh; G=-231.05345695Eh
- target=`propane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838014Eh; G=-118.96949940Eh
- target=`propene_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287474Eh; G=-117.76290986Eh
- target=`propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73055274Eh; G=-117.75963494Eh
- target=`propyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771972Eh; G=-118.05957891Eh
- target=`propyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02850718Eh; G=-118.05920817Eh
- target=`tert-butyl_cation_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31021742Eh; G=-157.34616120Eh
- target=`tert-butyl_cation_distorted2`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31116231Eh; G=-157.34594117Eh
- target=`tert-butyl_cation_distorted3`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31117400Eh; G=-157.34571058Eh
- target=`tert-butyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.30987636Eh; G=-157.34290729Eh
- target=`toluene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24235237Eh; G=-271.27951976Eh
- target=`trimethylamine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001427Eh; G=-174.25367543Eh
- target=`trimethylaminomethyl_cation_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535323Eh; G=-173.41888985Eh
Raw-problem targets: ethyl_cation_xtb:imag>0, hydride_initial:no-OPT, propene_xtb:imag>0, propyl_cation_xtb:imag>0, tert-butyl_cation_distorted2:imag>0, tert-butyl_cation_distorted3:imag>0, tert-butyl_cation_xtb:imag>0

## Delivery/report coverage
Image artifacts=5; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: 2-methylpropane, carbocation_formation_energies, tert-butyl_cation_distorted3, trimethylamine, trimethylaminomethyl_cation

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\carbocation_formation_energies.md:3`: | R-H Molecule | R-H SMILES | R+ Carbocation | R+ SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |
- `results\carbocation_formation_report.md:4`: This report presents the results of DFT calculations (B3LYP/6-31G*) for carbocation formation energies according to the reaction:
- `results\carbocation_formation_report.md:17`: | R-H Molecule | R-H SMILES | R+ Carbocation | R+ SMILES | ΔH (kcal/mol) | ΔG (kcal/mol) |

```

## Reports and derived tables
### FILE: extracted_data.txt
```text
file_name                                                            enthalpy       gibbs_free_energy
2-methylpropane_optfreq_2-methylpropane.out                          -158.19369034  -158.22795525
allyl_cation_optfreq_allyl_cation.out                                -116.81601770  -116.84472327
benzene_optfreq_benzene.out                                          -231.98363977  -232.01409528
benzyl_cation_optfreq_benzyl_cation.out                              -270.35611825  -270.39183299
dimethylether_optfreq_dimethylether.out                              -154.84168991  -154.87227693
ethane_optfreq_ethane


[section truncated: 3 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
2-methylpropane_optfreq/2-methylpropane.inp | .inp | ! OPT FREQ B3LYP 6-31G* | 0,1 | N | N | N | N | N |  |  |  | 
2-methylpropane_optfreq/2-methylpropane.out | .out |  |  | Y | Y | Y | Y | N | -158.332617241480 | -158.19369034 | -158.