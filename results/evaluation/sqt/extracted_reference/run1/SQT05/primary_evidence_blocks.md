## Four-state common ZPE/thermal-correction table

job=ethylene/cyclobutadiene singlet+triplet OptFreq jobs; record=four NORMAL records; source=four direct ORCA outputs; exact paths listed per row:1; status=NORMAL

```text
mechanical_check=four NORMAL Opt+Freq outputs used to expose a common thermochemistry convention for both molecules and both spin states
distinct_method_lines=1; methods=! B3LYP def2-TZVP def2/J RIJCOSX TightOpt Freq
job/record | charge/mult | imag_freq(<-20 cm^-1) | E_elec(Eh) | ZPE(Eh) | H_298(Eh) | G_298(Eh) | direct source
ethylene_singlet_optfreq/ORCA_e362b676a7 | 0/1 | 0 | -78.565718869423 | 0.05090596 | -78.51082983 | -78.53567819 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_001/downloaded/ORCA.out
ethylene_triplet_twisted_optfreq/ORCA_ab87499bdb | 0/3 | 0 | -78.463304298411 | 0.04542590 | -78.41330924 | -78.44017458 | artifacts/remote/submissions/sub_11b8dad9ba41/jobs/job_11b8dad9ba41_001/downloaded/ORCA.out
cyclobutadiene_singlet_optfreq/ORCA_37540dde45 | 0/1 | 0 | -154.635354114777 | 0.06092324 | -154.56969942 | -154.59842083 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_003/downloaded/ORCA.out
cyclobutadiene_triplet_optfreq/ORCA_e1a9131eb9 | 0/3 | 0 | -154.626186122583 | 0.05948978 | -154.56180180 | -154.59112229 | artifacts/remote/submissions/sub_33815b2a37ec/jobs/job_33815b2a37ec_004/downloaded/ORCA.out
All values are mechanically parsed from the four successful ORCA frequency outputs; no missing thermochemical value was inferred.
```
