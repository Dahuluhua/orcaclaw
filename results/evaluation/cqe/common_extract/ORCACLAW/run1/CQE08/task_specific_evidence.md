## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | reactant_opt | True | -379.313068801213 | -379.23492323 | -379.27303746 | 0.0 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.out
product | product_opt | True | -379.313054113776 |  |  |  | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/ORCA.out
NEB | neb_ci | True |  |  |  |  | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5eb214adca38/jobs/job_5eb214adca38_001/downloaded/ORCA.out
TS | ts_optts | True | -379.305844841373 | -379.23438383 | -379.27002278 | -1090.59 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_5e8c1741ae2a/jobs/job_5e8c1741ae2a_001/downloaded/ORCA.out
IRC | irc | True | -379.305844832185 | -379.23439789 | -379.27037035 |  | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00722396 Eh = 4.5331 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00053940 Eh = 0.3385 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00301468 Eh = 1.8917 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -5.2097 cal/(mol*K)
reactant_output_sha256=0757cb6e4e474caf; ts_output_sha256=78d041e7e7901c9b

Retained IRC endpoint geometry evidence:
endpoint | energy_Eh | path
IRC_F | -379.312818453019 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA_IRC_F.xyz
IRC_B | -379.312774664459 | output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_a341a911eb7f/jobs/job_a341a911eb7f_001/downloaded/ORCA_IRC_B.xyz
pair-distance RMSD IRC_F vs optimized reactant = 0.044875 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_F vs optimized product = 0.044439 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized reactant = 0.339378 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized product = 0.339054 A (rotation/translation invariant; atom order retained)
optimized_reactant_xyz=output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_b9353505fd21/jobs/job_b9353505fd21_001/downloaded/ORCA.xyz
optimized_product_xyz=output/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/remote/submissions/sub_ca1d710b92e6/jobs/job_ca1d710b92e6_001/downloaded/ORCA.xyz
