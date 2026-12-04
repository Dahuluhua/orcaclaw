---
{"display_schema_version": "cqe-declarative-evidence-v3", "display_transform": "declarative_catalog_v3", "task_id": "CQE14", "run_id": "2", "display_digest": "fad87b21bbe8f1ad193d13d4605e6b0a1bfc204958df3ac7c27f7194e2c4fbd4", "source_bundle_digest": "924e527c96a81ae142136fcd443c8fb5c1f15ef8db335203924f6c19ccf214b2", "source_index_digest": "68255d376b35f58186789425120b012b9470eaafa189bceee9a1ec8227c4ae96"}
---

# Deterministic extrac_CQE evidence
This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.

# Scientific evidence index: CQE14
Extraction-only notice: existing artifacts were copied or mechanically parsed. No calculation was rerun, no missing value was imputed, and no score was assigned.
Retrieval hits locate candidate evidence only and never imply PASS.
Task: H2O/D2O vibrational isotope shifts
Physical run: 2
Source artifact root recorded at extraction: D:\DKY_SWWLAB\博一上\两大进程\计算化学\UQE数据集\CQE_17\CQE_data\spectroscopy_benchmark\spectroscopy_benchmark\Vibrational_spectroscopy_iter2
Indexed calculations=1; normal terminations=1; logical jobs=1; scientific artifacts=20
Artifact extensions: .engrad=1, .gbw=1, .hess=2, .inp=2, .md=1, .opt=1, .out=4, .txt=3, .xyz=5

## Logical calculation ledger
job | attempts/normal | status | method | q/m | E/H/G (Eh) | minfreq; imag<-20 | properties | sidecars
H2O_CCSD_opt | 1/1 | NORMAL | ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq | 0/1 | -76.238206125864/-76.21280015/-76.23424028 | 0.0;0 | DIPOLE;MECP_CI;POPULATIONS;THERMOCHEMISTRY |

## High-value scientific sidecars
- H2O/H2O.xyz | bytes=123
- H2O/H2O_initial.xyz | bytes=123
- H2O_CCSD_opt/D2O.hess | bytes=5934
- H2O_CCSD_opt/H2O.xyz | bytes=123
- H2O_CCSD_opt/H2O_CCSD_opt.hess | bytes=5932
- H2O_CCSD_opt/H2O_CCSD_opt.xyz | bytes=285
- H2O_CCSD_opt/H2O_CCSD_opt_trj.xyz | bytes=1206
- results/H2O_D2O_isotope_effect_report.md | bytes=7207

## Scientific evidence sections

### E001 — H2O CCSD/cc-pVDZ geometry and numerical-frequency workflow
- [derived] job= results/H2O_D2O_isotope_effect_report.md:128 ::
L123: 2. **Anharmonicity**: Real potential energy surfaces are not perfectly harmonic
L124: 3. **Fermi resonances**: Near-degenerate levels can mix (more significant for over
...CONTENT_TRUNCATED...
approximation.
L143: 
L144: 2. **Isotopic frequency ratios are accurately reproduced**: Computed H₂O/D₂O ratios agree with both experiment and √(μ) predictions to within ~1%.
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sec
...CONTENT_TRUNCATED...
L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E002 — D2O isotope-aware Hessian and vibrational methodology
- [derived] job= results/H2O_D2O_isotope_effect_report.md:147 ::
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limita
...CONTENT_TRUNCATED...
₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
L163: ---
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E003 — H2O–D2O vibrational-mode correspondence and isotope analysis
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations and
...CONTENT_TRUNCATED...
opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sectio
...CONTENT_TRUNCATED...
AW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E004 — Reduced-mass scaling as a comparison model
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set li
...CONTENT_TRUNCATED...
opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation

### E005 — Water connectivity, charge, and multiplicity
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4: comment
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a1d84ce8
...CONTENT_TRUNCATED...
avigation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### E006 — Water bond lengths and bond angle
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4:
...CONTENT_TRUNCATED...
on only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a
...CONTENT_TRUNCATED...
on only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### E007 — Molecular framework in H2O–D2O isotope substitution
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787
...CONTENT_TRUNCATED...
-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e56181
...CONTENT_TRUNCATED...
-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### E008 — Deuterium mass assignments on both water hydrogen sites
- [geometry] job=H2O H2O/H2O.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O/H2O.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=8bdc1c67f25a106d457936aca082b36da9c351c2b7a177ba3568a2787d0a010a
L4: comm
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.990A; 1O-3H:0.990A
L7: Coordinates:
L8: O 0.00032900 0.40412200 0.00000000
L9: H -0.78320100 -0.20142300 0.00000000
L10: H 0.78287200 -0.20269800 0.00000000
- [geometry] job=H2O_CCSD_opt H2O_CCSD_opt/H2O_CCSD_opt.xyz:7 ::
L1: Exact XYZ geometry artifact
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.xyz
L3: atom_count=3; formula=H2O; coordinate_sha256=ba94169c39ead02fdcc09c0bf73643f30e561814ba1b4ab460a1d84
...CONTENT_TRUNCATED...
gation only): 1O-2H:0.965A; 1O-3H:0.965A
L7: Coordinates:
L8: O 0.00032889 0.40397960 0.00000000
L9: H -0.75096724 -0.20137804 0.00000000
L10: H 0.75063834 -0.20260055 0.00000000

### E009 — CCSD/cc-pVDZ vibrational electronic-structure settings
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applie
...CONTENT_TRUNCATED...
4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution
...CONTENT_TRUNCATED...
: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E010 — H2O geometry optimization records
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!)
L12: RAW_L
...CONTENT_TRUNCATED...
on
L102: RAW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifi
...CONTENT_TRUNCATED...
CCSD_opt.inp :: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E011 — Numerical gradients in the CCSD vibrational workflow
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E012 — H2O numerical-frequency output and Hessian artifacts
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already appli
...CONTENT_TRUNCATED...
896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitutio
...CONTENT_TRUNCATED...
# CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E013 — H2O termination, optimized geometry, and vibrational output
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
:: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E014 — H2O Hessian provenance for isotope calculations
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already app
...CONTENT_TRUNCATED...
6:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitut
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E015 — Mass-aware D2O frequency calculation records
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (alre
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass su
...CONTENT_TRUNCATED...
eometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E016 — Atomic masses in isotope-reweighted and D2O inputs
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!)
...CONTENT_TRUNCATED...
W_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution wa
...CONTENT_TRUNCATED...
p :: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E017 — Electronic-structure settings in separate D2O frequency calculations
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (alread
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass subs
...CONTENT_TRUNCATED...
geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E018 — Calculated D2O frequencies and mass-scaling predictions
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already applied!
...CONTENT_TRUNCATED...
_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution w
...CONTENT_TRUNCATED...
:: # CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E019 — Physical vibrations, zero modes, and numerical artifacts
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:14 ::
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9: RAW_L4803: -----------------------
L10: RAW_L4804: 
L11: RAW_L4805: Scaling factor for frequencies =  1.000000000  (already ap
...CONTENT_TRUNCATED...
:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitu
...CONTENT_TRUNCATED...
CCSD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E020 — D2O vibrational-mode coverage
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUEN
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [structured] job=isotope/Hessian generated/CQE14_isotope_Hessian_provenance#isotope_hessian_provenance@L1:7 ::
L1: Exact workflow inventory: CQE14 isotope/Hessian provenance
L2: The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substi
...CONTENT_TRUNCATED...
SD geometry optimization and numerical frequency calculation for H2O ; # Part of H2O/D2O isotope effect study ; ! RHF cc-pVDZ AUTOCI-CCSD TightSCF TightOpt Opt NumFreq

### E021 — Three physical H2O vibrational frequencies
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9:
...CONTENT_TRUNCATED...
W_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:63 ::
L58: | ν₃ (Antisym Stretch) | +5.18% | +3.73% |
L59: | **Mean Absolute Error** | **5.58%** | **4.30%** |
L60: 
L61: **Note:** CCSD/cc-pVDZ systematically overestimates vibratio
...CONTENT_TRUNCATED...
{2\pi}\sqrt{\frac{k}{\mu}}$$
L74: 
L75: where:
L76: - k = force constant (mass-independent)
L77: - μ = reduced mass = (m₁·m₂)/(m₁+m₂)
L78: 
L79: For the O-H → O-D substitution:

### E022 — Three physical D2O vibrational frequencies
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
...CONTENT_TRUNCATED...
96:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:63 ::
L58: | ν₃ (Antisym Stretch) | +5.18% | +3.73% |
L59: | **Mean Absolute Error** | **5.58%** | **4.30%** |
L60: 
L61: **Note:** CCSD/cc-pVDZ systematically overestimates vib
...CONTENT_TRUNCATED...
}\sqrt{\frac{k}{\mu}}$$
L74: 
L75: where:
L76: - k = force constant (mass-independent)
L77: - μ = reduced mass = (m₁·m₂)/(m₁+m₂)
L78: 
L79: For the O-H → O-D substitution:

### E023 — Mode-character assignments across water isotopologues
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_freq
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set lim
...CONTENT_TRUNCATED...
_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E024 — Mode-resolved H2O-to-D2O frequency shifts
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_section_
...CONTENT_TRUNCATED...
RAW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations and h
...CONTENT_TRUNCATED...
D_opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E025 — Isotopologue frequency ratios and ratio conventions
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:8 ::
L2: Source: H2O_CCSD_opt/H2O_CCSD_opt.out
L3: Job: H2O_CCSD_opt; record: common_02d87965bc; normal termination: True
L4: Machine-extracted key facts: this_final_frequency_sectio
...CONTENT_TRUNCATED...
AW_L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:144 ::
L139: 
L140: ## Conclusions
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due
...CONTENT_TRUNCATED...
H2O_CCSD_opt/H2O_CCSD_opt.out` | Full ORCA output |
L159: | `H2O_CCSD_opt/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |

### E026 — Reduced-mass conventions and scaling factors
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L
...CONTENT_TRUNCATED...
4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations
...CONTENT_TRUNCATED...
H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E027 — Stretching-mode ratios and reduced-mass predictions
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUENCIES
L9
...CONTENT_TRUNCATED...
L4896:               = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limitations
...CONTENT_TRUNCATED...
/H2O_CCSD_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E028 — Bending-mode isotope shifts and scaling comparisons
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQUE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set limi
...CONTENT_TRUNCATED...
D_opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E029 — Isotope red-shifts and departures from simple mass scaling
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FREQ
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set li
...CONTENT_TRUNCATED...
opt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

### E030 — Isotope-aware frequency and shift provenance
- [structured] job=H2O_CCSD_opt normal=True H2O_CCSD_opt/H2O_CCSD_opt.out#vibrational_frequencies@L4802:11 ::
L5: RAW_L4799: 	<< Calculating gradient on displaced geometry  18 (of  18) >>
L6: RAW_L4800: 
L7: RAW_L4801: -----------------------
L8: RAW_L4802: VIBRATIONAL FRE
...CONTENT_TRUNCATED...
= E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc)
L103: RAW_L4897:     E(ZPE)  - the the zero temperature vibrational energy from the frequency calculation
- [derived] job= results/H2O_D2O_isotope_effect_report.md:146 ::
L141: 
L142: 1. **CCSD/cc-pVDZ provides reasonable accuracy** for water vibrational frequencies (mean error ~5%), with systematic overestimation due to basis set l
...CONTENT_TRUNCATED...
pt.hess` | H₂O Hessian file |
L160: | `H2O_CCSD_opt/D2O.hess` | D₂O Hessian (mass-modified) |
L161: | `H2O_CCSD_opt/H2O_CCSD_opt.xyz` | Optimized geometry |
L162: 

## Agent-delivered final report excerpt
No assistant report text was found.
