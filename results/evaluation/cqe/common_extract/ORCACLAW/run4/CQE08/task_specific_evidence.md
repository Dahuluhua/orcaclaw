## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | freq_reactant | True | -379.277205891026 | -379.20030951 | -379.24161995 | -25.87 | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_fe401d91cd42/jobs/job_fe401d91cd42_001/downloaded/ORCA.out
product | opt_product_r2 | True | -379.277198809110 |  |  |  | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_95f651ea4219/jobs/job_95f651ea4219_001/downloaded/ORCA.out
NEB | neb_ci | True |  |  |  |  | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_d743fc89f2ce/jobs/job_d743fc89f2ce_001/downloaded/ORCA.out
TS | optts_restart | True | -379.268998579222 | -379.19279260 | -379.23464645 | -664.9 | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_cacec9cd5da0/jobs/job_cacec9cd5da0_001/downloaded/ORCA.out
IRC | irc_from_ts | True | -379.268998570586 | -379.19376223 | -379.23385407 |  | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_c7980bf6d40f/jobs/job_c7980bf6d40f_001/downloaded/ORCA.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00820731 Eh = 5.1502 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00751691 Eh = 4.7169 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00697350 Eh = 4.3759 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = 1.1437 cal/(mol*K)
reactant_output_sha256=8e8bee66cb65cfaf; ts_output_sha256=d601f602785829c8

Retained IRC endpoint geometry evidence:
endpoint | energy_Eh | path
IRC_F | -379.290968859941 | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_c7980bf6d40f/jobs/job_c7980bf6d40f_001/downloaded/ORCA_IRC_F.xyz
IRC_B | -379.28236282756 | output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_c7980bf6d40f/jobs/job_c7980bf6d40f_001/downloaded/ORCA_IRC_B.xyz
pair-distance RMSD IRC_F vs optimized product = 1.020416 A (rotation/translation invariant; atom order retained)
pair-distance RMSD IRC_B vs optimized product = 1.066827 A (rotation/translation invariant; atom order retained)
optimized_product_xyz=output/candidate_run_formic_acid_dimer_20260912_145017_9f706091/artifacts/remote/submissions/sub_95f651ea4219/jobs/job_95f651ea4219_001/downloaded/ORCA.xyz
