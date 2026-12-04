## generated/CQE08_activation_IRC_from_raw_artifacts#activation_irc_reconstruction@L1

Exact machine reconstruction: CQE08 activation thermochemistry and IRC endpoints from retained primary artifacts
This section reports artifact-backed values only; it does not decide whether the requested NEB->OptTS provenance is scientifically sufficient.
Evidence-chain inventory: optimized endpoint jobs -> retained NEB job -> OptTS/frequency TS -> bidirectional IRC -> activation thermochemistry.
role | job | normal | E_Eh | H_Eh | G_Eh | minfreq_cm-1 | output
reactant | FAD_reactant_opt | True | -379.313064856491 | -379.23491774 | -379.27237957 | 0.0 | FAD_reactant_opt/FAD_reactant_opt.out
product | FAD_product_opt | True | -379.313049079337 | -379.23491377 | -379.27242337 | 0.0 | FAD_product_opt/FAD_product_opt.out
NEB | FAD_NEB | True |  |  |  |  | FAD_NEB/FAD_NEB.out
TS | FAD_OPTTS | True | -379.305833053928 | -379.23436911 | -379.26999909 | -1090.7 | FAD_OPTTS/FAD_OPTTS.out
IRC | FAD_IRC | True | -379.305833044397 |  |  |  | FAD_IRC/FAD_IRC.out

Activation quantities reconstructed from ORCA thermochemistry:
DeltaE_dagger = E(TS)-E(reactant) = 0.00723180 Eh = 4.5380 kcal/mol
DeltaH_dagger = H(TS)-H(reactant) = 0.00054863 Eh = 0.3443 kcal/mol
DeltaG_dagger = G(TS)-G(reactant) = 0.00238048 Eh = 1.4938 kcal/mol
Temperature = 298.15 K; DeltaS_dagger = (DeltaH-DeltaG)/T = -3.8555 cal/(mol*K)
reactant_output_sha256=e40ff216a87db731; ts_output_sha256=08c60c6316e7ee3d
