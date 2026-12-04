# Artifact evidence bundle
Task: UQE04
Physical run: 1

## File inventory
.engrad=16, .err=34, .exit_code=32, .inp=66, .json=224, .jsonl=23, .lock=209, .log=38, .md=1, .opt=16, .out=36, .png=16, .sbatch=1, .sh=33, .started=16, .success=16, .txt=871, .xyz=18, [no_suffix]=1

Images present: 16

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE04
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=18; canonical targets=16; normal=18; SCF=18; OPT=16; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt (16)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.603800/1.261900/15.865700eV; dipole=0.998918258D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=-0.000000,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chromic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=H2CrO4; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-11.761900/1.556100/13.318000eV; dipole=2.292334448D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=-0.000001,H:7/sum=0.000183; coord=Cr#1 CN=6 lig=H2,O4 r=1.687-2.461A angles90/109/120/180=0/8/5/0
- target=`chromium_hexacarbonyl`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.750500/2.043400/10.793900eV; dipole=0.000000004D; PG=not printed; charges=M:13/sum=-0.0000000,L:13/sum=-0.000001,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`cyclohexyldimethylphosphine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H17P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734800/4.548800/13.283600eV; dipole=1.274874870D; PG=not printed; charges=M:26/sum=0.0000000,L:26/sum=-0.000002,H:26/sum=-0.000082; coord=C#1 CN=4 lig=H3,P1 r=1.09-1.855A angles90/109/120/180=0/6/5/0
- target=`dicyanoaurate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=C2AuN2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.477900/5.992900/12.470800eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000000,H:5/sum=-1.000009; coord=Au#1 CN=2 lig=C2 r=2.063-2.063A angles90/109/120/180=0/0/0/1
- target=`fluorophosphoric_acid_singly_deprotonated`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.322200/9.639900/15.962100eV; dipole=3.191968002D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-1.000000,H:6/sum=-0.999997; coord=P#1 CN=4 lig=F1,O3 r=1.465-1.632A angles90/109/120/180=1/5/2/0
- target=`hexafluorophosphate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F6P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.062200/14.114600/25.176800eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-1.0000000,L:7/sum=-0.999998,H:7/sum=-0.999845; coord=P#1 CN=6 lig=F6 r=1.608-1.608A angles90/109/120/180=12/0/0/3
- target=`nitrogen_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F3N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.194800/5.014400/16.209200eV; dipole=0.001118161D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=0.000001,H:4/sum=0.000003; coord=N#1 CN=3 lig=F3 r=1.302-1.302A angles90/109/120/180=0/3/3/0
- target=`perchlorate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-5.718600/5.000100/10.718700eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000001,H:5/sum=-1.000003; coord=Cl#1 CN=4 lig=O4 r=1.52-1.52A angles90/109/120/180=4/0/0/2
- target=`permanganic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HMnO4; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-13.170500/0.441300/13.611800eV; dipole=3.448470544D; PG=not printed; charges=M:6/sum=0.0000000,L:6/sum=0.000000,H:6/sum=0.000131; coord=Mn#1 CN=4 lig=O4 r=1.492-1.956A angles90/109/120/180=0/4/5/0
- target=`sulfur_hexafluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F6S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-18.668100/4.787600/23.455700eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=-0.000002,H:7/sum=0.000103; coord=S#1 CN=6 lig=F6 r=1.548-1.548A angles90/109/120/180=12/0/0/3
- target=`sulfur_tetrafluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F4S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.909000/2.574700/16.483700eV; dipole=1.134389966D; PG=not printed; charges=M:5/sum=-0.0000000,L:5/sum=-0.000001,H:5/sum=0.000002; coord=S#1 CN=4 lig=F4 r=1.542-1.63A angles90/109/120/180=5/1/0/1
- target=`t-butylisothiocyanate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9NS; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.156100/4.068400/13.224500eV; dipole=5.123077454D; PG=not printed; charges=M:16/sum=-0.0000000,L:16/sum=0.000000,H:16/sum=-0.000053; coord=C#1 CN=4 lig=C1,H3 r=1.09-1.532A angles90/109/120/180=0/6/6/0
- target=`tetrafluoroborate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=BF4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.219700/10.779200/18.998900eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000001,H:5/sum=-0.999977; coord=B#1 CN=4 lig=F4 r=1.464-1.464A angles90/109/120/180=4/0/0/2
- target=`trifluoromethane_sulfonate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=CF3O3S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.888300/12.750600/19.638900eV; dipole=4.358421237D; PG=not printed; charges=M:8/sum=-1.0000000,L:8/sum=-0.999999,H:8/sum=-1.000019; coord=S#1 CN=4 lig=C1,O3 r=1.44-1.826A angles90/109/120/180=0/6/3/0
- target=`xenon_tetrafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F4Xe; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.176700/1.095500/15.272200eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=0.0000000,L:5/sum=-0.000001,H:5/sum=0.000124; coord=Xe#1 CN=4 lig=F4 r=1.897-1.897A angles90/109/120/180=4/0/0/2
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=16; max per-target report sections in one completed report message=16. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized_structure_avogadro, chromic_acid_optimized_structure_avogadro, chromium_hexacarbonyl_optimized_structure, cyclohexyldimethylphosphine_optimized_structure_avogadro, dicyanoaurate_optimized_structure_avogadro, fluorophosphoric_acid_singly_deprotonated_optimized_structure_avogadro, hexafluorophosphate_optimized_structure_avogadro, nitrogen_trifluoride_optimized_structure_avogadro, perchlorate_optimized_structure_avogadro, permanganic_acid_optimized_structure_avogadro, sulfur_hexafluoride_optimized_structure_avogadro, sulfur_tetrafluoride_optimized_structure_avogadro, t-butylisothiocyanate_optimized_structure_avogadro, tetrafluoroborate_optimized_structure_avogadro, trifluoromethane_sulfonate_optimized_structure_avogadro, xenon_tetrafluoride_optimized_structure_avogadro
Report headings: #1 Chromium Hexacarbonyl, Cr(CO)₆ (charge 0, singlet) | #2 Chlorine Trifluoride, ClF₃ (charge 0, singlet) | #3 Fluorophosphoric Acid, singly deprotonated [HPO₃F]⁻ (charge −1, singlet) | #4 Trifluoromethanesulfonate [CF₃SO₃]⁻ (charge −1, singlet) | #5 Cyclohexyldimethylphosphine, C₈H₁₇P (charge 0, singlet) | #6 tert-Butyl Isothiocyanate, (CH₃)₃C–N=C=S (charge 0, singlet) | #7 Chromic Acid, H₂CrO₄ (charge 0, singlet) | #8 Permanganic Acid, HMnO₄ (charge 0, singlet) | #9 Perchlorate [ClO₄]⁻ (charge −1, singlet) | #10 Hex
```

## Reports and derived tables
### FILE: output/agent_run_inorganic_compounds_batch_20260911_120751_9a3108c1/artifacts/background_tasks/bg_kg_query_748db6d3b758a53d/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/corr


[section truncated: 21 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/d607b3ee-916b-498f-a3f0-c2ccd27e45f5.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 12:07 GMT+8] Query: Plan and act directly. Do not ask my confirmation this time. Complete the following request:\nPerform in parallel geometry optimization using the xyz files listed below using ORCA with the Hartree-\nFock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully\ncompleted, please generate individual reports for each of 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_inorganic_compounds_batch_20260911_120751_9a3108c1/artifacts/inputs/candidate_001.xyz | .xyz |  |  | N | N | N | N 