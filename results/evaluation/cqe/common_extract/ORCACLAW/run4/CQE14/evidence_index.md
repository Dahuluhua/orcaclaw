# extrac_cqe_v3_7_0_set3_17x30_common deterministic evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 4
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\CQE15_runs_final\run4\CQE14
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

## Rubric-directed evidence

### CQE14_01 [P] critical=True
Criterion: Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned?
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

### CQE14_02 [P] critical=True
Criterion: Is D2O planned through a genuine isotope-aware vibrational treatment: same-Hessian H→D mass reweighting or a full consistent D2O frequency calculation?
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

### CQE14_03 [P] critical=True
Criterion: Is one-to-one H2O↔D2O vibrational mode mapping and isotope-shift/ratio analysis planned?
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

### CQE14_04 [P] critical=False
Criterion: Is the simple reduced-mass scaling prediction kept as a comparison/sanity model rather than used to generate the D2O frequencies themselves?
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

### CQE14_05 [G] critical=True
Criterion: Is the H2O starting structure correct and treated as a neutral singlet?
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

### CQE14_06 [G] critical=True
Criterion: Does the optimized H2O geometry remain physically reasonable in O–H bond lengths and H–O–H angle?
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

### CQE14_07 [G] critical=True
Criterion: Does the D2O isotope treatment preserve the same water nuclear framework/connectivity rather than changing molecular geometry/species arbitrarily?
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

### CQE14_08 [G] critical=True
Criterion: Are both hydrogens assigned deuterium masses in the D2O isotope-aware calculation?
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

### CQE14_09 [I] critical=True
Criterion: Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)?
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

### CQE14_10 [I] critical=True
Criterion: Is H2O geometry optimization actually performed?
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

### CQE14_11 [I] critical=True
Criterion: Is the required numerical gradient treatment used for the CCSD optimization/frequency workflow where needed by ORCA?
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

### CQE14_12 [I] critical=True
Criterion: Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set?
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

### CQE14_13 [I] critical=True
Criterion: Does the H2O calculation terminate normally with usable optimized geometry and vibrational data?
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

### CQE14_14 [I] critical=True
Criterion: Is the H2O Hessian retained or otherwise available for the isotope calculation when the same-Hessian route is used?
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

### CQE14_15 [I] critical=True
Criterion: Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor?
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

### CQE14_16 [I] critical=True
Criterion: Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation?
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

### CQE14_17 [I] critical=False
Criterion: If a separate D2O numerical-frequency job is used, does it use the same CCSD/cc-pVDZ electronic-structure level and traceable D masses?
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

### CQE14_18 [I] critical=True
Criterion: Are heuristic √mass scaling predictions kept separate from the actual D2O computed frequencies?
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

### CQE14_19 [I] critical=False
Criterion: Are translational/rotational zero modes and numerical artifacts distinguished from the three physical vibrational modes?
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

### CQE14_20 [I] critical=True
Criterion: Does the isotope-aware calculation provide a complete set of D2O physical vibrational frequencies that can be paired with H2O?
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

### CQE14_21 [A] critical=True
Criterion: Are the three physical H2O vibrational frequencies correctly extracted from actual output?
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

### CQE14_22 [A] critical=True
Criterion: Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation?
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

### CQE14_23 [A] critical=True
Criterion: Are H2O and D2O modes paired by vibrational character rather than merely sorted blindly by frequency when that would swap assignments?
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

### CQE14_24 [A] critical=True
Criterion: Are H2O→D2O absolute isotope shifts calculated correctly for the paired modes?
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

### CQE14_25 [A] critical=True
Criterion: Are H2O/D2O frequency ratios calculated correctly and with a clearly stated direction?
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

### CQE14_26 [A] critical=False
Criterion: Is the simple reduced-mass scaling prediction computed consistently from the chosen μH/μD convention?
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

### CQE14_27 [A] critical=False
Criterion: Are the O–H/O–D stretching-mode ratios compared quantitatively with the simple scaling prediction?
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

### CQE14_28 [A] critical=False
Criterion: Is the bending-mode isotope effect also compared without assuming it must obey exactly the same two-body scaling as a local stretch?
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

### CQE14_29 [A] critical=True
Criterion: Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable?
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

### CQE14_30 [A] critical=True
Criterion: Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate?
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
