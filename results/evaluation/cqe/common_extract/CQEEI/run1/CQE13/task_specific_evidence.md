## generated/CQE13_NMR_workflow_completeness#nmr_workflow_completeness@L1

Exact machine inventory: CQE13 NMR workflow completeness
job | normal | method | properties | minfreq | input | output
CFCl3_NMR | True | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | CFCl3_NMR/CFCl3_NMR.inp | CFCl3_NMR/CFCl3_NMR.out
CFCl3_opt | True | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | CFCl3_opt/CFCl3_opt.inp | CFCl3_opt/CFCl3_opt.out
TMS_NMR | True | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | TMS_NMR/TMS_NMR.inp | TMS_NMR/TMS_NMR.out
TMS_opt | True | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | TMS_opt/TMS_opt.inp | TMS_opt/TMS_opt.out
fluorobenzene_NMR | True | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | fluorobenzene_NMR/fluorobenzene_NMR.inp | fluorobenzene_NMR/fluorobenzene_NMR.out
fluorobenzene_opt | True | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | fluorobenzene_opt/fluorobenzene_opt.inp | fluorobenzene_opt/fluorobenzene_opt.out
pentafluorobenzene_NMR | True | ! RHF aug-cc-pVTZ RIJCOSX TightSCF NMR | DIPOLE;NMR_SHIELDING;POPULATIONS |  | pentafluorobenzene_NMR/pentafluorobenzene_NMR.inp | pentafluorobenzene_NMR/pentafluorobenzene_NMR.out
pentafluorobenzene_opt | True | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF Opt Freq | DIPOLE;POPULATIONS;THERMOCHEMISTRY | 0.0 | pentafluorobenzene_opt/pentafluorobenzene_opt.inp | pentafluorobenzene_opt/pentafluorobenzene_opt.out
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
