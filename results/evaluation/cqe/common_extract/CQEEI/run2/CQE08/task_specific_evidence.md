## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | fad_reactant_opt | True | -379.313049546478 | -379.23491462 | -379.27239807 | 0.0 | fad_reactant_opt/fad_reactant_opt.out
product | fad_product_opt | True | -379.313063295239 | -379.23492677 | -379.27239811 | 0.0 | fad_product_opt/fad_product_opt.out
NEB | fad_neb_ts | True | -379.305818607755 |  |  |  | fad_neb_ts/fad_neb_ts.out
TS | fad_ts_optfreq | True | -379.305819952744 | -379.23437233 | -379.27003666 | -1091.19 | fad_ts_optfreq/fad_ts_optfreq.out
IRC | fad_irc | True | -379.305819946927 |  |  |  | fad_irc/fad_irc.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00722959 Eh = 4.5366 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00054229 Eh = 0.3403 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00236141 Eh = 1.4818 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8287 cal/(mol*K)
reactant_output_sha256=1f5f936cfcad0928; ts_output_sha256=c1539522b2454d9d
