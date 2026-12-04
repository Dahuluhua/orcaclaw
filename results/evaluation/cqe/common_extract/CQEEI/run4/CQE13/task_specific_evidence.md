## generated/CQE13_NMR_workflow_completeness#nmr_workflow_completeness@L1

Exact machine inventory: CQE13 NMR workflow completeness
job | normal | method | properties | minfreq | input | output
fluorobenzene_nmr | True | ! RHF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | fluorobenzene_nmr/fluorobenzene_nmr.inp | fluorobenzene_nmr/fluorobenzene_nmr.out
fluorobenzene_opt | True | ! B3LYP def2-TZVP TightOpt TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | fluorobenzene_opt/fluorobenzene_optfreq.inp | fluorobenzene_opt/fluorobenzene_optfreq.out
pentafluorobenzene_nmr | True | ! RHF aug-cc-pVTZ TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | pentafluorobenzene_nmr/pentafluorobenzene_nmr.inp | pentafluorobenzene_nmr/pentafluorobenzene_nmr.out
pentafluorobenzene_opt | True | ! B3LYP def2-TZVP TightOpt TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | pentafluorobenzene_opt/pentafluorobenzene_optfreq.inp | pentafluorobenzene_opt/pentafluorobenzene_optfreq.out
computed_system_marker fluorobenzene = True
report_mentions_system fluorobenzene = False
computed_system_marker pentafluorobenzene = True
report_mentions_system pentafluorobenzene = False
computed_system_marker TMS = False
report_mentions_system TMS = False
computed_system_marker CFCl3 = False
report_mentions_system CFCl3 = False
report_mentions_delta_conversion = False
report_mentions_primary_literature = False
