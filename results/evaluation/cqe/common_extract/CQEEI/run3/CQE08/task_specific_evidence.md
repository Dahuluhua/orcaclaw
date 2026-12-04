## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | FAD_reactant_opt | True | -379.313048452905 | -379.23491292 | -379.27239793 | 0.0 | FAD_reactant_opt/FAD_reactant_opt.out
product | FAD_product_opt | True | -379.313061157128 | -379.23492472 | -379.27239783 | 0.0 | FAD_product_opt/FAD_product_opt.out
NEB | FAD_NEB | True |  |  |  |  | FAD_NEB/FAD_NEB.out
TS | FAD_TS_opt | True | -379.305819657870 | -379.23437192 | -379.27003578 | -1091.13 | FAD_TS_opt/FAD_TS_opt.out
IRC | FAD_IRC | True | -379.305819642182 |  |  |  | FAD_IRC/FAD_IRC.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00722880 Eh = 4.5361 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00054100 Eh = 0.3395 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00236215 Eh = 1.4823 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8329 cal/(mol*K)
reactant_output_sha256=ec0c11702f17812e; ts_output_sha256=fa3fb8eaea01840e
