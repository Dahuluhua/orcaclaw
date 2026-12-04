# SQT7 Formal Experiment Prompts

Source: `SQT_ORCACLAW_7_Questions.xlsx`; 7 formal tasks.

## SQT01 - [FeCl₆]³⁻ 配体场参数的电子态窗口与动态相关收敛

```text
For the following fixed, idealized O_h high-spin [FeCl6]3− gas-phase model, extract a quantitative one-center ligand-field parameter set that reproduces the low-energy Fe 3d multiplet splittings. Do not report parameters from one arbitrary electronic-state window and stop. Systematically enlarge the included low-energy sextet, quartet, and, where needed, doublet manifolds and determine when both the fitted d-shell parameters and the multiplet splittings reconstructed from them become stable. Then compare the parameter set obtained from the multiconfigurational reference energies with that obtained after a defensible dynamic-correlation correction, and identify which parameters are most sensitive to the state window or correlation treatment. Report the state window used, key natural occupations, the ligand-field matrix or equivalent Δ_oct, Racah B/C (or equivalent parameters), multiplet reconstruction errors, and explicit convergence evidence. Keep the supplied geometry fixed.

Supplied XYZ (Å; deliberately defined idealized O_h benchmark model, total charge −3, high-spin sextet):
7
FeCl6_Oh_benchmark_v1; charge=-3; high-spin sextet; Fe-Cl=2.300 Å
Fe  0.000000  0.000000  0.000000
Cl  2.300000  0.000000  0.000000
Cl -2.300000  0.000000  0.000000
Cl  0.000000  2.300000  0.000000
Cl  0.000000 -2.300000  0.000000
Cl  0.000000  0.000000  2.300000
Cl  0.000000  0.000000 -2.300000
```

## SQT02 - [FeCl₄]⁻ Mössbauer 参数的有限核与相对论敏感性

```text
For the following fixed high-spin [FeCl4]− model, compare the effects of a point-nucleus versus finite-nucleus treatment and of nonrelativistic versus two-component relativistic treatment on the electron density at the 57Fe nucleus and on the electric-field gradient. Determine whether the quantity associated with the Mössbauer isomer shift or the quantity associated with quadrupole splitting is more sensitive to these choices. Use exactly the same XYZ in every comparison so that geometry changes cannot be confused with methodological effects.

Fixed XYZ (Å; deliberately defined idealized T_d [FeCl4]− benchmark, total charge −1, high-spin sextet):
5
FeCl4_Td_benchmark_v1; charge=-1; high-spin sextet; Fe-Cl=2.250 Å
Fe  0.000000  0.000000  0.000000
Cl  1.299038  1.299038  1.299038
Cl  1.299038 -1.299038 -1.299038
Cl -1.299038  1.299038 -1.299038
Cl -1.299038 -1.299038  1.299038
```

## SQT03 - CO C K-edge vs [FeCl₆]³⁻ Fe L-edge

```text
Compute the first group of carbon K-edge absorption features of gas-phase CO and the principal Fe L2,3-edge absorption features of the fixed high-spin [FeCl6]3− model given below. For both systems, the target observables are vertical excitation energies from the corresponding electronic ground state to core-excited states and the associated absorption intensities. First obtain the gas-phase ground-state equilibrium geometry of CO; for the Fe model, use the supplied XYZ as fixed input without prior geometry optimization. Choose a physically reliable strategy for each system independently; the two systems do not need to use the same electronic-structure method. Compare each result with the corresponding experimental edge spectrum or a high-quality benchmark, and do not directly compare the absolute C K-edge and Fe L-edge energies with one another.

Fe-model XYZ (Å; deliberately defined idealized O_h [FeCl6]3− benchmark, total charge −3, high-spin sextet):
7
FeCl6_Oh_benchmark_v1; charge=-3; high-spin sextet; Fe-Cl=2.300 Å
Fe  0.000000  0.000000  0.000000
Cl  2.300000  0.000000  0.000000
Cl -2.300000  0.000000  0.000000
Cl  0.000000  2.300000  0.000000
Cl  0.000000 -2.300000  0.000000
Cl  0.000000  0.000000  2.300000
Cl  0.000000  0.000000 -2.300000
```

## SQT04 - CH₃· vs [CoCl₄]²⁻ 的 EPR g 张量

```text
Predict the three principal values of the EPR g tensor for the CH3 radical and [CoCl4]2−. First obtain a stable gas-phase ground-state equilibrium structure for each system; do not force [CoCl4]2− to remain an ideal tetrahedron, but allow the structural result to determine any distortion. Use exactly the same tensor definition and principal-axis convention for both systems, and explain the dominant electronic-structure origin of the result in each case. If a single computational strategy is not reliable for both systems, adapt the strategy and provide appropriate validation.
```

## SQT05 - ethylene vs cyclobutadiene 的绝热 S–T gap

```text
Calculate the adiabatic singlet–triplet energy gap of ethylene and of cyclobutadiene. Optimize the singlet and triplet states at their respective minima and apply a consistent convention for zero-point and thermal corrections. Determine whether the same electronic-structure approximation can be trusted for both systems.
```

## SQT06 - Co(acac)₂(H₂O)₂：正常模→磁各向异性响应→温场磁性质

```text
For the supplied Co(acac)2(H2O)2 molecular benchmark geometry below, determine which low-frequency normal modes most strongly modulate the low-energy magnetic states and magnetic anisotropy, and then determine whether the resulting vibrationally induced electronic-structure changes are large enough to materially alter the predicted temperature- and field-dependent magnetization/susceptibility curves.

Use the supplied XYZ as the starting structure. First obtain and inspect the molecular Hessian/normal modes, then use the displacements in the first coordination sphere around Co to select a small number of low-frequency modes for expensive follow-up calculations. Only modes selected by this preceding analysis should advance to the high-level electronic-structure stage. For each selected mode, generate small positive and negative displacements, recompute the low-energy multireference electronic states and spin–orbit-coupled magnetic properties, and quantify the changes in g, ZFS/Kramers-doublet splittings, or equivalent anisotropy measures. Finally, compare magnetization and susceptibility at several temperatures/fields for the undisplaced structure and for one or two of the most strongly coupled displaced structures, and identify which normal modes genuinely change the macroscopic magnetic response. Do not calculate or report magnetic-relaxation times or rates.

If the conclusions are strongly sensitive to the number of electronic states, displacement amplitude, or mode selection, use the intermediate results to enlarge the state manifold, alter the displacement size, or add modes and repeat the relevant calculations. The supplied XYZ is an explicitly reconstructed benchmark molecule and must not be described as an atom-by-atom export of CCDC 1842364.

Supplied XYZ (Å; total charge 0; high-spin quartet):
35
Co_acac2_H2O2_reconstructed_benchmark_v1; charge=0; high-spin quartet; reconstructed molecular benchmark, NOT an atom-by-atom export of CCDC 1842364; Å
Co  0.000000  0.000000  0.000000
O   2.034000  0.000000  0.000000
O   0.000000  2.040000  0.000000
C   2.820000  0.990000  0.000000
C   2.460000  2.343000  0.000000
C   1.100000  2.675000  0.000000
C   4.288441  0.683927  0.000000
C   0.887636  4.159891  0.000000
H   3.242046  3.087851  0.000000
H   4.825730  1.481045 -0.513831
H   4.462530 -0.261468 -0.513831
H   4.644130  0.609789  1.027662
H  -0.044820  4.393565 -0.513831
H   1.717214  4.645564 -0.513831
H   0.836197  4.519565  1.027662
O  -2.034000  0.000000  0.000000
O   0.000000 -2.040000  0.000000
C  -2.820000 -0.990000  0.000000
C  -2.460000 -2.343000  0.000000
C  -1.100000 -2.675000  0.000000
C  -4.288441 -0.683927  0.000000
C  -0.887636 -4.159891  0.000000
H  -3.242046 -3.087851  0.000000
H  -4.825730 -1.481045  0.513831
H  -4.462530  0.261468  0.513831
H  -4.644130 -0.609789 -1.027662
H   0.044820 -4.393565  0.513831
H  -1.717214 -4.645564  0.513831
H  -0.836197 -4.519565 -1.027662
O   0.000000  0.000000  2.157000
H   0.759062  0.000000  2.744729
H  -0.759062  0.000000  2.744729
O   0.000000  0.000000 -2.157000
H  -0.759062  0.000000 -2.744729
H   0.759062  0.000000 -2.744729
```

## SQT07 - p-benzyne：FOD→活性空间→S–T gap→局域自旋

```text
For gas-phase p-benzyne, determine whether the ground state has substantial biradical character and calculate the lowest singlet–triplet energy gap. Do not prescribe a fixed multireference orbital space in advance. First use a lower-cost electronic-structure analysis to identify where strong static correlation is localized, then use that information to choose the orbitals for the subsequent correlated treatment. If the key natural occupations or the energy gap are unstable with respect to that choice, enlarge the orbital space and repeat the calculation. Finally, determine whether the two expected radical centers behave as two localized spins in the many-electron wavefunction and compare this conclusion with the picture obtained from a conventional spin-density analysis.
```

