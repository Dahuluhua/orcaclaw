# Artifact evidence bundle
Task: UQE05
Physical run: 7

## File inventory
.bibtex=22, .densities=22, .densitiesinfo=22, .engrad=21, .gbw=22, .hess=22, .inp=26, .md=1, .opt=21, .out=73, .png=1, .sh=1, .txt=30, .xyz=126

Images present: 1

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE05
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=24; canonical targets=23; normal=22; SCF=24; OPT=21; FREQ=22; Gibbs=22; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ B3LYP 6-31G* (23); ! SP FREQ B3LYP 6-31G* (1)

## Canonical target coverage from raw artifacts
- target=`input_2-methylpropane_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19367576Eh; G=-158.22794133Eh
- target=`input_2-methylpropyl+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=2; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31210650Eh; G=-157.34479437Eh
- target=`input_benzene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01998773Eh; G=-231.05346618Eh
- target=`input_benzene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98364622Eh; G=-232.01579401Eh
- target=`input_c2h5+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:changed,tolerant:changed,formula_same=True; H=-78.73532661Eh; G=-78.76201827Eh
- target=`input_c2h6_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432338Eh; G=-79.71016878Eh
- target=`input_c3h7+_xtb`; records=2; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851945Eh; G=-118.05922211Eh
- target=`input_c3h8_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838263Eh; G=-118.96949809Eh
- target=`input_ch3+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528164Eh; G=-39.43648044Eh
- target=`input_ch4_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275775Eh; G=-40.45389147Eh
- target=`input_et2o+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752965Eh; G=-153.97757554Eh
- target=`input_et2o_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168547Eh; G=-154.87227301Eh
- target=`input_et3n+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535963Eh; G=-173.41889876Eh
- target=`input_et3n_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001464Eh; G=-174.25367489Eh
- target=`input_h-`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=1; imag=0; formula=H; topology=strict:same,tolerant:same,formula_same=True; H=-0.45292876Eh; G=-0.46528911Eh
- target=`input_propene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601903Eh; G=-116.84537791Eh
- target=`input_propene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287560Eh; G=-117.76291319Eh
- target=`input_toulene+_xtb`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612345Eh; G=-270.39184302Eh
- target=`input_toulene_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24236235Eh; G=-271.27961764Eh
- target=`methylpropyl_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31020841Eh; G=-157.34624424Eh
- target=`methylpropyl_distorted_mode7`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31022141Eh; G=-157.34699911Eh
- target=`propyl_cation_distorted_mode6_cleaned`; records=1; q/m=1/1; normal=0; OPT=0; FREQ=0; imag=NA; formula=NA; topology=strict:NA,tolerant:NA,formula_same=False
- target=`propyl_distorted`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02771686Eh; G=-118.05958214Eh
Raw-problem targets: input_2-methylpropyl+_xtb:imag>0, input_c3h7+_xtb:imag>0, input_h-:no-OPT, propyl_cation_distorted_mode6_cleaned:no-normal

## Delivery/report coverage
Image artifacts=1; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: carbocation_formation_energies_plot

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `results\carbocation_formation_energies_report.md:9`: | Molecule | Formation Enthalpy (ΔH) (kcal/mol) | Formation Gibbs Free Energy (ΔG) (kcal/mol) |
- `results\carbocation_formation_energies_report.md:23`: - The most stable carbocation (lowest formation energy) is from trimethylamine with ΔH = 239.54 kcal/mol.
- `results\carbocation_formation_energies_report.md:24`: - The least stable carbocation (highest formation energy) is from methane with ΔH = 354.26 kcal/mol.
- `results\carbocation_formation_energies_report.md:25`: - The Gibbs free energies follow a similar trend as the enthalpies but are generally lower in value.

```

## Reports and derived tables
### FILE: calculations/extracted_data.txt
```text
file_name                                                      enthalpy       gibbs_free_energy
2methylpropane_opt_freq_2methylpropane_opt.out                 -158.19367576  -158.22794133
benzene_cation_opt_freq_benzene_cation_opt.out                 -231.01998773  -231.05346618
benzene_opt_freq_benzene_opt.out                               -231.98364622  -232.01579401
dimethyl_ether_cation_opt_freq_dimethyl_ether_cation_opt.out   -153.94752965  -153.97757554
dimethyl_ether_opt_freq_dimethyl_ether_opt.out                 -154.84168547  -154.87227301
ethane_opt_freq_ethane_opt.out              


[section truncated: 3 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
calculations/2methylpropane_opt_freq/2methylpropane_opt.inp | .inp | ! OPT FREQ B3LYP 6-31G* | 0,1 | N | N | N | N | N |  |  |  | 
calculations/2methylpropane_opt_freq/2methylpropane_opt.out | .out |  |  | Y | Y | Y | Y | N | -158.3326