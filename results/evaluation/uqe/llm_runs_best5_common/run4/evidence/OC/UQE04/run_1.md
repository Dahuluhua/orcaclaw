# Artifact evidence bundle
Task: UQE04
Physical run: 1

## File inventory
.engrad=18, .err=36, .exit_code=34, .inp=84, .json=402, .jsonl=71, .log=72, .md=1, .opt=18, .out=38, .png=16, .sbatch=17, .sh=81, .started=18, .success=18, .txt=914, .xyz=86

Images present: 16

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE04
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=20; canonical targets=16; normal=20; SCF=20; OPT=16; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt Hirshfeld (18)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.505400/0.135900/13.641300eV; dipole=0.007486744D; PG=not printed; charges=M:4/sum=-0.0000000,L:4/sum=0.000001,H:4/sum=0.000041; coord=Cl#1 CN=3 lig=F3 r=1.703-1.703A angles90/109/120/180=0/3/3/0
- target=`chromic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=H2CrO4; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-13.282500/-0.753300/12.529200eV; dipole=3.706948120D; PG=not printed; charges=M:7/sum=0.0000000,L:7/sum=-0.000001,H:7/sum=0.000002; coord=Cr#1 CN=3 lig=O3 r=1.489-1.742A angles90/109/120/180=0/1/3/0
- target=`chromium_hexacarbonyl`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.750200/2.043500/10.793700eV; dipole=0.000000003D; PG=not printed; charges=M:13/sum=-0.0000000,L:13/sum=0.000004,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`cyclohexyldimethylphosphine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H17P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734800/4.548800/13.283600eV; dipole=1.274874870D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=-0.000002,H:26/sum=-0.000082; coord=C#1 CN=4 lig=H3,P1 r=1.09-1.855A angles90/109/120/180=0/6/5/0
- target=`dicyanoaurate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=C2AuN2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.477900/5.992800/12.470700eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000000,H:5/sum=-1.000009; coord=Au#1 CN=2 lig=C2 r=2.063-2.063A angles90/109/120/180=0/0/0/1
- target=`fluorophosphoric_acid_singly_deprotonated`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.085000/9.387600/15.472600eV; dipole=2.638453702D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-1.000009; coord=P#2 CN=4 lig=F1,O3 r=1.47-1.64A angles90/109/120/180=1/4/5/0
- target=`hexafluorophosphate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=3.687700/11.654700/7.967000eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-1.0000000,L:7/sum=-0.999999,H:7/sum=-1.000051; coord=P#1 CN=6 lig=F6 r=1.608-1.608A angles90/109/120/180=12/0/0/3
- target=`nitrogen_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F3N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.676300/8.255900/22.932200eV; dipole=0.210126554D; PG=not printed; charges=M:4/sum=-0.0000000,L:4/sum=-0.000001,H:4/sum=0.000011; coord=N#2 CN=3 lig=F3 r=1.313-1.313A angles90/109/120/180=0/3/0/0
- target=`perchlorate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.233900/14.094200/21.328100eV; dipole=0.000000086D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-1.000015; coord=Cl#2 CN=4 lig=O4 r=1.444-1.444A angles90/109/120/180=0/6/6/0
- target=`permanganic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HMnO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-13.558100/-1.256500/12.301600eV; dipole=2.089607667D; PG=not printed; charges=M:6/sum=-0.0000000,L:6/sum=-0.000000,H:6/sum=0.000066; coord=Mn#1 CN=4 lig=O4 r=1.487-1.67A angles90/109/120/180=0/6/6/0
- target=`sulfur_hexafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.481900/0.859600/8.341500eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=-0.000001,H:7/sum=0.000067; coord=S#1 CN=6 lig=F6 r=1.548-1.548A angles90/109/120/180=12/0/0/3
- target=`sulfur_tetrafluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F4S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.106800/0.766500/11.873300eV; dipole=0.001778962D; PG=not printed; charges=M:5/sum=-0.0000000,L:5/sum=0.000000,H:5/sum=0.000035; coord=S#2 CN=4 lig=F4 r=1.706-1.706A angles90/109/120/180=0/6/6/0
- target=`t-butylisothiocyanate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9NS; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.156100/4.068400/13.224500eV; dipole=5.123077445D; PG=not printed; charges=M:16/sum=-0.0000000,L:16/sum=0.000000,H:16/sum=-0.000053; coord=C#1 CN=4 lig=C1,H3 r=1.09-1.532A angles90/109/120/180=0/6/6/0
- target=`tetrafluoroborate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=BF4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.938900/13.013900/22.952800eV; dipole=0.000017503D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-1.000006; coord=B#1 CN=4 lig=F4 r=1.393-1.393A angles90/109/120/180=0/6/6/0
- target=`trifluoromethane_sulfonate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=CF3O3S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.887600/12.752600/19.640200eV; dipole=4.360883122D; PG=not printed; charges=M:8/sum=-1.0000000,L:8/sum=-1.000000,H:8/sum=-1.000045; coord=S#2 CN=4 lig=C1,O3 r=1.44-1.826A angles90/109/120/180=0/6/3/0
- target=`xenon_tetrafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F4Xe; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.176700/1.095500/15.272200eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=0.0000000,L:5/sum=0.000002,H:5/sum=0.000124; coord=Xe#1 CN=4 lig=F4 r=1.897-1.897A angles90/109/120/180=4/0/0/2
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=16; max per-target report sections in one completed report message=16. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized_structure_avogadro, chromic_acid_optimized_structure_avogadro, chromium_hexacarbonyl_optimized_structure_avogadro, cyclohexyldimethylphosphine_optimized_structure_avogadro, dicyanoaurate_optimized_structure_avogadro, fluorophosphoric_acid_singly_deprotonated_optimized_structure_avogadro, hexafluorophosphate_optimized_structure_avogadro, nitrogen_trifluoride_optimized_structure_avogadro, perchlorate_optimized_structure_avogadro, permanganic_acid_optimized_structure_avogadro, sulfur_hexafluoride_optimized_structure_avogadro, sulfur_tetrafluoride_optimized_structure_avogadro, t-butylisothiocyanate_optimized_structure_avogadro, tetrafluoroborate_optimized_structure_avogadro, trifluoromethane_sulfonate_optimized_structure_avogadro, xenon_tetrafluoride_optimized_structure_avogadro
Report headings: #1 Chromium hexacarbonyl — Cr(CO)₆ (q=0, S=0) | #2 Chlorine trifluoride — ClF₃ (q=0, S=0) | #3 Fluorophosphoric acid (monoanion) — H₂PO₃F⁻ (q=−1, S=0) | #4 Trifluoromethanesulfonate — CF₃SO₃⁻ (q=−1, S=0) | #5 Cyclohexyldimethylphosphine — C₈H₁₇P (q=0, S=0) | #6 tert-Butyl isothiocyanate — (CH₃)₃CNCS (q=0, S=0) | #7 Chromic acid — H₂CrO₄ (q=0, S=0) | #8 Permanganic acid — HMnO₄ (q=0, S=0) | #9 Perchlorate — ClO₄⁻ (q=−1, S=0) | #10 Hexafluorophosphate — PF₆⁻ ⏳ (re-running) | #11 Tetrafluoroborate — BF₄⁻ (q=−1, 
```

## Reports and derived tables
### FILE: output/agent_run_20260911_231757_ef524fe1/artifacts/background_tasks/bg_kg_query_0bf8707d8450e6a4/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nRelated or per-literal evidence (must not be combined into the requested structure):\n\n## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 1 Quickstart Guide / 1.


[section truncated: 33 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/c57a34b1-5343-4ac7-94be-8c4e5f16cade.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 23:17 GMT+8] Query: Plan and act directly. Do not ask my confirmation this time. Complete the following request:\nPerform in parallel geometry optimization using the xyz files listed below using ORCA with the Hartree-\nFock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully\ncompleted, please generate individual reports for each of 


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_20260911_231757_ef524fe1/artifacts/inputs/candidate_003.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 6/HFO3P
output/agent_run_20260911_23