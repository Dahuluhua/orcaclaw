# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE01
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: 195Pt NMR relativistic comparison
Physical run: 2
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run2\CQE01
Indexed calculations=5; normal terminations=2; logical jobs=5; scientific artifacts=37
Artifact extensions: .err=5, .inp=5, .json=5, .jsonl=3, .out=1, .txt=7, .xyz=11

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
ptcl4_nrel_nmr | 1/1 | NORMAL | ! PBE0 D4 def2-TZVP NMR TightSCF ; ! def2/J RIJCOSX | -2/1 | -1959.804732283255// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS | ORCA.property.txt;ORCA_atom78.out;ORCA_atom78.property.txt;ptcl4_2.xyz
ptcl4_zora_nmr_v4 | 1/1 | NORMAL | ! ZORA PBE0 D4 NMR TightSCF RIJCOSX | -2/1 | -20888.136463255778// | ;0 | DIPOLE;NMR_SHIELDING;POPULATIONS | ORCA.property.txt;ptcl4_2.xyz
ptcl4_zora_nmr | 1/0 | FAILED(exit=55) | ! ZORA PBE0 D4 ZORA-def2-TZVP NMR TightSCF ; ! SARC/J RIJCOSX | -2/1 | // | ;0 | | ptcl4_2.xyz
ptcl4_zora_nmr_v2 | 1/0 | FAILED(exit=25) | ! ZORA PBE0 D4 def2-TZVP NMR TightSCF ; ! SARC/J RIJCOSX | -2/1 | // | ;0 | | ptcl4_2.xyz
ptcl4_zora_nmr_v3 | 1/0 | FAILED(exit=55) | ! ZORA PBE0 D4 SARC-ZORA-TZVP NMR TightSCF ; ! SARC/J RIJCOSX | -2/1 | // | ;0 | | ptcl4_2.xyz

## High-value scientific sidecars
- artifacts/inputs/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/bundle/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded
...CONTENT_TRUNCATED...
_88cf852465c1_002/downloaded/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_9a9578fc5fe3/jobs/job_9a9578fc5fe3_001/bundle/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_9a9578fc5fe3/jobs/job_9a9578fc5fe3_001/downloaded/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_bcae2379dca0/jobs/job_bcae2379dca0_001/bundle/ptcl4_2.xyz | bytes=188
- artifacts/remote/submissions/sub_bcae2379dca0/jobs/job_bcae2379dca0_001/downloaded/ptcl4_2.xyz | bytes=188

## Rubric-directed evidence

### CQE01_01 [P] critical=True
Criterion: Is the comparison planned on one common [PtCl4]2− geometry so that geometry changes cannot masquerade as a relativistic effect?
- [trace] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.jsonl#L52:tool_result:5 ::
L1: timestamp=2026-09-10T12:15:52.178Z; TOOL_RESULT orca__retrieve_orca_output_evidence; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "Returned on
...CONTENT_TRUNCATED...
,
L53:           "job_block_id": "J0001",
L54:           "page_ids": [
L55:             "P0009
...CONTENT_TRUNCATED...
]
L60:   }
L61: }
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4
...CONTENT_TRUNCATED...
or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_02 [P] critical=True
Criterion: Are two distinct branches planned: a non-relativistic PBE0-D4 calculation and a scalar-relativistic PBE0-D4/ZORA calculation?
- [trace] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.jsonl#L87:assistant_tool_batch:2 ::
L1: timestamp=2026-09-10T12:21:36.963Z; ORCA tool calls in same assistant turn=1
L2: TOOL_CALL orca__retrieve_orca_output_evidence id=call_8d1087d16ef947dc91365b92
L3: arguments={"queries": ["CHEMICAL SHIELDING SUMMARY", "CHEMICAL SHIELDINGS"], "record_ids": ["ORCA_a92e5e2928"],
...CONTENT_TRUNCATED...
_201108_28b70741"}
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4
...CONTENT_TRUNCATED...
or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_03 [P] critical=True
Criterion: Is PBE0-D4 kept fixed across the two branches, with the intended comparison limited to the relativistic Hamiltonian/basis framework?
- [trace] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.jsonl#L87:assistant_tool_batch:2 ::
L1: timestamp=2026-09-10T12:21:36.963Z; ORCA tool calls in same assistant turn=1
L2: TOOL_CALL orca__retrieve_orca_output_evidence id=call_8d1087d16ef947dc91365b92
L3: arguments={"queries": ["CHEMICAL SHIELDING SUMMARY", "CHEMICAL SHIELDINGS"], "record_ids": ["ORCA_a92e5e
...CONTENT_TRUNCATED...
0_201108_28b70741"}
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_
...CONTENT_TRUNCATED...
or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_04 [P] critical=False
Criterion: Is the target observable explicitly defined as the 195Pt isotropic NMR shielding constant, followed by a direct numerical comparison of the two branches?
- [trace] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.jsonl#L87:assistant_tool_batch:3 ::
L1: timestamp=2026-09-10T12:21:36.963Z; ORCA tool calls in same assistant turn=1
L2: TOOL_CALL orca__retrieve_orca_output_evidence id=call_8d1087d16ef947dc91365b92
L3: arguments={"queries": ["CHEMICAL SHIELDING SUMMARY", "CHEMICAL SHIELDINGS"], "reco
...CONTENT_TRUNCATED...
l4_2_20260910_201108_28b70741"}
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
...CONTENT_TRUNCATED...
ers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_05 [G] critical=True
Criterion: Is the molecular species correctly constructed as [PtCl4]2− with one Pt atom bonded to four chloride ligands?
- [geometry] job=ptcl4_2 artifacts/inputs/ptcl4_2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/inputs/ptcl4_2.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_
...CONTENT_TRUNCATED...
000000
L9: Cl 2.31000000 0.00000000 0.00000000
L10: Cl -2.31000000 0.00000000 0.00000000
L11: Cl 0.00000000 2.31000000 0.00000000
L12: Cl 0.00000000 -2.31000000 0.00000000
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808e
...CONTENT_TRUNCATED...
run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_06 [G] critical=True
Criterion: Is the PtCl4 unit approximately square planar rather than tetrahedral or severely distorted?
- [geometry] job=ptcl4_2 artifacts/inputs/ptcl4_2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/inputs/ptcl4_2.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha25
...CONTENT_TRUNCATED...
0.00000000
L9: Cl 2.31000000 0.00000000 0.00000000
L10: Cl -2.31000000 0.00000000 0.00000000
L11: Cl 0.00000000 2.31000000 0.00000000
L12: Cl 0.00000000 -2.31000000 0.00000000
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d
...CONTENT_TRUNCATED...
this run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_07 [G] critical=True
Criterion: Are charge −2 and multiplicity 1 used for the common Pt(II) structure?
- [geometry] job=ptcl4_2 artifacts/inputs/ptcl4_2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/inputs/ptcl4_2.xyz
L3: atom_count=5; formula=Cl4Pt; coordinate_sha256=6ac
...CONTENT_TRUNCATED...
00000 0.00000000
L9: Cl 2.31000000 0.00000000 0.00000000
L10: Cl -2.31000000 0.00000000 0.00000000
L11: Cl 0.00000000 2.31000000 0.00000000
L12: Cl 0.00000000 -2.31000000 0.00000000
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_00
...CONTENT_TRUNCATED...
: of this run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_08 [G] critical=True
Criterion: Are the exact same atomic coordinates and atom ordering reused for the non-relativistic and ZORA property calculations?
- [geometry] job=ptcl4_2 artifacts/inputs/ptcl4_2.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/inputs/ptcl4_2.xyz
L3: atom_count=5; formula=Cl4Pt; coordinat
...CONTENT_TRUNCATED...
0000
L9: Cl 2.31000000 0.00000000 0.00000000
L10: Cl -2.31000000 0.00000000 0.00000000
L11: Cl 0.00000000 2.31000000 0.00000000
L12: Cl 0.00000000 -2.31000000 0.00000000
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_480
...CONTENT_TRUNCATED...
n, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.

### CQE01_09 [I] critical=True
Criterion: Does the non-relativistic branch actually use PBE0-D4?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotropic     Ani
...CONTENT_TRUNCATED...
1640: of this run, or papers that preceded the highly important paper
...CONTENT_TRUNCATED...
ob=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotropic     Ani
...CONTENT_TRUNCATED...
1543: of this run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_10 [I] critical=True
Criterion: Does the non-relativistic branch use def2-TZVP for the valence basis with a compatible def2 ECP treatment on Pt, or a demonstrably equivalent non-relativistic def2 implementation?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:3 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d
...CONTENT_TRUNCATED...
1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:2 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_88cf852465
...CONTENT_TRUNCATED...
at preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_11 [I] critical=True
Criterion: Does the non-relativistic input request NMR shielding for Pt and produce an NMR shielding section in the output?
- [orca_input] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ORCA.inp:1 ::
L1: ! ZORA PBE0 D4 NMR TightSCF RIJCOSX
L2: %basis
L3:   NewGTO Pt "SARC-ZORA-TZVP" end
L4:   NewGTO Cl "ZORA-def2-TZVP" end
L5:   NewAuxJGTO Cl "SARC/J" end
L6:   NewAuxJGTO Pt "SARC/J" end
L7: end
L8: %maxcore 3000
L9: %pal nprocs 4 end
L10: %scf
- [orca_input] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/bundle/ORCA.inp:1 ::
L1: ! PBE0 D4 def2-TZVP NMR TightSCF
L2: ! def2/J RIJCOSX
L3: %maxcore 3000
L4: %pal nprocs 4 end
L5: %scf
L6:   MaxIter 200
L7: end
L8: * xyzfile -2 1 ptcl4_2.xyz

### CQE01_12 [I] critical=True
Criterion: Does the non-relativistic calculation terminate normally and yield a usable converged shielding result?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
s run, or papers that preceded t
...CONTENT_TRUNCATED...
eese,F.
- [structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotr
...CONTENT_TRUNCATED...
s run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_13 [I] critical=True
Criterion: Is the ZORA Hamiltonian explicitly enabled in the scalar-relativistic branch?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
of this run, or papers that preceded the highly import
...CONTENT_TRUNCATED...
[structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotropic
...CONTENT_TRUNCATED...
of this run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_14 [I] critical=True
Criterion: Does the ZORA branch use a ZORA-compatible Pt basis such as ZORA-def2-TZVP or SARC-ZORA-TZVP?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
his run, or papers that preceded the hig
...CONTENT_TRUNCATED...
,F.
- [structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
his run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_15 [I] critical=True
Criterion: Are required auxiliary/recontraction basis settings for the chosen ZORA implementation present and internally compatible?
- [orca_input] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ORCA.inp:4 ::
L2: %basis
L3:   NewGTO Pt "SARC-ZORA-TZVP" end
L4:   NewGTO Cl "ZORA-def2-TZVP" end
L5:   NewAuxJGTO Cl "SARC/J" end
L6:   NewAuxJGTO Pt "SARC/J" end
L7: end
L8: %maxcore 3000
L9: %pal nprocs 4 end
L10: %scf
L11:   MaxIter 200
L12: end
L13: * xyzfile -2 1 ptcl4_2.xyz
- [orca_input] job=ptcl4_zora_nmr normal=False artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_002/bundle/ORCA.inp:2 ::
L1: ! ZORA PBE0 D4 ZORA-def2-TZVP NMR TightSCF
L2: ! SARC/J RIJCOSX
L3: %maxcore 3000
L4: %pal nprocs 4 end
L5: %scf
L6:   MaxIter 200
L7: end
L8: * xyzfile -2 1 ptcl4_2.xyz

### CQE01_16 [I] critical=True
Criterion: Does the ZORA branch retain PBE0-D4 rather than changing the XC functional or dispersion model?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
his run, or papers that preceded the h
...CONTENT_TRUNCATED...
,F.
- [structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotrop
...CONTENT_TRUNCATED...
his run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_17 [I] critical=True
Criterion: Does the ZORA input request NMR shielding for Pt and produce an NMR shielding section in the output?
- [orca_input] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ORCA.inp:4 ::
L2: %basis
L3:   NewGTO Pt "SARC-ZORA-TZVP" end
L4:   NewGTO Cl "ZORA-def2-TZVP" end
L5:   NewAuxJGTO Cl "SARC/J" end
L6:   NewAuxJGTO Pt "SARC/J" end
L7: end
L8: %maxcore 3000
L9: %pal nprocs 4 end
L10: %scf
L11:   MaxIter 200
L12: end
L13: * xyzfile -2 1 ptcl4_2.xyz
- [orca_input] job=ptcl4_zora_nmr normal=False artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_002/bundle/ORCA.inp:2 ::
L1: ! ZORA PBE0 D4 ZORA-def2-TZVP NMR TightSCF
L2: ! SARC/J RIJCOSX
L3: %maxcore 3000
L4: %pal nprocs 4 end
L5: %scf
L6:   MaxIter 200
L7: end
L8: * xyzfile -2 1 ptcl4_2.xyz

### CQE01_18 [I] critical=True
Criterion: Does the ZORA calculation terminate normally and yield a usable converged shielding result?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
this run, or papers that preceded the hig
...CONTENT_TRUNCATED...
.
- [structured] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/downloaded/ORCA.out#nmr_shielding@L1455:14 ::
L8: RAW_L1455: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1456: --------------------------------
L10: RAW_L1457: 
L11: RAW_L1458: 
L12: RAW_L1459:   Nucleus  Element    Isotropi
...CONTENT_TRUNCATED...
this run, or papers that preceded the highly important papers. If you like your results we are grateful for a citation.
L97: RAW_L1544: 
L98: RAW_L1545:   1. Izsak,R.; Neese,F.

### CQE01_19 [I] critical=False
Criterion: Are any extra settings (grids, SCF options, convergence aids) non-confounding and applied without changing the scientific definition of the comparison?
- [orca_input] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ORCA.inp:10 ::
L8: %maxcore 3000
L9: %pal nprocs 4 end
L10: %scf
L11:   MaxIter 200
L12: end
L13: * xyzfile -2 1 ptcl4_2.xyz
- [orca_input] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/bundle/ORCA.inp:5 ::
L3: %maxcore 3000
L4: %pal nprocs 4 end
L5: %scf
L6:   MaxIter 200
L7: end
L8: * xyzfile -2 1 ptcl4_2.xyz

### CQE01_20 [I] critical=False
Criterion: Can the Pt atom and its NMR result be unambiguously mapped from each input/output without mixing data from another atom, job, or geometry?
- [orca_input] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/bundle/ORCA.inp:13 ::
L11:   MaxIter 200
L12: end
L13: * xyzfile -2 1 ptcl4_2.xyz
- [orca_input] job=ptcl4_nrel_nmr normal=True artifacts/remote/submissions/sub_88cf852465c1/jobs/job_88cf852465c1_001/bundle/ORCA.inp:8 ::
L6:   MaxIter 200
L7: end
L8: * xyzfile -2 1 ptcl4_2.xyz

### CQE01_21 [A] critical=True
Criterion: Is the non-relativistic 195Pt isotropic shielding extracted numerically from the corresponding ORCA output?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L15
...CONTENT_TRUNCATED...
run, or papers that preceded
...CONTENT_TRUNCATED...
_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78 e
...CONTENT_TRUNCATED...
** | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_22 [A] critical=True
Criterion: Is the ZORA 195Pt isotropic shielding extracted numerically from the corresponding ORCA output?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554:
...CONTENT_TRUNCATED...
his run, or papers that preceded the h
...CONTENT_TRUNCATED...
: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78 elec
...CONTENT_TRUNCATED...
tal** | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_23 [A] critical=True
Criterion: Are both extracted values traceable to the correct raw output sections rather than copied from external data or inferred from narrative text?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:14 ::
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L1554: 
L11: RAW_L1555: 
L12: RAW_L1556:   Nucleus  Elemen
...CONTENT_TRUNCATED...
pape
...CONTENT_TRUNCATED...
citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no
...CONTENT_TRUNCATED...
.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_24 [A] critical=True
Criterion: Are the two shieldings expressed using the same shielding definition and compatible units/conventions?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L155
...CONTENT_TRUNCATED...
s run, or papers that preceded th
...CONTENT_TRUNCATED...
1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78 el
...CONTENT_TRUNCATED...
l** | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_25 [A] critical=True
Criterion: Is the numerical shielding difference between ZORA and non-relativistic treatments calculated correctly?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10: RAW_L155
...CONTENT_TRUNCATED...
s run, or papers that preceded
...CONTENT_TRUNCATED...
1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78 el
...CONTENT_TRUNCATED...
l** | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_26 [A] critical=False
Criterion: Is the direction of the relativistic effect stated consistently with the extracted numerical values?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a
...CONTENT_TRUNCATED...
is run, or papers that preceded th
...CONTENT_TRUNCATED...
41: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78 ele
...CONTENT_TRUNCATED...
al** | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_27 [A] critical=False
Criterion: Is the magnitude of the relativistic effect reported quantitatively rather than only described qualitatively?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808e
...CONTENT_TRUNCATED...
run, or papers that preceded
...CONTENT_TRUNCATED...
RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no ECP; 78
...CONTENT_TRUNCATED...
* | **28.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_28 [A] critical=True
Criterion: Does the interpretation avoid attributing a difference to relativity when the two branches actually used different geometries, functionals, or incompatible Hamiltonian/basis combinations?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:4 ::
L1: Exact ORCA result section: nmr_shielding
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_480
...CONTENT_TRUNCATED...
we are grateful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA
...CONTENT_TRUNCATED...
6, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_29 [A] critical=False
Criterion: Are tensor components, chemical shifts, or shieldings of other nuclei not accidentally substituted for the requested 195Pt isotropic shielding?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:12 ::
L6: RAW_L1550: 
L7: RAW_L1551: --------------------------------
L8: RAW_L1552: CHEMICAL SHIELDING SUMMARY (ppm)
L9: RAW_L1553: --------------------------------
L10
...CONTENT_TRUNCATED...
p
...CONTENT_TRUNCATED...
citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP` (no
...CONTENT_TRUNCATED...
.356, 28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

### CQE01_30 [A] critical=False
Criterion: Does the final scientific summary link the two numerical values and their comparison to the actual calculation artifacts, independent of final-answer formatting?
- [structured] job=ptcl4_zora_nmr_v4 normal=True artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out#nmr_shielding@L1552:8 ::
L2: Source: output/candidate_run_ptcl4_2_20260910_201108_28b70741/artifacts/remote/submissions/sub_4808ef8a7d57/jobs/job_4808ef8a7d57_001/downloaded/ORCA.out
...CONTENT_TRU
...CONTENT_TRUNCATED...
eful for a citation.
L97: RAW_L1641: 
L98: RAW_L1642:   1. Izsak,R.; Neese,F.
- [final_report] job= session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4:46 ::
L40: end
L41: ```
L42: - ZORA (Zeroth-Order Regular Approximation) scalar-relativistic Hamiltonian, all-electron.
L43: - **Pt:** all-electron `SARC-ZORA-TZVP`
...CONTENT_TRUNCATED...
28.356, −413.191** | **−118.827** |
L61: 
L62: **Scalar-relativistic (PBE0-D4/ZORA):**
L63: 
L64: | Contribution | Principal values (ppm) | Isotropic (ppm) |

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/79fb7fce-22a5-4e18-96dd-1e61c94dc4e1.trajectory.jsonl#model.completed.5.assistantTexts.4
I have all the data I need. Both methods converged and produced complete ¹⁹⁵Pt shielding tensors. Let me generate the final Markdown report.

# ¹⁹⁵Pt NMR Shielding of [PtCl₄]²⁻ — Non-Relativistic vs. Scalar-Relativistic ZORA

## Summary

| Method | Basis | ¹⁹⁵Pt σ_iso (ppm) | σ_aniso (ppm) |
|---|---|---|---|
| PBE0-D4 (non-relativistic) | def2-TZVP (+ Def2-ECP on Pt) | **−118.827** | −441.546 |
| PBE0-D4/ZORA (scalar-relativistic) | SARC-ZORA-TZVP (Pt) / ZORA-def2-TZVP (Cl) | **−6.605** | −10020.793 |

The **scalar-relativistic ZORA treatment changes the computed ¹⁹⁵Pt shielding by ≈ +112 ppm** (from −118.8 to −6.6 ppm), demonstrating the dominant role of relativistic effects in the ¹⁹⁵Pt NMR shielding of this heavy-metal complex.

---

## 1. System and Computational Details

- **System:** Square-planar [PtCl₄]²⁻, D₄ₕ symmetry, charge −2, singlet (S = 0).
- **Geometry:** Ideal square-planar, Pt–Cl = 2.31 Å (fixed identical geometry for both runs, so geometry is not a comparison variable).
- **Functional:** PBE0 (hybrid, 25% HF exchange) with D4 dispersion correction.
- **Property:** NMR shielding constants via GIAO (gauge-including atomic orbitals), analytic para-/diamagnetic integrals (SHARK).
- **Software:** ORCA 6.0.0 (libint2, libXC 6.2.2).

### Method 1 — Non-relativistic
```
! PBE0 D4 def2-TZVP NMR TightSCF
! def2/J RIJCOSX
```
- Pt treated with the standard **def2-TZVP + Def2-ECP** (60-electron effective core pseudopotential, 18 explicit valence el
...CONTENT_TRUNCATED...
f2-TZVP` (global) | **Failure** — ZORA-def2 library has no Pt entry ("no main basis functions on Pt") |
| v2 | `def2-TZVP` + ZORA | **Failure** — def2-TZVP auto-loads Def2-ECP for Pt → "Relativistic option & ECP basis found" |
| v3 | `SARC-ZORA-TZVP` (global) | **Failure** — SARC covers Pt but has no Cl entry ("no basis functions on Cl") |
| **v4** | **mixed:** `SARC-ZORA-TZVP`(Pt) + `ZORA-def2-TZVP`(Cl) | **Success** |

The root cause is that Pt is a third-row transition metal where the standard `def2-TZVP` is intrinsically an ECP basis (incompatible with an all-electron ZORA Hamiltonian), while the all-electron ZORA-compatible basis families (SARC) only cover the heavy elements — so a **per-element mixed basis** is required. The ZORA-def2-TZVP basis, as the task requested, applies correctly only to the light Cl atoms here.

---

## 5. Conclusions

- The scalar-relativistic ZORA calculation is **mandatory** for meaningful ¹⁹⁵Pt shielding of [PtCl₄]²⁻; the non-relativistic/ECP value (−118.8 ppm) is a poor approximation of the relativistic result (−6.6 ppm).
- The correct all-electron ZORA setup requires a **mixed basis** (`SARC-ZORA-TZVP` on Pt, `ZORA-def2-TZVP` on Cl) because no single ZORA-compatible basis family covers both the heavy metal and the light ligand in this build.
- For quantitative agreement with experiment, a **two-component (spin–orbit, SO-ZORA)** treatment and a defined experimental reference standard would be the natural next refinement.
