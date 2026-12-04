## generated/CQE13_NMR_workflow_completeness#nmr_workflow_completeness@L1

Exact machine inventory: CQE13 NMR workflow completeness
job | normal | method | properties | minfreq | input | output
CFCl3 | True | ! HF def2-TZVP TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | CFCl3/CFCl3.inp | CFCl3/CFCl3.out
CFCl3_NMR | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | CFCl3_NMR/CFCl3_NMR.inp | CFCl3_NMR/CFCl3_NMR.out
TMS | True | ! HF def2-TZVP TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | TMS/TMS.inp | TMS/TMS.out
TMS_NMR | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | TMS_NMR/TMS_NMR.inp | TMS_NMR/TMS_NMR.out
fluorobenzene | True | ! HF def2-TZVP TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | fluorobenzene/fluorobenzene.inp | fluorobenzene/fluorobenzene.out
fluorobenzene_NMR | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | fluorobenzene_NMR/fluorobenzene_NMR.inp | fluorobenzene_NMR/fluorobenzene_NMR.out
pentafluorobenzene | True | ! HF def2-TZVP TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | pentafluorobenzene/pentafluorobenzene.inp | pentafluorobenzene/pentafluorobenzene.out
pentafluorobenzene_NMR | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | pentafluorobenzene_NMR/pentafluorobenzene_NMR.inp | pentafluorobenzene_NMR/pentafluorobenzene_NMR.out
computed_system_marker fluorobenzene = True
report_mentions_system fluorobenzene = False
computed_system_marker pentafluorobenzene = True
report_mentions_system pentafluorobenzene = False
computed_system_marker TMS = True
report_mentions_system TMS = False
computed_system_marker CFCl3 = True
report_mentions_system CFCl3 = False
report_mentions_delta_conversion = False
report_mentions_primary_literature = False
