# Artifact evidence bundle
Task: UQE02
Physical run: 1

## File inventory
.engrad=20, .err=40, .exit_code=40, .inp=80, .json=236, .jsonl=27, .log=44, .md=1, .opt=20, .out=40, .png=20, .sbatch=1, .sh=41, .started=20, .success=20, .txt=1202, .xyz=39

Images present: 20

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=20; canonical targets=20; normal=20; SCF=20; OPT=20; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT (20)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.008400/1.569000/11.577400eV; dipole=5.469790888D; PG=not printed; charges=M:14/sum=-0.0000000,L:14/sum=0.000001,H:14/sum=-0.000010
- target=`2_2-biphenol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.244500/2.861200/11.105700eV; dipole=3.128459107D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000000,H:24/sum=-0.000070
- target=`3-methylbutanoate_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816200/8.040100/12.856300eV; dipole=7.755653335D; PG=not printed; charges=M:16/sum=-1.0000000,L:16/sum=-1.000002,H:16/sum=-1.000008
- target=`acetaminophen`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.970800/3.445400/11.416200eV; dipole=2.422761975D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=0.000001,H:20/sum=-0.000099
- target=`aspirin`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.185100/11.701000eV; dipole=2.307945691D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000002,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733900/3.052400/11.786300eV; dipole=4.290093077D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=-0.000073
- target=`cis-1_2-cyclohexanediol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.248400/4.519700/15.768100eV; dipole=2.422776845D; PG=not printed; charges=M:20/sum=-0.0000000,L:20/sum=0.000001,H:20/sum=-0.000035
- target=`creatinine_amine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H8N4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.671200/4.533900/13.205100eV; dipole=2.808431550D; PG=not printed; charges=M:16/sum=-0.0000000,L:16/sum=0.000000,H:16/sum=-0.000043
- target=`creatinine_imine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8N4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.723200/2.001700/11.724900eV; dipole=1.442303796D; PG=not printed; charges=M:17/sum=-0.0000000,L:17/sum=0.000001,H:17/sum=0.000022
- target=`d-glucose_pubchem`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.854900/4.406200/15.261100eV; dipole=3.564702845D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=0.000000,H:24/sum=-0.000068
- target=`diisopropylamide_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491100/8.921500/10.412600eV; dipole=1.629993022D; PG=not printed; charges=M:21/sum=-1.0000000,L:21/sum=-0.999998,H:21/sum=-0.999947
- target=`diisopropylammonium_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.850000/-0.446300/17.403700eV; dipole=1.394068591D; PG=not printed; charges=M:23/sum=1.0000000,L:23/sum=1.000000,H:23/sum=0.999923
- target=`l-histidine_non_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H9N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.799800/4.569700/13.369500eV; dipole=4.022694947D; PG=not printed; charges=M:20/sum=-0.0000000,L:20/sum=-0.000001,H:20/sum=-0.000075
- target=`l-phenylalanine_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H11NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.017800/3.524500/12.542300eV; dipole=1.814169143D; PG=not printed; charges=M:23/sum=0.0000000,L:23/sum=0.000000,H:23/sum=-0.000027
- target=`limonene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.113100/4.606700/13.719800eV; dipole=0.475189746D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=0.000001,H:26/sum=-0.000092
- target=`methyl_salicylate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734900/2.393200/11.128100eV; dipole=2.749186288D; PG=not printed; charges=M:19/sum=-0.0000000,L:19/sum=-0.000001,H:19/sum=0.000058
- target=`r-3-hydroxycyclopentan-1-one`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.739300/3.994100/14.733400eV; dipole=3.353883825D; PG=not printed; charges=M:15/sum=0.0000000,L:15/sum=0.000002,H:15/sum=0.000044
- target=`s-2-ethyl-2-fluoropentan-1-ol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.709500/4.504900/16.214400eV; dipole=1.735696026D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000000,H:24/sum=-0.000015
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845300/2.964000/11.809300eV; dipole=4.907231955D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000000,H:21/sum=0.000059
- target=`triazaadamantane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H14N2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.832200/4.449600/13.281800eV; dipole=1.402660297D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=0.000000,H:24/sum=0.000091
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=20; max per-target report sections in one completed report message=1. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_optimized_structure, 2_2-biphenol_optimized_structure, 3-methylbutanoate_anion_optimized_structure, acetaminophen_optimized_structure, aspirin_optimized_structure, caffeine_optimized_structure, cis-1_2-cyclohexanediol_optimized_structure, creatinine_amine_tautomer_optimized_structure, creatinine_imine_tautomer_optimized_structure, D-glucose_pubchem_optimized_structure, diisopropylamide_anion_optimized_structure, diisopropylammonium_cation_optimized_structure, L-histidine_non_zwitterion_optimized_structure, L-phenylalanine_zwitterion_optimized_structure, limonene_optimized_structure, methyl_salicylate_optimized_structure, R-3-hydroxycyclopentan-1-one_optimized_structure, S-2-ethyl-2-fluoropentan-1-ol_optimized_structure, theobromine_optimized_structure, triazaadamantane_optimized_structure
Report headings: #20 Diisopropylammonium cation

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\a27619ff-b8a4-443d-804b-0f61c3bbc91a.jsonl:364` score=35
## Atomic Charge Analysis

| Atom | Mulliken | Löwdin | Hirshfeld |
|---|---|---|---|
| C0 | −0.015 | −0.024 | −0.036 |
| C1 | −0.105 | +0.066 | +0.101 |
| C2 | −0.023 | 
```

## Reports and derived tables
### FILE: output/agent_run_20_organic_compounds_batch_20260913_170824_70368208/artifacts/background_tasks/bg_kg_query_e76abe453d0c1588/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nExact canonical literal coverage: partial; missing: hf, mo, homo. This is identity coverage, not a completeness/correctness decision.\n\nSame-section conceptual context 


[section truncated: 4 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/a27619ff-b8a4-443d-804b-0f61c3bbc91a.jsonl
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
output/agent_run_20_organic_compounds_batch_20260913_170824_70368208/artifacts/inputs/2-chloronitrobenzene.inp | .inp | ! HF def2-SVP OPT | 0,1 