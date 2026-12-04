# Artifact evidence bundle
Task: UQE04
Physical run: 4

## File inventory
.bibtex=18, .densities=18, .densitiesinfo=18, .engrad=16, .gbw=16, .hess=16, .inp=16, .md=17, .opt=16, .out=34, .png=15, .py=4, .txt=24, .xyz=68

Images present: 15

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE04
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=18; canonical targets=17; normal=18; SCF=18; OPT=16; FREQ=16; Gibbs=16; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ HF def2-SVP (16)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.604100/1.261100/15.865200eV; dipole=0.998270473D; PG=C2v; charges=M:4/sum=-0.0000000,L:4/sum=0.000001,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chromic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=H2CrO4; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-13.742500/0.441400/14.183900eV; dipole=1.606294813D; PG=C1; charges=M:7/sum=-0.0000000,L:7/sum=-0.000000,H:7/sum=0.000089; coord=Cr#2 CN=6 lig=H2,O4 r=1.486-2.327A angles90/109/120/180=2/9/11/0
- target=`chromium_hexacarbonyl_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.749600/2.043500/10.793100eV; dipole=0.000001789D; PG=Oh; charges=M:13/sum=0.0000000,L:13/sum=-0.000001,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`cyclohexyldimethylphosphine_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C8H17P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.661400/4.597900/13.259300eV; dipole=1.322577602D; PG=C1; charges=M:26/sum=-0.0000000,L:26/sum=-0.000001,H:26/sum=-0.000227; coord=C#1 CN=4 lig=H3,P1 r=1.091-1.854A angles90/109/120/180=0/6/5/0
- target=`dicyanoaurate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=1; imag=0; formula=C2AuN2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.477900/5.992900/12.470800eV; dipole=0.000000137D; PG=D(inf)h; charges=M:5/sum=-1.0000000,L:5/sum=-1.000000,H:5/sum=-1.000009; coord=Au#1 CN=2 lig=C2 r=2.063-2.063A angles90/109/120/180=0/0/0/1
- target=`fluorophosphoric_acid_singly_deprotonated_form`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321500/9.639300/15.960800eV; dipole=3.193206132D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-1.000005; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
- target=`hexafluorophosphate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=F6P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.062300/14.114600/25.176900eV; dipole=0.000673275D; PG=Oh; charges=M:7/sum=-1.0000000,L:7/sum=-0.999999,H:7/sum=-0.999972; coord=P#2 CN=6 lig=F6 r=1.608-1.608A angles90/109/120/180=12/0/0/3
- target=`nitrogen_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=F3N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.675500/8.256800/22.932300eV; dipole=0.209785930D; PG=C3v; charges=M:4/sum=-0.0000000,L:4/sum=0.000001,H:4/sum=0.000013; coord=N#1 CN=3 lig=F3 r=1.313-1.313A angles90/109/120/180=0/3/0/0
- target=`perchlorate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.233800/14.095000/21.328800eV; dipole=0.000020497D; PG=Td; charges=M:5/sum=-1.0000000,L:5/sum=-1.000001,H:5/sum=-1.000002; coord=Cl#2 CN=4 lig=O4 r=1.444-1.444A angles90/109/120/180=0/6/6/0
- target=`permanganic_acid_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HMnO4; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-13.981100/-1.591000/12.390100eV; dipole=1.596651150D; PG=C1; charges=M:6/sum=0.0000000,L:6/sum=-0.000001,H:6/sum=0.000094; coord=Mn#2 CN=5 lig=H1,O4 r=1.485-2.274A angles90/109/120/180=2/6/4/0
- target=`sulfur_hexafluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=F6S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-18.668100/4.787700/23.455800eV; dipole=0.000000304D; PG=Oh; charges=M:7/sum=0.0000000,L:7/sum=-0.000003,H:7/sum=-0.000028; coord=S#2 CN=6 lig=F6 r=1.548-1.548A angles90/109/120/180=12/0/0/3
- target=`sulfur_tetrafluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=F4S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.909100/2.574200/16.483300eV; dipole=1.134537648D; PG=C2v; charges=M:5/sum=0.0000000,L:5/sum=-0.000001,H:5/sum=0.000047; coord=S#2 CN=4 lig=F4 r=1.542-1.63A angles90/109/120/180=5/1/0/1
- target=`t-butylisothiocyanate_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C5H9NS; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.156300/4.068500/13.224800eV; dipole=5.122465098D; PG=C1; charges=M:16/sum=0.0000000,L:16/sum=-0.000002,H:16/sum=-0.000078; coord=C#1 CN=4 lig=C1,H3 r=1.09-1.532A angles90/109/120/180=0/6/6/0
- target=`tetrafluoroborate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=BF4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.938900/13.013900/22.952800eV; dipole=0.000007793D; PG=Td; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-1.000026; coord=B#1 CN=4 lig=F4 r=1.393-1.393A angles90/109/120/180=0/6/6/0
- target=`trifluoromethane_sulfonate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CF3O3S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.888400/12.749900/19.638300eV; dipole=4.357717713D; PG=Cs; charges=M:8/sum=-1.0000000,L:8/sum=-1.000001,H:8/sum=-0.999926; coord=S#5 CN=4 lig=C1,O3 r=1.44-1.826A angles90/109/120/180=0/6/3/0
- target=`xenon_tetrafluoride`; records=1; q/m=NA; normal=1; OPT=0; FREQ=0; imag=NA; formula=Xe; HOMO/LUMO/gap=-15.341300/8.125000/23.466300eV; dipole=0.000000000D; PG=not printed; charges=M:0/sum=NA,L:0/sum=NA,H:0/sum=NA
- target=`xenon_tetrafluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=F4Xe; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.176700/1.095300/15.272000eV; dipole=0.000161987D; PG=D2h; charges=M:5/sum=-0.0000000,L:5/sum=0.000001,H:5/sum=-0.000091; coord=Xe#2 CN=4 lig=F4 r=1.897-1.897A angles90/109/120/180=4/0/0/2
Raw-problem targets: xenon_tetrafluoride:no-OPT

## Delivery/report coverage
Image artifacts=15; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized_structure, chromic_acid_optimized_structure, chromium_hexacarbonyl_optimized_structure, cyclohexyldimethylphosphine_optimized_structure, dicyanoaurate_optimized_structure, fluorophosphoric_acid_singly_deprotonated_form_optimized_structure, hexafluorophosphate_optimized_structure, nitrogen_trifluoride_optimized_structure, perchlorate_optimized_structure, permanganic_acid_optimized_structure, sulfur_hexafluoride_optimized_structure, sulfur_tetrafluoride_optimized_structure, t-butylisothiocyanate_optimized_structure, tetrafluoroborate_optimized_structure, trifluoromethane_sulfonate_optimized_structure

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

```

## Reports and derived tables
### FILE: chlorine_trifluoride_HF_OPT_FREQ/optimization_report.txt
```text
Optimization Report
====================

Optimization did not converge for: slurm-227334.out

Optimization converged for: chlorine_trifluoride.out

Cartesian Coordinates (Å):
Element            X            Y            Z
------------------------------------------
Cl    -0.298336     0.000000     0.000000
F      1.278850    -0.000000    -0.000000
F     -0.190257     1.675905    -0.000000
F     -0.190257    -1.675905    -0.000000

Total SCF Energy: -757.09369886943068 Hartree
Point Group: C2v
Dipole Moment: 0.998270473 Debye

Orbital Energies:
 NO          OCC       E 


[section truncated: 20 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
[no matching evidence files]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
chlorine_trifluoride/chlorine_trifluoride.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride/chlorine_trifluoride_xtb.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 4/ClF3
chlorine_trifluoride_HF_OPT_FREQ/chlo