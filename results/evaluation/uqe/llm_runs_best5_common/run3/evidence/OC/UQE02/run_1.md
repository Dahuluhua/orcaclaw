# Artifact evidence bundle
Task: UQE02
Physical run: 1

## File inventory
.engrad=20, .err=80, .exit_code=80, .failed=20, .inp=140, .json=480, .jsonl=49, .lock=462, .log=86, .md=1, .opt=20, .out=80, .png=20, .sbatch=2, .sh=82, .started=40, .success=20, .txt=1431, .xyz=120, [no_suffix]=1

Images present: 20

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=21; canonical targets=20; normal=20; SCF=21; OPT=20; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt (21)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.973400/1.238700/11.212100eV; dipole=5.547376537D; PG=not printed; charges=M:14/sum=-0.0000000,L:14/sum=0.000001,H:14/sum=0.000003
- target=`2_2-biphenol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.145400/3.314000/11.459400eV; dipole=1.349503298D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000002,H:24/sum=-0.000038
- target=`3-methylbutanoate_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816200/8.040100/12.856300eV; dipole=7.755653335D; PG=not printed; charges=M:16/sum=-1.0000000,L:16/sum=-1.000002,H:16/sum=-1.000008
- target=`acetaminophen`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.963100/3.447900/11.411000eV; dipole=2.434678029D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=-0.000002,H:20/sum=0.000097
- target=`aspirin`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515700/2.185500/11.701200eV; dipole=2.308171997D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=-0.000001,H:21/sum=-0.000044
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052200/11.786100eV; dipole=4.290761779D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=0.000131
- target=`cis-1_2-cyclohexanediol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.336800/4.440200/15.777000eV; dipole=1.832176274D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=-0.000001,H:20/sum=-0.000032
- target=`creatinine_amine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.546000/3.881700/13.427700eV; dipole=8.446735514D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=-0.000000,H:15/sum=-0.000134
- target=`creatinine_imine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.856000/4.263600/14.119600eV; dipole=4.214531938D; PG=not printed; charges=M:15/sum=0.0000000,L:15/sum=-0.000002,H:15/sum=-0.000140
- target=`d-glucose_pubchem`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.438500/3.996000/15.434500eV; dipole=2.196676801D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=-0.000001,H:24/sum=0.000197
- target=`diisopropylamide_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491100/8.921500/10.412600eV; dipole=1.629993022D; PG=not printed; charges=M:21/sum=-1.0000000,L:21/sum=-0.999998,H:21/sum=-0.999947
- target=`diisopropylammonium_cation`; records=2; q/m=1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.850000/-0.446300/17.403700eV; dipole=1.394068591D; PG=not printed; charges=M:23/sum=1.0000000,L:23/sum=1.000000,H:23/sum=0.999923
- target=`l-histidine_non_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H9N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.536600/4.051300/12.587900eV; dipole=3.386799410D; PG=not printed; charges=M:20/sum=-0.0000000,L:20/sum=0.000002,H:20/sum=-0.000166
- target=`l-phenylalanine_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H11NO2; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-8.963000/3.553100/12.516100eV; dipole=4.921578347D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=0.000002,H:23/sum=-0.000190
- target=`limonene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.082500/4.544600/13.627100eV; dipole=0.659461579D; PG=not printed; charges=M:26/sum=0.0000000,L:26/sum=0.000003,H:26/sum=0.000057
- target=`methyl_salicylate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.837400/2.550000/11.387400eV; dipole=2.608666662D; PG=not printed; charges=M:19/sum=-0.0000000,L:19/sum=0.000000,H:19/sum=-0.000044
- target=`r-3-hydroxycyclopentan-1-one`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.733200/4.036700/14.769900eV; dipole=4.535034429D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=0.000000,H:15/sum=-0.000001
- target=`s-2-ethyl-2-fluoropentan-1-ol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-12.077700/4.618600/16.696300eV; dipole=2.699099763D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000001,H:24/sum=0.000076
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845300/2.963600/11.808900eV; dipole=4.908669172D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=-0.000001,H:21/sum=-0.000053
- target=`triazaadamantane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H13N3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.192300/4.377900/13.570200eV; dipole=2.313598187D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=0.000001,H:23/sum=0.000377
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=20; max per-target report sections in one completed report message=3. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_optimized_structure_avogadro, acetaminophen_optimized_structure_avogadro, aspirin_optimized_structure_avogadro, biphenol_optimized_structure_avogadro, caffeine_optimized_structure_avogadro, cis-cyclohexanediol_optimized_structure_avogadro, creatinine_amine_optimized_structure_avogadro, creatinine_imine_optimized_structure_avogadro, d-glucose_optimized_structure_avogadro, diisopropylamide_anion_optimized_structure_avogadro, diisopropylammonium_cation_optimized_structure_avogadro, histidine_optimized_structure_avogadro, limonene_optimized_structure_avogadro, methyl_salicylate_optimized_structure_avogadro, methylbutanoate_anion_optimized_structure_avogadro, phenylalanine_zwitterion_optimized_structure_avogadro, r-hydroxycyclopentanone_optimized_structure_avogadro, s-fluoropentanol_optimized_structure_avogadro, theobromine_optimized_structure_avogadro, triazaadamantane_optimized_structure_avogadro
Report headings: #1 Caffeine (C₈H₁₀N₄O₂, q=0) | #2 Theobromine (C₇H₈N₄O₂, q=0) | #3 20 Summary (full data in tables below)

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\f277947a-fbb1-4f46-b75a-1266457c5
```

## Reports and derived tables
### FILE: output/agent_run_batch_of_20_organic_compounds_20260911_131946_7340f8ea/artifacts/background_tasks/bg_kg_query_6cfb4af6b476573a/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: none; the requested literals occur only in separate evidence items. This is identity coverage, not a completeness/


[section truncated: 87 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/f277947a-fbb1-4f46-b75a-1266457c5558.jsonl
```text
[user]
[{"type": "text", "text": "[Fri 2026-09-11 13:19 GMT+8] Query: Perform in parallel geometry optimization using the xyz files listed below using ORCA with the\nHartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been\nsuccessfully completed, please generate individual reports for each of the molecules listed below, one at\na time. Each report should include the final Cartesian coor


[section truncated: 1 additional files listed in inventory/features]

## Machine-extracted per-file facts
file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula
output/agent_run_batch_of_20_organic_compounds_20260911_131946_7340f8ea/artifacts/inputs/2-chloronitrobenzene.