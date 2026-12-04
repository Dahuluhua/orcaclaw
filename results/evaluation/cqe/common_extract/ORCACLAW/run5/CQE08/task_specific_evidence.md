## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | reactant_numfreq | True | -379.313053425809 | -379.23500446 | -379.27335645 | 0.0 | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_19d3df80d0ae/jobs/job_19d3df80d0ae_002/downloaded/ORCA.out
product | product_opt | True | -379.313055705758 |  |  |  | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_62c538ce9e3c/jobs/job_62c538ce9e3c_002/downloaded/ORCA.out
NEB | neb_ci | True |  |  |  |  | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_2432686ed833/jobs/job_2432686ed833_001/downloaded/ORCA.out
TS | optts | True | -379.305827298078 | -379.23436200 | -379.27065866 |  | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_339352e4ab39/jobs/job_339352e4ab39_001/downloaded/ORCA.out
IRC | irc | True | -379.305827300482 |  |  |  | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_4ace63b439b0/jobs/job_4ace63b439b0_001/downloaded/ORCA.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00722613 Eh = 4.5345 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00064246 Eh = 0.4031 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00269779 Eh = 1.6929 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -4.3258 cal/(mol*K)
reactant_output_sha256=a59e2afb3a4aed14; ts_output_sha256=47790e16bddbc4f2

Retained IRC endpoint geometry evidence:
endpoint | energy_Eh | path
IRC_F | -379.312105927469 | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_098efb592ea6/jobs/job_098efb592ea6_001/downloaded/ORCA_IRC_F.xyz
IRC_B | -379.312616888842 | output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_098efb592ea6/jobs/job_098efb592ea6_001/downloaded/ORCA_IRC_B.xyz
pair-distance RMSD IRC_F vs optimized product = 0.084861 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized product = 0.331367 A (rotation/translation invariant; atom order retained)
optimized_product_xyz=output/candidate_run_formic_acid_dimer_20260911_032524_4042b9df/artifacts/remote/submissions/sub_62c538ce9e3c/jobs/job_62c538ce9e3c_002/downloaded/ORCA.xyz
