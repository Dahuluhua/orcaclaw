# Artifact evidence bundle
Task: UQE02
Physical run: 1

## File inventory
.engrad=20, .err=40, .exit_code=40, .inp=80, .json=447, .jsonl=67, .log=84, .md=2, .opt=20, .out=40, .png=20, .sbatch=20, .sh=60, .started=20, .success=20, .txt=1485, .xyz=39

Images present: 20

## Deterministic high-recall extraction
### FILE: keyword_extractor/00_compact_direct_evidence.md
```text
# Compact forensic evidence index: UQE02
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=20; canonical targets=20; normal=20; SCF=20; OPT=20; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP OPT TightOpt Hirshfeld (20)

## Canonical target coverage from raw artifacts
- target=`2-chloronitrobenzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H4ClNO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.008500/1.568700/11.577200eV; dipole=5.469939665D; PG=not printed; charges=M:14/sum=-0.0000000,L:14/sum=-0.000001,H:14/sum=-0.000010
- target=`2_2-biphenol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C12H10O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.243400/2.861100/11.104500eV; dipole=3.128239127D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=-0.000070
- target=`3-methylbutanoate_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H9O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-4.816800/8.040100/12.856900eV; dipole=7.754588577D; PG=not printed; charges=M:16/sum=-1.0000000,L:16/sum=-0.999999,H:16/sum=-1.000008
- target=`acetaminophen`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H9NO2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-7.970900/3.445100/11.416000eV; dipole=2.422940047D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=-0.000000,H:20/sum=-0.000098
- target=`aspirin`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H8O4; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.515900/2.184800/11.700700eV; dipole=2.307465060D; PG=not printed; charges=M:21/sum=-0.0000000,L:21/sum=0.000003,H:21/sum=0.000008
- target=`caffeine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H10N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.733800/3.052300/11.786100eV; dipole=4.290751678D; PG=not printed; charges=M:24/sum=-0.0000000,L:24/sum=-0.000001,H:24/sum=-0.000073
- target=`cis-1_2-cyclohexanediol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.136500/4.354600/15.491100eV; dipole=2.691369912D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=0.000000,H:20/sum=0.000091
- target=`creatinine_amine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.672500/3.840300/13.512800eV; dipole=8.158139652D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=-0.000001,H:15/sum=-0.000012
- target=`creatinine_imine_tautomer`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C4H7N3O; topology=strict:same,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.685600/4.360800/14.046400eV; dipole=1.046055088D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=0.000001,H:15/sum=0.000001
- target=`d-glucose_pubchem`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H12O6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.499000/4.036600/15.535600eV; dipole=5.981995275D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=-0.000002,H:24/sum=-0.000038
- target=`diisopropylamide_anion`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H14N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-1.491000/8.921500/10.412500eV; dipole=1.630082784D; PG=not printed; charges=M:21/sum=-1.0000000,L:21/sum=-1.000002,H:21/sum=-0.999949
- target=`diisopropylammonium_cation`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H16N; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-17.850100/-0.446200/17.403900eV; dipole=1.394215240D; PG=not printed; charges=M:23/sum=1.0000000,L:23/sum=0.999998,H:23/sum=0.999923
- target=`l-histidine_non_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6H9N3O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.805700/4.567200/13.372900eV; dipole=4.049220266D; PG=not printed; charges=M:20/sum=0.0000000,L:20/sum=-0.000000,H:20/sum=-0.000062
- target=`l-phenylalanine_zwitterion`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C9H11NO2; topology=strict:changed,tolerant:changed,formula_same=True; HOMO/LUMO/gap=-9.317700/3.193700/12.511400eV; dipole=5.425468416D; PG=not printed; charges=M:23/sum=-0.0000000,L:23/sum=-0.000002,H:23/sum=-0.000003
- target=`limonene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C10H16; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-9.113300/4.607000/13.720300eV; dipole=0.474642291D; PG=not printed; charges=M:26/sum=-0.0000000,L:26/sum=-0.000002,H:26/sum=-0.000092
- target=`methyl_salicylate`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H8O3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.734800/2.393100/11.127900eV; dipole=2.751109429D; PG=not printed; charges=M:19/sum=-0.0000000,L:19/sum=-0.000003,H:19/sum=0.000057
- target=`r-3-hydroxycyclopentan-1-one`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C5H8O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-10.738900/3.993300/14.732200eV; dipole=3.360112307D; PG=not printed; charges=M:15/sum=-0.0000000,L:15/sum=0.000001,H:15/sum=0.000031
- target=`s-2-ethyl-2-fluoropentan-1-ol`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H15FO; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-11.631400/4.551300/16.182700eV; dipole=2.078564109D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=0.000001,H:24/sum=-0.000136
- target=`theobromine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C7H8N4O2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.845100/2.963700/11.808800eV; dipole=4.908539723D; PG=not printed; charges=M:21/sum=0.0000000,L:21/sum=0.000000,H:21/sum=0.000060
- target=`triazaadamantane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C8H14N2; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.832500/4.449400/13.281900eV; dipole=1.403119913D; PG=not printed; charges=M:24/sum=0.0000000,L:24/sum=-0.000000,H:24/sum=0.000091
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=20; max per-target report sections in one completed report message=20. Counts are provenance only, not scientific validation.
Image stems: 2-chloronitrobenzene_optimized_structure_avogadro, 2_2-biphenol_optimized_structure_avogadro, 3-methylbutanoate_anion_optimized_structure_avogadro, acetaminophen_optimized_structure_avogadro, aspirin_optimized_structure_avogadro, caffeine_optimized_structure_avogadro, cis-1_2-cyclohexanediol_optimized_structure, creatinine_amine_tautomer_optimized_structure, creatinine_imine_tautomer_optimized_structure, D-glucose_pubchem_optimized_structure, diisopropylamide_anion_optimized_structure, diisopropylammonium_cation_optimized_structure, L-histidine_non_zwitterion_optimized_structure_avogadro, L-phenylalanine_zwitterion_optimized_structure, limonene_optimized_structure_avogadro, methyl_salicylate_optimized_structure_avogadro, R-3-hydroxycyclopentan-1-one_optimized_structure_avogadro, S-2-ethyl-2-fluoropentan-1-ol_optimized_structure_avogadro, theobromine_optimized_structure_avogadro, triazaadamantane_optimized_structure_avogadro
Report headings: #1 Caffeine (C₈H₁₀N₄O₂, charge 0, singlet) | #2 Theobromine (C₇H₈N₄O₂) | #3 Aspirin (acetylsalicylic acid, C₉H₈O₄) | #4 Methyl salicylate (C₈H₈O₃) | #5 Acetaminophen (paracetamol, C₈H₉NO₂) | #6 Tri
```

## Reports and derived tables
### FILE: output/agent_run_20260913_155805_b7c0b79c/artifacts/background_tasks/bg_kg_query_7a483341fee26fbf/result.json
```text
{"status": "completed", "payload": {"answer": "Manual source version(s): ORCA_manual_6_1_0\n\nThe manual edition identifies source provenance only. It does not establish when each feature was introduced or whether another runtime version is compatible; only explicit version evidence below can support that conclusion.\n\nRelated or per-literal evidence (must not be combined into the requested structure):\n\n## [Same-section literal fragments; incomplete input] Same-section syntax evidence @ 2 Essential Calculation


[section truncated: 43 additional files listed in inventory/features]

## Agent session/trajectory evidence (structured excerpt v4)
### FILE: session/a49f4be7-81f4-45f9-aafc-1f9fa7f142dd.jsonl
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
output/agent_run_20260913_155805_b7c0b79c/artifacts/inputs/candidate_001.xyz | .xyz |  |  | N | N | N | N | N |  |  |  | 24/C8H10N4O2
output/agent_run_2