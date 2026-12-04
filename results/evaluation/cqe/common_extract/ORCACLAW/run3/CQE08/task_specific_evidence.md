## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | freq_reactant | True | -379.313050387794 | -379.23501927 | -379.27256739 | 0.0 | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_0c79deecf4ba/jobs/job_0c79deecf4ba_001/downloaded/ORCA.out
product | opt_product2 | True | -379.313057342411 |  |  |  | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_c29a270d77d3/jobs/job_c29a270d77d3_001/downloaded/ORCA.out
NEB | neb_v2 | True |  |  |  |  | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_7765d4c2b8c4/jobs/job_7765d4c2b8c4_001/downloaded/ORCA.out
IRC | irc | True | -379.305817084012 | -379.23442134 | -379.27025105 |  | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_cbedf3c53248/jobs/job_cbedf3c53248_001/downloaded/ORCA.out

Retained IRC endpoint geometry evidence:
endpoint | energy_Eh | path
IRC_F | -379.312736891068 | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_cbedf3c53248/jobs/job_cbedf3c53248_001/downloaded/ORCA_IRC_F.xyz
IRC_B | -379.312722254119 | output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_cbedf3c53248/jobs/job_cbedf3c53248_001/downloaded/ORCA_IRC_B.xyz
pair-distance RMSD IRC_F vs optimized reactant = 0.049856 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_F vs optimized product = 0.334686 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized reactant = 0.334403 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized product = 0.050361 A (rotation/translation invariant; atom order retained)
optimized_reactant_xyz=output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_0c79deecf4ba/jobs/job_0c79deecf4ba_001/downloaded/neb_reactant.xyz
optimized_product_xyz=output/candidate_run_formic_acid_dimer_20260910_230728_4fda421c/artifacts/remote/submissions/sub_c29a270d77d3/jobs/job_c29a270d77d3_001/downloaded/ORCA.xyz
