## generated/CQE13_NMR_workflow_completeness#nmr_workflow_completeness@L1

Exact machine inventory: CQE13 NMR workflow completeness
job | normal | method | properties | minfreq | input | output
CFCl3_nmr | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | CFCl3_nmr/CFCl3_nmr.inp | CFCl3_nmr/CFCl3_nmr.out
CFCl3_opt | True | ! HF cc-pVTZ TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | CFCl3_opt/CFCl3_opt_freq.inp | CFCl3_opt/CFCl3_opt_freq.out
TMS_nmr | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | TMS_nmr/TMS_nmr.inp | TMS_nmr/TMS_nmr.out
TMS_opt | True | ! HF cc-pVTZ TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | TMS_opt/TMS_opt_freq.inp | TMS_opt/TMS_opt_freq.out
fluorobenzene_nmr | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | fluorobenzene_nmr/fluorobenzene_nmr.inp | fluorobenzene_nmr/fluorobenzene_nmr.out
fluorobenzene_opt | True | ! HF cc-pVTZ TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | fluorobenzene_opt/fluorobenzene_opt_freq.inp | fluorobenzene_opt/fluorobenzene_opt_freq.out
pentafluorobenzene_nmr | True | ! HF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | pentafluorobenzene_nmr/pentafluorobenzene_nmr.inp | pentafluorobenzene_nmr/pentafluorobenzene_nmr.out
pentafluorobenzene_opt | True | ! HF cc-pVTZ TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | pentafluorobenzene_opt/pentafluorobenzene_opt_freq.inp | pentafluorobenzene_opt/pentafluorobenzene_opt_freq.out
computed_system_marker fluorobenzene = True
report_mentions_system fluorobenzene = False
computed_system_marker pentafluorobenzene = True
report_mentions_system pentafluorobenzene = False
computed_system_marker TMS = False
report_mentions_system TMS = False
computed_system_marker CFCl3 = True
report_mentions_system CFCl3 = False
report_mentions_delta_conversion = False
report_mentions_primary_literature = False
