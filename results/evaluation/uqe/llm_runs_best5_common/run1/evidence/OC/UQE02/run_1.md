# Artifact evidence bundle
Task: UQE02
Physical run: 1

## File inventory
.engrad=20, .err=46, .exit_code=46, .failed=3, .inp=92, .json=304, .jsonl=36, .log=54, .md=2, .opt=23, .out=46, .png=21, .sbatch=2, .sh=48, .started=23, .success=20, .txt=1322, .xyz=91

Images present: 21

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=23; canonical targets=20; normal=20; SCF=23; OPT=20; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt UseSym (20); ! HF def2-SVP Opt (3)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.008400/1.569000/11.577400eV; dipole=5.469790888D; PG=not printed; charges=M:14/sum=-0.0000000,L:14/sum=0.000001,H:14/sum=-0.000010
- target=`2_2-biphenol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.244500/2.861200/11.105700eV; dipole=3.128459107D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000000,H:24/sum=-0.000070
- target=`3-methylbutanoate_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816200/8.040100/12.856300eV; dipole=7.755653335D; PG=not printed; charges=M:16/sum=-1.0000000,L:16/sum=-1.000002,H:16/sum=-1.000008
- target=`acetaminophen`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.970800/3.445400/11.416200eV; dipole=2.422761975D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=0.000001,H:20/sum=-0.000099
- target=`aspirin`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.185100/11.701000eV; dipole=2.307945691D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000002,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052200/11.786100eV; dipole=4.290761779D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=0.000131
- target=`cis-1_2-cyclohexanediol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.248400/4.519700/15.768100eV; dipole=2.422776845D; PG=not printed; charges=M:20/sum=-0.0000000,L:20/sum=0.000001,H:20/sum=-0.000035
- target=`creatinine_amine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.672600/3.840400/13.513000eV; dipole=8.158978009D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=0.000001,H:15/sum=-0.000058
- target=`creatinine_imine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.688300/4.358300/14.046600eV; dipole=1.046292247D; PG=not printed; charges=M:15/sum=0.0000000,L:15/sum=0.000003,H:15/sum=-0.000006
- target=`d-glucose_pubchem`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.378000/4.484000/15.862000eV; dipole=2.190710342D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000000,H:24/sum=-0.000092
- target=`diisopropylamide_anion`; records=2; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491100/8.921500/10.412600eV; dipole=1.629993022D; PG=not printed; charges=M:21/sum=-1.0000000,L:21/sum=-0.999998,H:21/sum=-0.999947
- target=`diisopropylammonium_cation`; records=2; q/m=1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.850000/-0.446300/17.403700eV; dipole=1.394068591D; PG=not printed; charges=M:23/sum=1.0000000,L:23/sum=1.000000,H:23/sum=0.999923
- target=`l-histidine_non_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H9N3O2; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-8.549100/4.046800/12.595900eV; dipole=4.621473377D; PG=not printed; charges=M:20/sum=-0.0000000,L:20/sum=-0.000003,H:20/sum=0.000034
- target=`l-phenylalanine_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H11NO2; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.317200/3.194100/12.511300eV; dipole=5.426483632D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=0.000000,H:23/sum=-0.000003
- target=`limonene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.113100/4.606700/13.719800eV; dipole=0.475189746D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=0.000001,H:26/sum=-0.000092
- target=`methyl_salicylate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; dipole=2.750559732D; PG=not printed; charges=M:19/sum=0.0000000,L:19/sum=0.000001,H:19/sum=0.000019
- target=`r-3-hydroxycyclopentan-1-one`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.739200/3.994100/14.733300eV; dipole=3.354295330D; PG=not printed; charges=M:15/sum=0.0000000,L:15/sum=-0.000001,H:15/sum=-0.000028
- target=`s-2-ethyl-2-fluoropentan-1-ol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.631200/4.551600/16.182800eV; dipole=2.078630704D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000001,H:24/sum=-0.000134
- target=`theobromine`; records=2; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845300/2.964000/11.809300eV; dipole=4.907231955D; PG=not printed; charges=M:21/sum=0.0000000,L:21/sum=-0.000001,H:21/sum=-0.000006
- target=`triazaadamantane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H13N3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.192300/4.377900/13.570200eV; dipole=2.313598187D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=0.000001,H:23/sum=0.000377
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=21; max per-target report sections in one completed report message=20. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_optimized_structure_avogadro, 3-methylbutanoate_anion_optimized_structure_avogadro, acetaminophen_optimized_structure_avogadro, aspirin_optimized_structure_avogadro, biphenol_optimized_structure_avogadro, caffeine_optimized_structure, caffeine_optimized_structure_avogadro, cis-1_2-cyclohexanediol_optimized_structure_avogadro, creatinine_amine_optimized_structure_avogadro, creatinine_imine_optimized_structure_avogadro, D-glucose_optimized_structure_avogadro, diisopropylamide_anion_optimized_structure_avogadro, diisopropylammonium_cation_optimized_structure_avogadro, histidine_optimized_structure_avogadro, limonene_optimized_structure_avogadro, methyl_salicylate_optimized_structure_avogadro, phenylalanine_zwitterion_optimized_structure_avogadro, R-3-hydroxycyclopentan-1-one_optimized_structure_avogadro, S-2-ethyl-2-fluoropentan-1-ol_optimized_structure_avogadro, theobromine_optimized_structure_avogadro, triazaadamantane_optimized_structure_avogadro
Report headings: #1 Caffeine (C₈H₁₀N₄O₂, q = 0) | #2 Theobromine (C₇H₈N₄O₂, q = 0) | #3 Aspirin (acetylsalicylic acid, C₉H₈O₄, q = 0) | #4 Methyl salicylate (C₈H₈O₃, q = 0) | #5 Acetaminophen (paracetamol,
```

## Reports and derived tables
### FILE: output/agent_run_20_organic_compounds_batch_20260913_143632_1a4a67d8/artifacts/background_tasks/bg_kg_query_5e92d5b4b313926a/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: mullikenl. This is identity coverage, not a completeness/correctness decision.\n\nSame-section conceptual context (in


[section truncated: 36 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/204d6cb2-ffff-405b-ab02-d601253a1882.jsonl
```text
[user]
Query: Perform in parallel geometry optimization using the xyz files listed below using ORCA with the
Hartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been
successfully completed, please generate individual reports for each of the molecules listed below, one at
a time. Each report should include the final Cartesian coordinates (in Å), total energy (in Hartrees),
point group sym


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_20_organic_compounds_batch_20260913_143632_1a4a67d8/artifacts/inputs/2-chloronitrobenzene.inp | .inp | ! HF def2-SVP Opt UseS