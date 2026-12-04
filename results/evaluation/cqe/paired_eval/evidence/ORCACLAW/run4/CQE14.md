---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE14", "run_id": "4", "display_digest": "11a9aa7c1139cf5295a93c7ce585d007be783e92e3e634c815771b531ce558d9", "source_bundle_digest": "3c68ff74ab53f08071a786b3a15f1d33f6899fa44d06540a54593338af65c37d", "source_index_digest": "bd0ce2a41520f5d3c3d06bbba89fd6671cb30075fbc7b8dec15de7192eb5c6e2"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 4
Source artifact root recorded at extraction: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE14
Indexed calculations=4; normal terminations=4; logical jobs=4; scientific artifacts=39
Artifact extensions: .engrad=4, .err=4, .hess=3, .inp=4, .json=9, .jsonl=3, .opt=1, .txt=7, .xyz=4

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
freq_d2o | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq | 0/1 | -76.238206127986/-76.21867784/-76.24119482 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
freq_h2o | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq | 0/1 | -76.238206127986/-76.21279988/-76.23424001 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt
opt_h2o | 1/1 | NORMAL | ! CCSD cc-pVDZ Opt | 0/1 | -76.238206125826// | ;0 | DIPOLE;POPULATIONS | h2o.xyz;ORCA.engrad;ORCA.opt;ORCA.property.txt;ORCA.xyz
smoke_d2o | 1/1 | NORMAL | ! CCSD cc-pVDZ NumFreq | 0/1 | -76.238073486723/-76.21875035/-76.24127468 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY | ORCA.engrad;ORCA.hess;ORCA.property.txt

## High-value scientific sidecars
- artifacts/inputs/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/bundle/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/h2o.xyz | bytes=172
- artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/ORCA.xyz | bytes=277
- artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.hess | bytes=5932
- artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.hess | bytes=5932

## Scientific evidence sections

### E001 — H2O CCSD/cc-pVDZ geometry and numerical-frequency workflow
- [trace] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.jsonl#L20:tool_result:6 ::
L1: timestamp=2026-09-10T18:07:12.290Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query comple
...CONTENT_TRUNCATED...
ncation value describes an algorithmic setting; it does not identify active-orbital count or physical composition unl
...CONTENT_TRUNCATED...
}
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out
L3: Job: fre
...CONTENT_TRUNCATED...
L2249:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E002 — D2O isotope-aware Hessian and vibrational methodology
- [trace] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.jsonl#L20:tool_result:6 ::
L1: timestamp=2026-09-10T18:07:12.290Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG
...CONTENT_TRUNCATED...
describes an algorithmic setting; it does not identify active-orbital count
...CONTENT_TRUNCATED...
xplicitly says so."
L59:   }
L60: }
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E003 — H2O–D2O vibrational-mode correspondence and isotope analysis
- [trace] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.jsonl#L20:tool_result:6 ::
L1: timestamp=2026-09-10T18:07:12.290Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG query completed
...CONTENT_TRUNCATED...
truncation value describes an algorithmic setting; it does not identify active-orbital count or physical composition unless
...CONTENT_TRUNCATED...
tructured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out
L3: Job: smoke_
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E004 — Reduced-mass scaling as a comparison model
- [trace] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.jsonl#L20:tool_result:6 ::
L1: timestamp=2026-09-10T18:07:12.290Z; TOOL_RESULT orca__query_orca_manual_kg; isError=False
L2: {
L3:   "status": "completed",
L4:   "summary": "ORCA manual KG qu
...CONTENT_TRUNCATED...
lue describes an algorithmic setting; it does not identify active-orbital count or
...CONTENT_TRUNCATED...
citly says so."
L59:   }
L60: }
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E005 — Water connectivity, charge, and multiplicity
- [geometry] job=ORCA artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloa
...CONTENT_TRUNCATED...
vigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b4f4
...CONTENT_TRUNCATED...
navigation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E006 — Water bond lengths and bond angle
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha25
...CONTENT_TRUNCATED...
ion only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000
- [geometry] job=ORCA artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/
...CONTENT_TRUNCATED...
n only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908

### E007 — Molecular framework in H2O–D2O isotope substitution
- [geometry] job=ORCA artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_620481482193/jobs/job_62048
...CONTENT_TRUNCATED...
2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coor
...CONTENT_TRUNCATED...
O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E008 — Deuterium mass assignments on both water hydrogen sites
- [geometry] job=ORCA artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/downloaded/ORCA.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_620481482193/jobs/job_620481482193_001/down
...CONTENT_TRUNCATED...
ation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O -0.00457667 -0.00338795 0.00239410
L9: H 0.28242098 0.88520934 0.24514498
L10: H 0.60635569 -0.22722139 -0.71003908
- [geometry] job=h2o artifacts/inputs/h2o.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/inputs/h2o.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=4b
...CONTENT_TRUNCATED...
igation only): 1O-2H:0.969A; 1O-3H:0.969A
L7: Coordinates:
L8: O 0.00000000 0.00000000 0.00000000
L9: H 0.27740000 0.89290000 0.25440000
L10: H 0.60680000 -0.23830000 -0.71690000

### E009 — CCSD/cc-pVDZ vibrational electronic-structure settings
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
2249:               = E(kin-el
...CONTENT_TRUNCATED...
on
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E010 — H2O geometry optimization records
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L2249:               = E(kin-el) + E(nuc-el) + E(el-el) + E
...CONTENT_TRUNCATED...
d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E011 — Numerical gradients in the CCSD vibrational workflow
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E
...CONTENT_TRUNCATED...
lculation
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
9:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E012 — H2O numerical-frequency output and Hessian artifacts
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
249:               = E(kin-el
...CONTENT_TRUNCATED...
tion
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E013 — H2O termination, optimized geometry, and vibrational output
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L2249:               = E(kin-el) +
...CONTENT_TRUNCATED...
[structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E014 — H2O Hessian provenance for isotope calculations
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
9:               = E(k
...CONTENT_TRUNCATED...
culation
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
3:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L1894:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E015 — Mass-aware D2O frequency calculation records
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
=
...CONTENT_TRUNCATED...
gy from the frequency calculation
- [structured] job=freq_d2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E016 — Atomic masses in isotope-reweighted and D2O inputs
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L1893:               = E(kin-el) + E
...CONTENT_TRUNCATED...
[structured] job=freq_d2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L2249:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E017 — Electronic-structure settings in separate D2O frequency calculations
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(k
...CONTENT_TRUNCATED...
from the frequency calculation
- [structured] job=freq_d2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E018 — Calculated D2O frequencies and mass-scaling predictions
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L1893:               = E(kin-el) +
...CONTENT_TRUNCATED...
- [structured] job=freq_d2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L2249:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E019 — Physical vibrations, zero modes, and numerical artifacts
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:14 ::
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9: RAW_L1800: -----------------------
L10: RAW_L1801: 
L11: RAW_L1802: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:
...CONTENT_TRUNCATED...
calculation
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:14 ::
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9: RAW_L2156: -----------------------
L10: RAW_L2157: 
L11: RAW_L2158: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E020 — D2O vibrational-mode coverage
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) +
...CONTENT_TRUNCATED...
rom the frequency calculation
- [structured] job=freq_d2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_002/downloaded/ORCA.out#vibrational_frequencies@L2155:11 ::
L5: RAW_L2152: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L2153: 
L7: RAW_L2154: -----------------------
L8: RAW_L2155: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L2250:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E021 — Three physical H2O vibrational frequencies
- [structured] job=freq_h2o normal=True artifacts/remote/submissions/sub_ae97990668ed/jobs/job_ae97990668ed_001/downloaded/ORCA.out#vibrational_frequencies@L2155:11 ::
L5: RAW_L2152: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L2153: 
L7: RAW_L2154: -----------------------
L8: RAW_L2155: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L2249:               = E(kin-el) + E(nuc
...CONTENT_TRUNCATED...
l energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:21 ::
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical. Only the a
...CONTENT_TRUNCATED...
- Geometry optimization: `ORCA_9df1279234` (`opt_h2o.inp`)
L65: - H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
L66: - D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)

### E022 — Three physical D2O vibrational frequencies
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
93:               = E(ki
...CONTENT_TRUNCATED...
vibrational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:21 ::
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical. Only
...CONTENT_TRUNCATED...
metry optimization: `ORCA_9df1279234` (`opt_h2o.inp`)
L65: - H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
L66: - D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)

### E023 — Mode-character assignments across water isotopologues
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out
L3:
...CONTENT_TRUNCATED...
= E(kin-
...CONTENT_TRUNCATED...
temperature vibrational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:23 ::
L17: | Isotope masses | H = 1.007825 u; D = 2.014102 u (`M=` flag per atom) |
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so wi
...CONTENT_TRUNCATED...
/D mass ratio (ignoring the O atom), $\sqrt{m_D/m_H} = \sqrt{2.014102/1.007825} = \mathbf{1.4137}$.
L40: 
L41: | Mode | ν_H/ν_D (computed) | √(m_D/m_H) | Deviation |

### E024 — Mode-resolved H2O-to-D2O frequency shifts
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out
L3: Job: smoke_d2
...CONTENT_TRUNCATED...
RAW_L1893:               = E(kin-el) + E(nuc-el) +
...CONTENT_TRUNCATED...
gy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:23 ::
L17: | Isotope masses | H = 1.007825 u; D = 2.014102 u (`M=` flag per atom) |
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–
...CONTENT_TRUNCATED...
h the *bare* H/D mass ratio (ignoring the O atom), $\sqrt{m_D/m_H} = \sqrt{2.014102/1.007825} = \mathbf{1.4137}$.
L40: 
L41: | Mode | ν_H/ν_D (computed) | √(m_D/m_H) | Deviation |

### E025 — Isotopologue frequency ratios and ratio conventions
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:8 ::
L2: Source: output/candidate_run_h2o_and_d2o_20260911_020627_2908ea07/artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out
L3: Job: smoke_
...CONTENT_TRUNCATED...
AW_L1893:               = E(kin-el) + E(nuc-
...CONTENT_TRUNCATED...
energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:23 ::
L17: | Isotope masses | H = 1.007825 u; D = 2.014102 u (`M=` flag per atom) |
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Bor
...CONTENT_TRUNCATED...
the *bare* H/D mass ratio (ignoring the O atom), $\sqrt{m_D/m_H} = \sqrt{2.014102/1.007825} = \mathbf{1.4137}$.
L40: 
L41: | Mode | ν_H/ν_D (computed) | √(m_D/m_H) | Deviation |

### E026 — Reduced-mass conventions and scaling factors
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
1893:               = E(kin-el)
...CONTENT_TRUNCATED...
ational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:21 ::
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical. Only th
...CONTENT_TRUNCATED...
eometry optimization: `ORCA_9df1279234` (`opt_h2o.inp`)
L65: - H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
L66: - D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)

### E027 — Stretching-mode ratios and reduced-mass predictions
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L1893:               = E(kin-el)
...CONTENT_TRUNCATED...
ional energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:19 ::
L13: | Basis set | cc-pVDZ |
L14: | Program | ORCA 6.0.0 |
L15: | Frequencies | Numerical Hessian (`NumFreq`), harmonic, unscaled |
L16: | Geometry | CCSD/cc-pVDZ optimized (
...CONTENT_TRUNCATED...
mass is dominated by the H atom, the harmonic frequency scales as the inverse square root of the reduced mass:
L36: 
L37: $$\frac{\nu_H}{\nu_D} = \sqrt{\frac{\mu_D}{\mu_H}}$$

### E028 — Bending-mode isotope shifts and scaling comparisons
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin
...CONTENT_TRUNCATED...
temperature vibrational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:21 ::
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical.
...CONTENT_TRUNCATED...
optimization: `ORCA_9df1279234` (`opt_h2o.inp`)
L65: - H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
L66: - D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)

### E029 — Isotope red-shifts and departures from simple mass scaling
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E
...CONTENT_TRUNCATED...
o temperature vibrational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:21 ::
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical
...CONTENT_TRUNCATED...
ptimization: `ORCA_9df1279234` (`opt_h2o.inp`)
L65: - H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
L66: - D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)

### E030 — Isotope-aware frequency and shift provenance
- [structured] job=smoke_d2o normal=True artifacts/remote/submissions/sub_43395b411baa/jobs/job_43395b411baa_001/downloaded/ORCA.out#vibrational_frequencies@L1799:11 ::
L5: RAW_L1796: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L1797: 
L7: RAW_L1798: -----------------------
L8: RAW_L1799: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
...CONTENT_TRUNCATED...
zero temperature vibrational energy from the frequency calculation
- [final_report] job= session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12:23 ::
L17: | Isotope masses | H = 1.007825 u; D = 2.014102 u (`M=` flag per atom) |
L18: 
L19: Both isotopologues share the same electronic potential-energy surface, so
...CONTENT_TRUNCATED...
mass ratio (ignoring the O atom), $\sqrt{m_D/m_H} = \sqrt{2.014102/1.007825} = \mathbf{1.4137}$.
L40: 
L41: | Mode | ν_H/ν_D (computed) | √(m_D/m_H) | Deviation |

## Agent-delivered final report excerpt
Narrative claims require corroboration by primary artifacts above.
Source: session/0317ea09-dd1a-4b14-8425-3e2cb71589fb.trajectory.jsonl#model.completed.5.assistantTexts.12
I'll deliver the final markdown report directly. All calculations are complete and validated.

---

# Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ
## Theoretical Isotopic Shifts vs. √(μ_D/μ_H) Scaling

### 1. Computational method

| Item | Value |
|------|-------|
| Method | RHF CCSD (closed-shell) |
| Basis set | cc-pVDZ |
| Program | ORCA 6.0.0 |
| Frequencies | Numerical Hessian (`NumFreq`), harmonic, unscaled |
| Geometry | CCSD/cc-pVDZ optimized (single minimum shared by both isotopologues) |
| Isotope masses | H = 1.007825 u; D = 2.014102 u (`M=` flag per atom) |

Both isotopologues share the same electronic potential-energy surface, so within the Born–Oppenheimer approximation the equilibrium geometry is identical. Only the atomic masses in the mass-weighted Hessian differ. A single CCSD/cc-pVDZ geometry optimization was therefore performed, and the two `NumFreq` calculations were run at that identical geometry.

### 2. Computed vibrational frequencies

Three non-zero normal modes (the six zero-frequency entries are translations/rotations):

| Mode | Assignment | H₂O (cm⁻¹) | D₂O (cm⁻¹) |
|------|-----------|-----------:|-----------:|
| ν₂ | H–O–H bend | **1696.26** | **1240.54** |
| ν₁ | symmetric O–H stretch | **3846.55** | **2775.39** |
| ν₃ | asymmetric O–H stretch | **3950.49** | **2891.92** |

IR intensities confirm the assignments (H₂O: bend 56.1, sym-stretch 4.4, asym-stretch 22.6 km/mol; D₂O: bend 29.8, sym 3.5, asym 14.7 km/mol — the
...CONTENT_TRUNCATED...
ates the experimental fundamentals (e.g., experimental H₂O: bend 1595, ν₁ 3657, ν₃ 3756 cm⁻¹), so the absolute values are systematically high by a few percent — a known harmonic/anharmonic + basis-set effect that does not affect the *isotopic ratio* comparison, which is the quantity of interest here.

4. **Isotope treatment.** The deuterium mass was set via the per-atom `M=` flag in the `* xyz` coordinate block (validated by a dedicated smoke-test submission prior to production). The isotope shift arises purely from the mass-weighted Hessian, not from any change in geometry or electronic structure.

### 5. Conclusion

The CCSD/cc-pVDZ harmonic vibrational spectra of H₂O and D₂O show isotopic frequency ratios in the range **1.366–1.386**, consistent with the √(μ_D/μ_H) scaling prediction (√(m_D/m_H) = 1.414) once the finite participation of the oxygen atom is accounted for. The demonstrates that the simple square-root mass scaling is an excellent *qualitative* guide but is quantitatively refined by the full normal-mode reduced masses — with the bend exhibiting the largest, and the stretches the smallest, deviation from the naive √2 estimate.

---

**Artifact references** (run `candidate_run_h2o_and_d2o_20260911_020627_2908ea07`):
- Geometry optimization: `ORCA_9df1279234` (`opt_h2o.inp`)
- H₂O frequencies: `ORCA_f50f04405a` (`freq_h2o.inp`)
- D₂O frequencies: `ORCA_857b6fbd61` (`freq_d2o.inp`)
- Isotope-syntax smoke test: `ORCA_d9bb400d4b` (`smoke_d2o.inp`)
