# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=4; canonical targets=4; normal=4; SCF=4; OPT=4; FREQ=4; Gibbs=4; TDDFT=0; fosc(P2)=0.
Methods observed: ! OPT FREQ HF def2-SVP (4)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride_distorted`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.604000/1.261500/15.865500eV; dipole=0.999411074D; PG=Cs; charges=M:4/sum=-0.0000000,L:4/sum=0.000000,H:4/sum=0.000028; coord=Cl#2 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chlorine_trifluoride_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=2; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.505300/0.140700/13.646000eV; dipole=0.000334150D; PG=C2v; charges=M:4/sum=-0.0000000,L:4/sum=0.000000,H:4/sum=-0.000011; coord=Cl#2 CN=3 lig=F3 r=1.703-1.703A angles90/109/120/180=0/3/3/0
- target=`chromium_hexacarbonyl_xtb`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.749400/2.043500/10.792900eV; dipole=0.001369365D; PG=C1; charges=M:13/sum=0.0000000,L:13/sum=0.000002,H:13/sum=0.000182; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphoric_acid_deprotonated_initial`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.321900/9.639500/15.961400eV; dipole=3.192876456D; PG=C1; charges=M:6/sum=-1.0000000,L:6/sum=-1.000000,H:6/sum=-1.000006; coord=P#2 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
Raw-problem targets: chlorine_trifluoride_xtb:imag>0

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_opt_2, chromium_hexacarbonyl_opt, fluorophosphoric_acid_deprotonated_opt

## Candidate-produced result tables / formula blocks (verbatim excerpts)
[no task-specific result table/formula block met deterministic threshold]

## Completed assistant result excerpts (claims require raw-artifact corroboration)
[no completed assistant result met deterministic threshold]

## Additional property-dense completed excerpts
[none]

## Additional source-line provenance
- `fluorophosphoric_acid\optimization_report.txt:77`: Loewdin Atomic Charges:
- `fluorophosphoric_acid\optimization_report.txt:78`: Index Element       Charge
- `fluorophosphoric_acid\optimization_report.txt:87`: Hirshfeld Atomic Charges:
- `fluorophosphoric_acid\optimization_report.txt:88`: Index Element       Charge
