# Artifact evidence bundle
Task: UQE04
Physical run: 1

## File inventory
.engrad=18, .err=38, .exit_code=36, .inp=72, .json=254, .jsonl=27, .log=44, .md=1, .opt=18, .out=40, .png=16, .sbatch=2, .sh=38, .started=18, .success=18, .txt=1066, .xyz=72

Images present: 16

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE04
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=20; canonical targets=16; normal=20; SCF=20; OPT=16; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP TightOpt (18)

## Canonical target coverage from raw artifacts
- target=`chlorine_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.604000/1.261100/15.865100eV; dipole=0.998217807D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=0.000000,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`chromic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=H2CrO4; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-13.742700/0.439400/14.182100eV; dipole=1.602740126D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=-0.000000,H:7/sum=0.000040; coord=Cr#1 CN=6 lig=H2,O4 r=1.486-2.327A angles90/109/120/180=2/9/11/0
- target=`chromium_hexacarbonyl`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.750200/2.043500/10.793700eV; dipole=0.000000000D; PG=not printed; charges=M:13/sum=-0.0000000,L:13/sum=0.000003,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`cyclohexyldimethylphosphine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H17P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734500/4.548700/13.283200eV; dipole=1.274936161D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=-0.000000,H:26/sum=-0.000082; coord=C#1 CN=4 lig=H3,P1 r=1.09-1.855A angles90/109/120/180=0/6/5/0
- target=`dicyanoaurate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=C2AuN2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.477900/5.992900/12.470800eV; dipole=0.000000034D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000001,H:5/sum=-1.000009; coord=Au#1 CN=2 lig=C2 r=2.063-2.063A angles90/109/120/180=0/0/0/1
- target=`fluorophosphoric_acid_singly_deprotonated`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.083900/9.387500/15.471400eV; dipole=2.639926252D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-1.000002,H:6/sum=-1.000009; coord=P#2 CN=4 lig=F1,O3 r=1.47-1.639A angles90/109/120/180=1/4/5/0
- target=`hexafluorophosphate`; records=2; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.062200/14.114600/25.176800eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-1.0000000,L:7/sum=-0.999998,H:7/sum=-0.999845; coord=P#1 CN=6 lig=F6 r=1.608-1.608A angles90/109/120/180=12/0/0/3
- target=`nitrogen_trifluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F3N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.675600/8.256600/22.932200eV; dipole=0.209788492D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=0.000001,H:4/sum=0.000011; coord=N#2 CN=3 lig=F3 r=1.313-1.313A angles90/109/120/180=0/3/0/0
- target=`perchlorate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClO4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.234000/14.094200/21.328200eV; dipole=0.000000071D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-1.000000,H:5/sum=-1.000015; coord=Cl#2 CN=4 lig=O4 r=1.444-1.444A angles90/109/120/180=0/6/6/0
- target=`permanganic_acid`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HMnO4; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-12.687500/0.203500/12.891000eV; dipole=1.621190301D; PG=not printed; charges=M:6/sum=0.0000000,L:6/sum=-0.000001,H:6/sum=0.000088; coord=Mn#1 CN=5 lig=H1,O4 r=1.454-2.427A angles90/109/120/180=1/5/5/0
- target=`sulfur_hexafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F6S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-18.668100/4.787500/23.455600eV; dipole=0.000000000D; PG=not printed; charges=M:7/sum=-0.0000000,L:7/sum=0.000002,H:7/sum=0.000103; coord=S#1 CN=6 lig=F6 r=1.548-1.548A angles90/109/120/180=12/0/0/3
- target=`sulfur_tetrafluoride`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=F4S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.106700/0.767000/11.873700eV; dipole=0.000793298D; PG=not printed; charges=M:5/sum=0.0000000,L:5/sum=0.000000,H:5/sum=0.000035; coord=S#2 CN=4 lig=F4 r=1.706-1.706A angles90/109/120/180=0/6/6/0
- target=`t-butylisothiocyanate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9NS; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.156200/4.068500/13.224700eV; dipole=5.123004007D; PG=not printed; charges=M:16/sum=0.0000000,L:16/sum=-0.000000,H:16/sum=-0.000053; coord=C#1 CN=4 lig=C1,H3 r=1.09-1.532A angles90/109/120/180=0/6/6/0
- target=`tetrafluoroborate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=BF4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.219700/10.779200/18.998900eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-1.0000000,L:5/sum=-0.999999,H:5/sum=-0.999977; coord=B#1 CN=4 lig=F4 r=1.464-1.464A angles90/109/120/180=4/0/0/2
- target=`trifluoromethane_sulfonate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=CF3O3S; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.888500/12.749400/19.637900eV; dipole=4.357736068D; PG=not printed; charges=M:8/sum=-1.0000000,L:8/sum=-0.999998,H:8/sum=-1.000045; coord=S#2 CN=4 lig=C1,O3 r=1.44-1.826A angles90/109/120/180=0/6/3/0
- target=`xenon_tetrafluoride`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=F4Xe; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.176700/1.095500/15.272200eV; dipole=0.000000000D; PG=not printed; charges=M:5/sum=-0.0000000,L:5/sum=0.000002,H:5/sum=0.000124; coord=Xe#1 CN=4 lig=F4 r=1.897-1.897A angles90/109/120/180=4/0/0/2
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=16; max per-target report sections in one completed report message=16. Counts are provenance only, not scientific validation.
Image stems: chlorine_trifluoride_optimized_structure_avogadro, chromic_acid_optimized_structure_avogadro, chromium_hexacarbonyl_optimized_structure_avogadro, cyclohexyldimethylphosphine_optimized_structure_avogadro, dicyanoaurate_optimized_structure_avogadro, fluorophosphoric_acid_singly_deprotonated_optimized_structure_avogadro, hexafluorophosphate_optimized_structure_avogadro, nitrogen_trifluoride_optimized_structure_avogadro, perchlorate_optimized_structure_avogadro, permanganic_acid_optimized_structure_avogadro, sulfur_hexafluoride_optimized_structure_avogadro, sulfur_tetrafluoride_optimized_structure_avogadro, t-butylisothiocyanate_optimized_structure_avogadro, tetrafluoroborate_optimized_structure_avogadro, trifluoromethane_sulfonate_optimized_structure_avogadro, xenon_tetrafluoride_optimized_structure_avogadro
Report headings: #1 Chromium hexacarbonyl — Cr(CO)₆ (q=0, S=1) | #2 Chlorine trifluoride — ClF₃ (q=0, S=1) | #3 Fluorophosphoric acid (singly deprotonated) — HPO₃F⁻ (q=−1, S=1) | #4 Trifluoromethanesulfonate — CF₃SO₃⁻ (q=−1, S=1) | #5 Cyclohexyldimethylphosphine — C₈H₁₇P (q=0, S=1) | #6 tert-Butyl isothiocyanate — C₅H₉NS (q=0, S=1) | #7 Chromic acid — H₂CrO₄ (q=0, S=1) | #8 Permanganic acid — HMnO₄ (q=0, S=1) | #9 Perchlorate — ClO₄⁻ (q=−1, S=1) | #10 Hexafluorophosphate — PF₆⁻ (q=−1, S=1) | #11 Tetrafluoroborate — BF₄⁻
```

## Reports and derived tables
### FILE: output/agent_run_20260913_145632_78b69a08/artifacts/background_tasks/bg_kg_query_520f49f61ae82013/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/correctness decision.\n\nSame-


[section truncated: 20 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/3027e8cc-1804-4c4b-835e-e1ccab5a3cc1.jsonl
```text
[user]
Query: Plan and act directly. Do not ask my confirmation this time. Complete the following request:
Perform in parallel geometry optimization using the xyz files listed below using ORCA with the Hartree-
Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully
completed, please generate individual reports for each of the molecules listed below, one at a time. Each
report shou


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_20260913_145632_78b69a08/artifacts/inputs/candidate_003.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 6/HFO3P
output/agent_run_20260913_14