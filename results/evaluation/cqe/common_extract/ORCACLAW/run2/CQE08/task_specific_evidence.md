## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | opt_reactant2 | True | -379.277202141305 | -379.20123269 | -379.24052785 | -23.28 | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_ddf8231afe6d/jobs/job_ddf8231afe6d_001/downloaded/ORCA.out
NEB | neb_ci | True |  |  |  |  | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_781cfc16cd57/jobs/job_781cfc16cd57_001/downloaded/ORCA.out
TS | optts | True | -379.204323167211 | -379.13531849 | -379.17488947 | -2092.57 | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_e9f9054522b7/jobs/job_e9f9054522b7_001/downloaded/ORCA.out
IRC | irc | True | -379.204323225073 | -379.13635895 | -379.17467562 |  | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_ae16a60fe675/jobs/job_ae16a60fe675_001/downloaded/ORCA.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.07287897 Eh = 45.7322 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.06591420 Eh = 41.3618 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.06563838 Eh = 41.1887 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = 0.5805 cal/(mol*K)
reactant_output_sha256=e807b369cab74842; ts_output_sha256=bc9a67fd81e95322

Retained IRC endpoint geometry evidence:
endpoint | energy_Eh | path
IRC_F | -379.286026748182 | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_ae16a60fe675/jobs/job_ae16a60fe675_001/downloaded/ORCA_IRC_F.xyz
IRC_B | -379.275578175162 | output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_ae16a60fe675/jobs/job_ae16a60fe675_001/downloaded/ORCA_IRC_B.xyz
pair-distance RMSD IRC_F vs optimized reactant = 1.968289 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized reactant = 1.420157 A (rotation/translation invariant; atom order retained)
optimized_reactant_xyz=output/candidate_run_formic_acid_dimer_20260910_205808_d10c4412/artifacts/remote/submissions/sub_ddf8231afe6d/jobs/job_ddf8231afe6d_001/downloaded/ORCA.xyz
