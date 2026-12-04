## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | FAD_reactant_opt | True | -379.313052196676 | -379.23492786 | -379.27241525 | 0.0 | FAD_reactant_opt/FAD_reactant_opt.out
product | FAD_product_opt | True | -379.313064096283 |  |  |  | FAD_product_opt/FAD_product_opt.out
NEB | FAD_NEB | True | -379.305825040719 |  |  |  | FAD_NEB/FAD_NEB.out
TS | FAD_TS_opt | True | -379.305825365587 | -379.23437149 | -379.27003238 | -1091.59 | FAD_TS_opt/FAD_TS_opt.out
IRC | FAD_IRC | True | -379.305825375902 |  |  |  | FAD_IRC/FAD_IRC.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00722683 Eh = 4.5349 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00055637 Eh = 0.3491 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00238287 Eh = 1.4953 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8442 cal/(mol*K)
reactant_output_sha256=128d75c9b3eb97aa; ts_output_sha256=7b01f09871259d42
