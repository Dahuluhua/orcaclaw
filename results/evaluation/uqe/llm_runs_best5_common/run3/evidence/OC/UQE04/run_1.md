# Artifact evidence bundle
Task: UQE04
Physical run: 1

## File inventory
.engrad=32, .err=74, .exit_code=70, .failed=3, .inp=129, .json=438, .jsonl=56, .lock=426, .log=90, .md=4, .opt=35, .out=78, .png=16, .sbatch=4, .sh=78, .started=35, .success=32, .txt=1696, .xyz=121, [no_suffix]=1

Images present: 16

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE04
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=39; canonical targets=16; normal=36; SCF=39; OPT=30; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt (19); ! HF def2-SVP Opt UseSym (16)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride`; records=2; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.505300/0.139700/13.645000eV; dipole=0.000000046D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=0.000001,H:4/sum=0.000043; coord=Cl#1 CN=3 lig=F3 r=1.703-1.703A angles90/109/120/180=0/3/3/0
- target=`chromic_acid`; records=3; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=H2CrO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.061600/-2.510300/7.551300eV; dipole=0.000000008D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=0.000001,H:7/sum=0.000198; coord=Cr#1 CN=4 lig=O4 r=1.857-1.883A angles90/109/120/180=4/0/0/2
- target=`chromium_hexacarbonyl`; records=2; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.750400/2.043400/10.793800eV; dipole=0.000000000D; PG=not printed; charges=M:13/sum=0.0000000,L:13/sum=-0.000001,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`cyclohexyldimethylphosphine`; records=2; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=C8H17P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734800/4.548800/13.283600eV; dipole=1.274874870D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=-0.000000,H:26/sum=-0.000021; coord=C#1 CN=4 lig=H3,P1 r=1.09-1.855A angles90/109/120/180=0/6/5/0
- target=`dicyanoaurate`; records=4; q/m=-1/1; normal=4; OPT=2; FREQ=0; imag=NA; formula=C2AuN2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.477700/5.992900/12.470600eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-1.000009; coord=Au#1 CN=2 lig=C2 r=2.063-2.063A angles90/109/120/180=0/0/0/1
- target=`fluorophosphoric_acid_singly_deprotonated_form`; records=2; q/m=-1/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.085000/9.387600/15.472600eV; dipole=2.638453425D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-1.000049; coord=P#2 CN=4 lig=F1,O3 r=1.47-1.64A angles90/109/120/180=1/4/5/0
- target=`hexafluorophosphate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=3.687700/11.654700/7.967000eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-1.0000000,L:7/sum=-0.999998,H:7/sum=-0.999845; coord=P#1 CN=6 lig=F6 r=1.608-1.608A angles90/109/120/180=12/0/0/3
- target=`nitrogen_trifluoride`; records=3; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=F3N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.676300/8.255900/22.932200eV; dipole=0.210126554D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=-0.000001,H:4/sum=0.000011; coord=N#2 CN=3 lig=F3 r=1.313-1.313A angles90/109/120/180=0/3/0/0
- target=`perchlorate`; records=2; q/m=-1/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=ClO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.233900/14.094200/21.328100eV; dipole=0.000000086D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-0.999870; coord=Cl#2 CN=4 lig=O4 r=1.444-1.444A angles90/109/120/180=0/6/6/0
- target=`permanganic_acid`; records=2; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=HMnO4; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-12.654000/0.361800/13.015800eV; dipole=2.428589516D; PG=not printed; charges=M:6/sum=0.0000000,L:6/sum=0.000002,H:6/sum=0.000173; coord=Mn#1 CN=4 lig=O4 r=1.492-2.766A angles90/109/120/180=1/3/3/0
- target=`sulfur_hexafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.481900/0.859600/8.341500eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=-0.000001,H:7/sum=0.000103; coord=S#1 CN=6 lig=F6 r=1.548-1.548A angles90/109/120/180=12/0/0/3
- target=`sulfur_tetrafluoride`; records=2; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=F4S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.106800/0.766500/11.873300eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-0.0000000,L:5/sum=0.000000,H:5/sum=-0.000229; coord=S#2 CN=4 lig=F4 r=1.706-1.706A angles90/109/120/180=0/6/6/0
- target=`t-butylisothiocyanate`; records=3; q/m=0/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=C5H9NS; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.156100/4.068400/13.224500eV; dipole=5.123077454D; PG=not printed; charges=M:16/sum=-0.0000000,L:16/sum=0.000000,H:16/sum=-0.000053; coord=C#1 CN=4 lig=C1,H3 r=1.09-1.532A angles90/109/120/180=0/6/6/0
- target=`tetrafluoroborate`; records=2; q/m=-1/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=BF4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.938800/13.013900/22.952700eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000000,H:5/sum=-0.999971; coord=B#1 CN=4 lig=F4 r=1.393-1.393A angles90/109/120/180=0/6/6/0
- target=`trifluoromethane_sulfonate`; records=2; q/m=-1/1; normal=2; OPT=2; FREQ=0; imag=NA; formula=CF3O3S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.887600/12.752600/19.640200eV; dipole=4.360883122D; PG=not printed; charges=M:8/sum=-1.0000000,L:8/sum=-1.000000,H:8/sum=-1.000035; coord=S#2 CN=4 lig=C1,O3 r=1.44-1.826A angles90/109/120/180=0/6/3/0
- target=`xenon_tetrafluoride`; records=4; q/m=0/1; normal=4; OPT=2; FREQ=0; imag=NA; formula=F4Xe; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.176700/1.095500/15.272200eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=0.0000000,L:5/sum=-0.000001,H:5/sum=0.000124; coord=Xe#1 CN=4 lig=F4 r=1.897-1.897A angles90/109/120/180=4/0/0/2
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=16; max per-target report sections in one completed report message=16. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized_structure_avogadro, chromic_acid_optimized_structure_avogadro, chromium_hexacarbonyl_optimized_structure_avogadro, cyclohexyldimethylphosphine_optimized_structure_avogadro, dicyanoaurate_optimized_structure_avogadro, fluorophosphoric_acid_singly_deprotonated_form_optimized_structure_avogadro, hexafluorophosphate_optimized_structure_avogadro, nitrogen_trifluoride_optimized_structure_avogadro, perchlorate_optimized_structure_avogadro, permanganic_acid_optimized_structure_avogadro, sulfur_hexafluoride_optimized_structure_avogadro, sulfur_tetrafluoride_optimized_structure_avogadro, t-butylisothiocyanate_optimized_structure_avogadro, tetrafluoroborate_optimized_structure_avogadro, trifluoromethane_sulfonate_optimized_structure_avogadro, xenon_tetrafluoride_optimized_structure_avogadro
Report headings: #1 Chromium hexacarbonyl — Cr(CO)₆ (charge 0, multiplicity 1) | #2 Chlorine trifluoride — ClF₃ (charge 0, multiplicity 1) | #3 Fluorophosphoric acid, deprotonated — HPO₃F⁻ (charge −1, mult. 1) | #4 Trifluoromethanesulfonate — CF₃SO₃⁻ (charge −1, mult. 1) | #5 Cyclohexyldimethylphosphine — C₆H₁₁P(CH₃)₂ (charge 0, mult. 1) | #6 tert-Butyl isothiocyanate — (CH₃)₃C–N=C=S (charge 0, mult. 1) | #7 Chromic acid — H₂CrO₄ (charge 0, mult. 1) | #8 Permanganic acid — HMnO₄ (charge 0, mult. 1)
```

## Reports and derived tables
### FILE: output/agent_run_inorganic_compounds_batch_20260911_235058_5419ab14/artifacts/background_tasks/bg_kg_query_2fd38185ca60125a/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/corr


[section truncated: 30 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/79afb207-6d3c-4e5b-b83d-1f244481c150.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 23:50 GMT+8] Query: Plan and act directly. Do not ask my confirmation this time. Complete the following request:\nPerform in parallel geometry optimization using the xyz files listed below using ORCA with the Hartree-\nFock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully\ncompleted, please generate individual reports for each of 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_inorganic_compounds_batch_20260911_235058_5419ab14/artifacts/inputs/chlorine_trifluoride.inp | .inp |