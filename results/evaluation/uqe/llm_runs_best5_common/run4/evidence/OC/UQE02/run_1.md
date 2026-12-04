# Artifact evidence bundle
Task: UQE02
Physical run: 1

## File inventory
.engrad=20, .err=40, .exit_code=40, .inp=80, .json=252, .jsonl=29, .log=46, .md=2, .opt=20, .out=40, .png=20, .sbatch=1, .sh=41, .started=20, .success=20, .txt=1240, .xyz=81

Images present: 20

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=20; canonical targets=20; normal=20; SCF=20; OPT=20; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF DEF2-SVP Opt (20)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.008400/1.569000/11.577400eV; dipole=5.469790888D; PG=not printed; charges=M:14/sum=-0.0000000,L:14/sum=0.000001,H:14/sum=-0.000010
- target=`2_2-biphenol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.244500/2.861200/11.105700eV; dipole=3.128459107D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000000,H:24/sum=-0.000070
- target=`3-methylbutanoate_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816200/8.040100/12.856300eV; dipole=7.755653335D; PG=not printed; charges=M:16/sum=-1.0000000,L:16/sum=-1.000002,H:16/sum=-1.000008
- target=`acetaminophen`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.970800/3.445400/11.416200eV; dipole=2.422761975D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=0.000001,H:20/sum=-0.000099
- target=`aspirin`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.185100/11.701000eV; dipole=2.307945691D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000002,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052400/11.786300eV; dipole=4.290093077D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=-0.000073
- target=`cis-1_2-cyclohexanediol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.254400/4.463500/15.717900eV; dipole=2.094494991D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=0.000001,H:20/sum=0.000189
- target=`creatinine_amine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.672600/3.840400/13.513000eV; dipole=8.158978009D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=0.000001,H:15/sum=-0.000058
- target=`creatinine_imine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.685600/4.360700/14.046300eV; dipole=1.045979594D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=-0.000001,H:15/sum=0.000005
- target=`d-glucose`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.499200/4.036700/15.535900eV; dipole=5.981653203D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=0.000070
- target=`diisopropylamide_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491100/8.921500/10.412600eV; dipole=1.629993022D; PG=not printed; charges=M:21/sum=-1.0000000,L:21/sum=-0.999998,H:21/sum=-0.999947
- target=`diisopropylammonium_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.850000/-0.446300/17.403700eV; dipole=1.394068591D; PG=not printed; charges=M:23/sum=1.0000000,L:23/sum=1.000000,H:23/sum=0.999923
- target=`l-histidine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H9N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.799500/4.569900/13.369400eV; dipole=4.021264858D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=-0.000000,H:20/sum=-0.000056
- target=`l-phenylalanine_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H11NO2; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.317200/3.194100/12.511300eV; dipole=5.426483632D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=0.000000,H:23/sum=-0.000003
- target=`limonene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.113100/4.606700/13.719800eV; dipole=0.475189746D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=0.000001,H:26/sum=-0.000092
- target=`methyl_salicylate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734900/2.393200/11.128100eV; dipole=2.749186288D; PG=not printed; charges=M:19/sum=-0.0000000,L:19/sum=-0.000001,H:19/sum=0.000058
- target=`r-3-hydroxycyclopentan-1-one`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.739300/3.994100/14.733400eV; dipole=3.353911408D; PG=not printed; charges=M:15/sum=0.0000000,L:15/sum=-0.000000,H:15/sum=0.000031
- target=`s-2-ethyl-2-fluoropentan-1-ol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.631200/4.551600/16.182800eV; dipole=2.078630704D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000001,H:24/sum=-0.000134
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.874000/2.981200/11.855200eV; dipole=3.992524744D; PG=not printed; charges=M:21/sum=0.0000000,L:21/sum=0.000001,H:21/sum=0.000079
- target=`triazaadamantane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H14N2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.832200/4.449600/13.281800eV; dipole=1.402660297D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=0.000000,H:24/sum=0.000091
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=20; max per-target report sections in one completed report message=20. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_optimized_structure_avogadro, 2_2-biphenol_optimized_structure_avogadro, 3-methylbutanoate_anion_optimized_structure_avogadro, acetaminophen_optimized_structure_avogadro, aspirin_optimized_structure_avogadro, caffeine_optimized_structure, cis-1_2-cyclohexanediol_optimized_structure_avogadro, creatinine_amine_optimized_structure_avogadro, creatinine_imine_optimized_structure_avogadro, D-glucose_optimized_structure_avogadro, diisopropylamide_anion_optimized_structure_avogadro, diisopropylammonium_cation_optimized_structure_avogadro, L-histidine_optimized_structure_avogadro, L-phenylalanine_zwitterion_optimized_structure_avogadro, limonene_optimized_structure_avogadro, methyl_salicylate_optimized_structure_avogadro, R-3-hydroxycyclopentan-1-one_optimized_structure_avogadro, S-2-ethyl-2-fluoropentan-1-ol_optimized_structure_avogadro, theobromine_optimized_structure_avogadro, triazaadamantane_optimized_structure_avogadro
Report headings: #1 Caffeine (C₈H₁₀N₄O₂, charge 0, singlet) | #2 Theobromine (C₇H₈N₄O₂, charge 0, singlet) | #3 Aspirin (C₉H₈O₄, charge 0, singlet) | #4 Methyl salicylate (C₈H₈O₃, charge 0, singlet) | #5 Acetaminophen (C₈H₉NO₂, charge 0, singlet) | #6 Triazaadamantan
```

## Reports and derived tables
### FILE: output/agent_run_multi-organic-set_20260911_232537_2c09daf9/artifacts/background_tasks/bg_kg_query_a55366822737176d/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: hf, opt. This is identity coverage, not a completeness/correctness decision.\n\nRelated or per-literal evidence (must not be c


[section truncated: 24 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/e63e7bf6-f964-4953-8049-0e376a9191fe.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 23:25 GMT+8] Query: Perform in parallel geometry optimization using the xyz files listed below using ORCA with the\nHartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been\nsuccessfully completed, please generate individual reports for each of the molecules listed below, one at\na time. Each report should include the final Cartesian coor


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_multi-organic-set_20260911_232537_2c09daf9/artifacts/inputs/2-chloronitrobenzene.inp | .inp | ! HF DEF2-SVP Opt | 0,1 | N | N | N | N | 