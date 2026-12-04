## generated/CQE10_isotope_Hessian_provenance#isotope_hessian_provenance@L1

Exact workflow inventory: CQE10 isotope/Hessian provenance
The inventory exposes retained inputs and Hessian artifacts only; it does not infer that mass substitution was scientifically correct.
hessian_artifact_count=18
HESSIAN benzyl-cation/benzyl_cation.hess
HESSIAN benzyl-cation/benzyl_cation_d5.hess
HESSIAN benzyl-cation/benzyl_cation_d5_freq.hess
HESSIAN benzyl-chloride/benzyl_chloride.hess
HESSIAN benzyl-chloride/benzyl_chloride_d5.hess
HESSIAN benzyl-chloride/benzyl_chloride_d5_freq.hess
HESSIAN p-Cl-benzyl-cation/p_Cl_benzyl_cation.hess
HESSIAN p-Cl-benzyl-cation/p_Cl_benzyl_cation_d4.hess
HESSIAN p-Cl-benzyl-cation/p_Cl_benzyl_cation_d4_freq.hess
HESSIAN p-Cl-benzyl-chloride/p_Cl_benzyl_chloride.hess
HESSIAN p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4.hess
HESSIAN p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_freq.hess
HESSIAN p-OMe-benzyl-cation/p_OMe_benzyl_cation.hess
HESSIAN p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4.hess
HESSIAN p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4_freq.hess
HESSIAN p-OMe-benzyl-chloride/p_OMe_benzyl_chloride.hess
HESSIAN p-OMe-benzyl-chloride/p_OMe_benzyl_chloride_d4.hess
HESSIAN p-OMe-benzyl-chloride/p_OMe_benzyl_chloride_d4_freq.hess
Relevant input lines:
benzyl-cation/benzyl_cation.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
benzyl-cation/benzyl_cation_d5_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [9, 10, 11, 12, 13] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
benzyl-cation/benzyl_cation_d5_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads benzyl_cation_d5.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "benzyl_cation_d5.hess" ; %freq
benzyl-chloride/benzyl_chloride.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
benzyl-chloride/benzyl_chloride_d5_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [10, 11, 12, 13, 14] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
benzyl-chloride/benzyl_chloride_d5_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads benzyl_chloride_d5.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "benzyl_chloride_d5.hess" ; %freq
p-Cl-benzyl-cation/p_Cl_benzyl_cation.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
p-Cl-benzyl-cation/p_Cl_benzyl_cation_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [10, 11, 12, 13] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
p-Cl-benzyl-cation/p_Cl_benzyl_cation_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads p_Cl_benzyl_cation_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_Cl_benzyl_cation_d4.hess" ; %freq
p-Cl-benzyl-chloride/p_Cl_benzyl_chloride.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [11, 12, 13, 14] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
p-Cl-benzyl-chloride/p_Cl_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads p_Cl_benzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_Cl_benzyl_chloride_d4.hess" ; %freq
p-OMe-benzyl-cation/p_OMe_benzyl_cation.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [12, 13, 16, 17] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
p-OMe-benzyl-cation/p_OMe_benzyl_cation_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads p_OMe_benzyl_cation_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_cation_d4.hess" ; %freq
p-OMe-benzyl-chloride/p_OMe_benzyl_chloride.inp :: ! HF 6-31G(d) OPT FREQ SMD(water)
p-OMe-benzyl-chloride/p_OMe_benzyl_chloride_d4_freq.inp :: # Single-point frequency calculation with deuterium masses on ring H ; # Ring H atoms [13, 14, 17, 18] set to D mass (2.01410 amu) ; ! HF 6-31G(d) SMD(water) FREQ ; %freq
p-OMe-benzyl-chloride/p_OMe_benzyl_chloride_d4_thermo.inp :: # Thermochemistry for deuterated species ; # Single-point HF/6-31G(d) + SMD(water) with thermochemistry from existing Hessian ; # Reads p_OMe_benzyl_chloride_d4.hess which contains deuterium masses (2.01410 amu) for ring H ; ! HF 6-31G(d) SMD(water) PRINTTHERMOCHEM ; InHessName "p_OMe_benzyl_chloride_d4.hess" ; %freq
