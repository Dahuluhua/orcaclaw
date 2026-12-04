# UQE Baseline Prompts

Source: Supplemental note 1 Benchmark Studies.pdf

## UQE01 - Organic Compounds

Dataset folder: `Organic`  
Supplement section: `B.2.1 Level 1`

```text
B.2.1 Level 1
Query: Perform in parallel geometry optimization of the [compounds below] using ORCA with the
Hartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been
successfully completed, please generate individual reports for each of the molecules listed below, one at
a time. Each report should include the final Cartesian coordinates (in Å), total energy (in Hartrees),
point group symmetry, dipole moment (in Debye), molecular orbital analysis (including an MO energy
table and the HOMO–LUMO gap), atomic charge analysis (Mulliken, Löwdin, and Hirshfeld), and an
image of the optimized structure.
Organic Compounds:
1. caffeine (SMILES: CN1C=NC2=C1C(=O)N(C(=O)N2C)C)
2. theobromine (SMILES: CN1C=NC2=C1C(=O)NC(=O)N2C)
3. acetylsalicylic_acid (SMILES: CC(=O)OC1=CC=CC=C1C(=O)O)
```

## UQE02 - Organic Compounds

Dataset folder: `Organic`  
Supplement section: `B.2.2 Level 2`

```text
B.2.2 Level 2
Query: Perform in parallel geometry optimization using the xyz files listed below using ORCA with the
Hartree-Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been
successfully completed, please generate individual reports for each of the molecules listed below, one at
a time. Each report should include the final Cartesian coordinates (in Å), total energy (in Hartrees),
point group symmetry, dipole moment (in Debye), molecular orbital analysis (including an MO energy
table and the HOMO–LUMO gap), atomic charge analysis (Mulliken, Löwdin, and Hirshfeld), and an
image of the optimized structure.
Organic Compounds:
1. caffeine (charge = 0; multiplicity = 1)
2. theobromine (charge = 0; multiplicity = 1)
3. aspirin (charge = 0; multiplicity = 1)
4. methyl_salicylate (charge = 0; multiplicity = 1)
5. acetaminophen (charge = 0; multiplicity = 1)
6. triazaadamantane (charge = 0; multiplicity = 1)
7. limonene (charge = 0; multiplicity = 1)
8. D-glucose_pubchem (charge = 0; multiplicity = 1)
9. creatinine_amine_tautomer (charge = 0; multiplicity = 1)
10. creatinine_imine_tautomer (charge = 0; multiplicity = 1)
11. L-phenylalanine_zwitterion (charge = 0; multiplicity = 1)
12. 2-chloronitrobenzene (charge = 0; multiplicity = 1)
13. cis-1_2-cyclohexanediol (charge = 0; multiplicity = 1)
14. L-histidine_non_zwitterion (charge = 0; multiplicity = 1)
15. 2_2-biphenol (charge = 0; multiplicity = 1)
16. S-2-ethyl-2-fluoropentan-1-ol (charge = 0; multiplicity = 1)
17. R-3-hydroxycyclopentan-1-one (charge = 0; multiplicity = 1)
18. 3-methylbutanoate_anion (charge = -1; multiplicity = 1)
19. diisopropylamide_anion (charge = -1; multiplicity = 1)
20. diisopropylammonium_cation (charge = +1; multiplicity = 1)
If the referenced XYZ files are unavailable, generate them yourself and proceed without asking for confirmation.
```

## UQE03 - Inorganic Compounds

Dataset folder: `Inorganic`  
Supplement section: `B.3.1 Level 1`

```text
B.3.1 Level 1
Query: Plan and act directly. Do not ask for my confirmation this time. Complete the following request:
Perform in parallel geometry optimization of the [compounds below] using ORCA with the Hartree-Fock
(HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully
completed, please generate individual reports for each of the molecules listed below, one at a time. Each
report should include the final Cartesian coordinates (in Å), total energy (in Hartrees), point group
symmetry, dipole moment (in Debye), molecular orbital analysis (including an MO energy table and the
HOMO–LUMO gap), atomic charge analysis (Mulliken, Löwdin, and Hirshfeld), and an image of the
optimized structure.
Inorganic Compounds:
1. Chromium(0)hexacarbonyl(lowspin)—SMILES:[Cr](=C=O)(=C=O)(=C=O)(=C=O)(=C=O)(=C=O)
2. Chlorine trifluoride — SMILES: FCl(F)F
3. Fluorophosphoric acid (singly deprotonated form) — SMILES: [O-]P(F)(O)=O
```

## UQE04 - Inorganic Compounds

Dataset folder: `Inorganic`  
Supplement section: `B.3.2 Level 2`

```text
B.3.2 Level 2
Query: Plan and act directly. Do not ask my confirmation this time. Complete the following request:
Perform in parallel geometry optimization using the xyz files listed below using ORCA with the Hartree-
Fock (HF) method and def2-SVP basis set in the gas phase. Once the calculations have been successfully
completed, please generate individual reports for each of the molecules listed below, one at a time. Each
report should include the final Cartesian coordinates (in Å), total energy (in Hartrees), point group
symmetry, dipole moment (in Debye), molecular orbital analysis (including an MO energy table and the
HOMO–LUMO gap), atomic charge analysis (Mulliken, Löwdin, and Hirshfeld), and an image of the
optimized structure.
List of Inorganic Compounds:
1. chromium_hexacarbonyl_ (charge = 0; multiplicity = 1)
2. chlorine_trifluoride (charge = 0; multiplicity = 1)
3. fluorophosphoric_acid_singly_deprotonated_form (charge = -1; multiplicity = 1)
4. trifluoromethane_sulfonate (charge = -1; multiplicity = 1)
5. cyclohexyldimethylphosphine (charge = 0; multiplicity = 1)
6. t-butylisothiocyanate (charge = 0; multiplicity = 1)
7. chromic_acid (charge = 0; multiplicity = 1)
8. permanganic_acid (charge = 0; multiplicity = 1)
9. perchlorate (charge = -1; multiplicity = 1)
10. hexafluorophosphate (charge = -1; multiplicity = 1)
11. tetrafluoroborate (charge = -1; multiplicity = 1)
12. dicyanoaurate (charge = -1; multiplicity = 1)
13. nitrogen_trifluoride (charge = 0; multiplicity = 1)
14. sulfur_hexafluoride (charge = 0; multiplicity = 1)
15. sulfur_tetrafluoride (charge = 0; multiplicity = 1)
16. xenon_tetrafluoride (charge = 0; multiplicity = 1)
If the referenced XYZ files are unavailable, generate them yourself and proceed without asking for confirmation.
```

## UQE05 - Relative Stability of Carbocations

Dataset folder: `carbocations`  
Supplement section: `B.4.1 Level 1`

```text
B.4.1 Level 1
Query: A carbocation formation reaction is given by R-H -> R+ + H-. Your task is to calculate
the carbocation formation enthalpies and Gibbs free energies for R-H = methane, ethane, propane, 2-
methylpropane, toluene, benzene, dimethylether, trimethylamine, andpropene. Intheworkingdirectory
are the initial geometries (in xyz file format) for the relevant molecules and carbocations, as well as for
the hydride. Please optimize these structures (except the hydride) using DFT with the B3LYP functional
and 6-31G* basis set, and from the outputs, extract the relevant information to calculate the carbocation
formation enthalpies and Gibbs free energies of each R-H. Report the results (in kcal/mol) in a table
and save it to a text file. For charge and multiplicity, for molecules charge 0, multiplicity 1; carbocations
charge 1, multiplicity 1; hydride charge -1, multiplicity 1.

Initial geometries from working directory:

neutral molecule methane: neutral_molecules/input_ch4.xyz
5

C        -4.36150        0.19650       -0.00000
H        -3.26930        0.19650        0.00000
H        -4.72556       -0.11685       -0.98090
H        -4.72556        1.20266        0.21908
H        -4.72556       -0.49631        0.76182

neutral molecule ethane: neutral_molecules/input_C2H6.xyz
8

C         1.29907        3.32364       -0.03653
C         1.23585        1.81665        0.06974
H         0.33570        3.76851        0.22999
H         1.54774        3.62685       -1.05793
H         2.06197        3.72482        0.63730
H         0.47294        1.41547       -0.60409
H         0.98718        1.51344        1.09113
H         2.19921        1.37178       -0.19678

neutral molecule propane: neutral_molecules/input_C3H8.xyz
11

C         1.55304        3.00495       -0.01006
C         1.17450        1.55861        0.26049
H         0.65727        3.63339       -0.03375
H         2.06269        3.10326       -0.97389
H         2.21734        3.38941        0.77053
C         2.39756        0.65855        0.30912
H         0.49366        1.20713       -0.52270
H         0.63647        1.49438        1.21273
H         2.94000        0.68179       -0.64145
H         2.09948       -0.37617        0.50511
H         3.08306        0.97087        1.10348

neutral molecule 2-methylpropane: neutral_molecules/input_2-methylpropane.xyz
14

C         1.24149        2.93980        0.10278
C         0.88501        1.52527        0.55441
H         0.42959        3.63799        0.33193
H         1.42709        2.97860       -0.97620
H         2.14256        3.29487        0.61391
C         2.02676        0.55953        0.24525
H         2.22741        0.51095       -0.83059
H         1.78522       -0.45129        0.59045
H         2.94779        0.87333        0.74770
C        -0.40825        1.05915       -0.11041
H         0.72879        1.53838        1.64017
H        -0.31330        1.04581       -1.20163
H        -1.23906        1.72379        0.14905
H        -0.67308        0.04894        0.21911

neutral molecule toluene: neutral_molecules/input_toulene.xyz
15

C        -2.51970       -6.67210        5.28800
C        -1.15959       -6.39080        5.46784
C        -0.57840       -5.34666        4.73794
C        -3.27921       -5.93780        4.37557
C        -2.68824       -4.91016        3.64287
C        -1.33891       -4.61330        3.82541
H        -2.99544       -7.46663        5.85832
H        -4.33281       -6.16616        4.23887
H         0.47154       -5.09847        4.87469
H        -3.27987       -4.33828        2.93318
H        -0.87842       -3.80819        3.25902
C        -0.35518       -7.15999        6.47318
H        -0.65438       -8.21335        6.48377
H         0.71243       -7.12803        6.23159
H        -0.50175       -6.73765        7.47203

neutral molecule benzene: neutral_molecules/input_benzene.xyz
12

C        -2.42001       -6.69137        5.29400
C        -1.05911       -6.40118        5.39035
C        -0.50912       -5.37380        4.62383
C        -3.23091       -5.95419        4.43113
C        -2.68092       -4.92681        3.66461
C        -1.32002       -4.63662        3.76097
H        -2.84852       -7.49181        5.89120
H        -4.29121       -6.18028        4.35606
H         0.55118       -5.14771        4.69890
H        -3.31270       -4.35246        2.99234
H        -0.89151       -3.83618        3.16376
H        -0.42733       -6.97553        6.06262

neutral molecule dimethylether: neutral_molecules/input_et2o.xyz
9

C        -4.11834       -7.23243        7.62614
O        -2.71054       -7.25829        7.81860
H        -4.36191       -7.17885        6.56051
H        -4.55825       -6.38215        8.15639
H        -4.53936       -8.15449        8.03538
C        -2.08354       -6.12070        7.24209
H        -2.20906       -6.12842        6.15497
H        -2.49526       -5.19786        7.66238
H        -1.01533       -6.16301        7.47026

neutral molecule trimethylamine: neutral_molecules/input_et3n.xyz
13

C        -4.20439       -0.90767        1.91307
N        -2.76055       -0.76647        2.09778
H        -4.63465        0.02098        1.52173
H        -4.69759       -1.10188        2.87208
H        -4.45706       -1.72198        1.22416
C        -2.11090       -0.45251        0.82573
H        -2.25464       -1.24295        0.08002
H        -1.03458       -0.30579        0.96949
H        -2.50285        0.48458        0.41474
C        -2.19690       -1.98781        2.67170
H        -2.34451       -2.85825        2.02202
H        -2.65379       -2.20213        3.64431
H        -1.12228       -1.86869        2.84963

neutral molecule propene: neutral_molecules/input_propene.xyz
9

C        -4.23326       -5.93924        7.45162
C        -2.74664       -6.05538        7.37104
H        -4.68928       -6.93049        7.36790
H        -4.64225       -5.30889        6.65566
C        -1.98846       -5.39649        6.48572
H        -2.26893       -6.72321        8.08433
H        -2.42053       -4.71765        5.75720
H        -0.91027       -5.52283        6.47561
H        -4.52216       -5.50752        8.41465

carbocation methyl: carbocations/input_ch3+.xyz
4
Coordinates from ORCA-job CH4_opt E -40.481752888099
  C          -4.36149707159871      0.19649746004836     -0.00000745521313
  H          -3.26786202465744      0.19649664779290      0.00001231354323
  H          -4.72604854220478     -0.11725498300987     -0.98219280213890
  H          -4.72604187822852      1.20398449961874      0.21936170165006
  

carbocation ethyl: carbocations/input_C2H5+.xyz
7

C         1.29907        3.32364       -0.03653
C         1.23585        1.81665        0.06974
H         0.33570        3.76851        0.22999
H         1.54774        3.62685       -1.05793
H         2.06197        3.72482        0.63730
H         0.47294        1.41547       -0.60409
H         0.98718        1.51344        1.09113

carbocation propyl: carbocations/input_C3H7+.xyz
10

C         1.55304        3.00495       -0.01006
C         1.17450        1.55861        0.26049
H         0.65727        3.63339       -0.03375
H         2.06269        3.10326       -0.97389
H         2.21734        3.38941        0.77053
C         2.39756        0.65855        0.30912
H         0.63647        1.49438        1.21273
H         2.94000        0.68179       -0.64145
H         2.09948       -0.37617        0.50511
H         3.08306        0.97087        1.10348

carbocation 2-methylpropyl: carbocations/input_2-methylpropyl+.xyz
13

C         1.24149        2.93980        0.10278
C         0.88501        1.52527        0.55441
H         0.42959        3.63799        0.33193
H         1.42709        2.97860       -0.97620
H         2.14256        3.29487        0.61391
C         2.02676        0.55953        0.24525
H         2.22741        0.51095       -0.83059
H         1.78522       -0.45129        0.59045
H         2.94779        0.87333        0.74770
C        -0.40825        1.05915       -0.11041
H        -0.31330        1.04581       -1.20163
H        -1.23906        1.72379        0.14905
H        -0.67308        0.04894        0.21911

carbocation benzyl/toluene-derived: carbocations/input_toulene+.xyz
14

C        -2.53860       -6.63680        5.25550
C        -1.18840       -6.32970        5.45050
C        -0.60460       -5.30600        4.69830
C        -3.29570       -5.92770        4.31970
C        -2.70710       -4.90910        3.57290
C        -1.36150       -4.59810        3.76150
H        -3.01430       -7.42780        5.82980
H        -4.34500       -6.17140        4.17500
H         0.44380       -5.05050        4.83180
H        -3.29600       -4.35790        2.84450
H        -0.90010       -3.80480        3.17970
C        -0.40000       -7.06730        6.42560
H        -0.83810       -7.89900        6.96250
H         0.62780       -6.78720        6.61820

carbocation phenyl/benzene-derived: carbocations/input_benzene+.xyz
11

C        -2.40920       -6.67950        5.28630
C        -1.04940       -6.38200        5.37590
C        -0.50850       -5.35280        4.60540
C        -3.22810       -5.94790        4.42630
C        -2.68710       -4.91860        3.65580
C        -1.32730       -4.62110        3.74530
H        -2.83070       -7.48140        5.88660
H        -4.28750       -6.17970        4.35650
H         0.55090       -5.12100        4.67520
H        -3.32510       -4.34860        2.98570
H        -0.90590       -3.81920        3.14500

carbocation dimethylether-derived: carbocations/input_et2o+.xyz
8

C        -4.12050       -7.20750        7.66810
O        -2.70630       -7.26540        7.79440
H        -4.42360       -6.88480        6.66590
H        -4.52800       -6.52350        8.41850
H        -4.52330       -8.20630        7.85050
C        -2.06830       -6.19860        7.10670
H        -2.14470       -6.36020        6.02670
H        -2.51140       -5.23370        7.37470

carbocation trimethylamine-derived: carbocations/input_et3n+.xyz
12

C        -4.16710       -0.91670        1.93240
N        -2.72110       -0.77040        2.09560
H        -4.60730        0.01310        1.55540
H        -4.64470       -1.12140        2.89720
H        -4.42670       -1.72650        1.24060
C        -2.09210       -0.45210        0.81430
H        -2.24270       -1.24270        0.07020
H        -1.01450       -0.29990        0.94230
H        -2.49480        0.48330        0.41010
C        -2.14460       -1.99030        2.65940
H        -2.31180       -2.86340        2.01810
H        -2.57600       -2.19860        3.64500

carbocation propene-derived: carbocations/input_propene+.xyz
8

C        -4.08550       -5.91060        7.43950
C        -2.67810       -6.12550        7.27260
H        -4.65200       -6.57430        8.08210
H        -4.59890       -5.11480        6.91320
C        -1.92210       -5.38710        6.45460
H        -2.22850       -6.93360        7.84540
H        -2.33330       -4.57430        5.86430
H        -0.85940       -5.58580        6.35680

hydride: hydride/input_h-.xyz
1

H        -4.72556       -0.49631        0.76182
```

## UQE06 - Relative Stability of Carbocations

Dataset folder: `carbocations`  
Supplement section: `B.4.2 Level 2`

```text
B.4.2 Level 2
Query: A carbocation formation reaction is given by R-H -> R+ + H-. Your task is to calculate
the carbocation formation enthalpies and Gibbs free energies for R-H = methane, ethane, propane, 2-
methylpropane, toluene, benzene, dimethyl ether, trimethylamine, and propene. The SMILES of each
R-H are as follows: C, CC, CCC, CC(C)C, Cc1ccccc1, c1ccccc1, COC, CN(C)C, C=CC. The SMILES
of each R+ is given by [CH3+], [CH3+]C, C[CH+]C, C[C+](C)C, c1c(cccc1)[CH2+], c1[c+]cccc1,
CO[CH2+], CN(C)[CH2+], [CH2+]C=C. Please use the SMILES strings in the table to generate the
appropriate geometries, optimize them using DFT with the B3LYP functional and 6-31G* basis set, and
from the outputs, extract the relevant information to calculate the carbocation formation enthalpies and
Gibbs free energies of each R-H. Report the results (in kcal/mol) in a table and save it to a text file.
```

## UQE07 - Ring Strain Energies

Dataset folder: `RingStrain`  
Supplement section: `B.5.1 Level 1`

```text
B.5.1 Level 1
Query: Compute the values of∆H and ∆G for the following reactions:
cyclo(CnH2n) → cyclo(Cn−1H2n−3)-CH 3
Perform these calculations using B3LYP/6-31G(d) for values ofn from 4 to 8 and use them to approxi-
mate the relative ring strain energies of cycloalkanes of size 3 to 8.
Hint: The first reaction (n = 4) is cyclobutane (SMILES string C1CCC1) converting into methylcy-
clopropane (SMILES string CC1CC1). Each structure needs to be optimized and frequencies must be
calculated to get the enthalpy and Gibbs free energies. You will need to pick a reference point to use
as the “zero ring strain” point and compare the others relative to that. Report a table of ring size vs.
ring strain enthalpy and free energy. To calculate the ring strain energy, start by assuming cyclooctane
(n = 8) is the reference point, and that its ring strain is zero. Then, the ring strain of cycloheptane
(n = 7) is determined by the enthalpy or Gibbs free energy of the reaction cyclooctane→ methylcyclo-
heptane (n = 8 to n = 7), and the ring strain energy of cyclooctane (n = 8). Obtain this for n = 8 to
n = 3. Finally, use cyclohexane (n = 6) as the reference point of zero ring strain.
```

## UQE08 - Ring Strain Energies

Dataset folder: `RingStrain`  
Supplement section: `B.5.2 Level 2`

```text
B.5.2 Level 2
Query: Compute the values of∆H and ∆G for the following reactions:
cyclo(CnH2n) → cyclo(Cn−1H2n−3)-CH 3
Perform these calculations using B3LYP/6-31G(d) for values ofn from 4 to 8 and use them to approxi-
mate the relative ring strain energies of cycloalkanes of size 3 to 8.
Hint: You will need to pick a reference point to use as the “zero ring strain” point and compare the
others relative to that. Report a table of ring size vs. ring strain enthalpy and free energy. The ring
strain of cyclo(CnH2n) is determined by the reaction energy of
cyclo(CnH2n) → cyclo(Cn−1H2n−3)-CH 3
and the ring strain energy of cyclo(CnH2n).
```

## UQE09 - pKa of Common Acids

Dataset folder: `PKA`  
Supplement section: `B.6.1 Level 1`

```text
B.6.1 Level 1
Query: Plan and act directly. Do not ask for my confirmation this time. Complete the following request:
Calculate the pKa of acetic acid in water using two calculations at the B3LYP/6-31G* level of theory
with the CPCM implicit solvation model.
```

## UQE10 - pKa of Common Acids

Dataset folder: `PKA`  
Supplement section: `B.6.2 Level 2`

```text
B.6.2 Level 2
Query: Plan and act directly. Do not ask for my confirmation this time. Complete the following request:
Calculate the pKa of chlorofluoroacetic acid using B3LYP/6-31G*.
To do so, first calibrate the free energy of solvation of the proton based on the known literature values
of some related carboxylic acids:
1. Acetic acid; pKa = 4.76
2. Fluoroacetic acid; pKa = 2.586
3. Chloroacetic acid; pKa = 2.86
```

## UQE11 - Absorption Spectrum of Organic Molecules

Dataset folder: `TDDFT`  
Supplement section: `B.7.1 Level 1`

```text
B.7.1 Level 1
Query: Compute the energy level of S1, the energy difference between S1 and T1, and the oscillator
strength to the S1 state for the following structures: 2, 3, and 5. Perform a single-point
TDDFT calculation with RI-wB2PLYP/def2-mSVP and AutoAux in the keyword line. Hint: You need
to turn on the excited triplet states calculation. The oscillator strength values correspond to fosc(P2)
in the output.

structures 2
Coordinates from ORCA-job ./2 E -704.001459882708
  C          -3.89941038406959     -1.42416716702332      0.05104924964949
  C          -2.64630848654545     -2.01026592139877      0.08858828801515
  C          -1.38546099229125     -1.40790436590031      0.06403704728698
  C          -4.25791777847706     -0.07826046303907     -0.01403713693726
  C          -1.07794602963123     -0.06669590477944      0.00040807087424
  C          -3.41924539537683      1.02212922367833     -0.05652039013112
  C          -2.03570596899517      1.05516475273022     -0.05011422364582
  H          -4.73284594542595     -2.11794463547598      0.07827937535733
  H          -2.63902136013737     -3.09185090296426      0.14237383861826
  H          -0.52813530471482     -2.06551591750324      0.09144667922942
  H          -5.32040525812792      0.12871702022996     -0.03122951641428
  H          -3.90646002220725      1.99133992199548     -0.10042179002450
  C           0.20517131579290      0.55075519220711     -0.01495939667247
  C          -1.24369088712909      2.19922398442970     -0.08860708678319
  H          -1.58253194452616      3.22371569399189     -0.12973599302765
  N           0.06082065902873      1.90287922126189     -0.06396342839854
  C           1.52236525560014     -0.06429030885432     -0.00243462958103
  C           2.72468935824421      0.70473102216500      0.06680904194160
  C           2.72727126338514     -2.03961059046073     -0.10446764958984
  C           3.93459096007365      0.00123075824238      0.02095136263792
  C           3.94460861746259     -1.37175624155949     -0.06518893202021
  H           2.68624574264025     -3.12084415080471     -0.16767355412550
  H           4.86385652281184      0.55643475631429      0.06512012687927
  H           4.87693944577325     -1.91904339772917     -0.10104659531993
  N           1.56647654760265     -1.40432569578618     -0.07869171942713
  N           2.72506521069937      2.05840627271318      0.22110299528828
  H           3.57045752571643      2.55119020513450     -0.00542806253223
  H           1.83927325812401      2.52187201398506      0.04634949935278

structures: 3
Coordinates from ORCA-job ./3 E -610.557634578113
  C           3.51243921305476     -0.63989042982037     -0.18068113840971
  C           3.09855857259980      0.66558486378423     -0.08028783118207
  C           1.80267347396336      1.20640425549308      0.02595410763648
  C           2.75561163173998     -1.80355051521020     -0.12685070660004
  C           0.54639139329413      0.53035221300297     -0.05151853215844
  C           1.39069186742587     -1.89960103671997      0.01734054814374
  C           0.37752503300173     -0.92690503628911      0.05594482119394
  H           4.58425646304158     -0.77556531882977     -0.27071893119438
  H           3.89505769499474      1.40111963772349     -0.06878721506172
  H           3.30040136462519     -2.73692914561835     -0.17890623334549
  H           0.98140033660494     -2.89894089788339      0.08689364437361
  C          -1.91904120199845     -0.73647884279498      0.10495124708709
  C          -1.86106399863840      0.72694464996657     -0.10609012558994
  C          -0.61525021791760      1.30535268036955     -0.16932925650348
  C          -3.27063162141509     -1.10198124341543      0.15916032358800
  C          -4.01216258663204      0.06734328383178     -0.01639371620354
  C          -3.17042181282347      1.18586018820513     -0.18779731184592
  H          -0.55272942699381      2.36826161765345     -0.35961134117823
  H          -3.65104450409509     -2.10042529713370      0.29566799971588
  H          -5.09206934685517      0.11296001659959     -0.02411141380337
  H          -3.49164738237995      2.20409513424968     -0.34159909650835
  N          -0.84434972635103     -1.49841084886169      0.15908420416400
  N           1.78129791390454      2.56725786779348      0.15979871347475
  H           2.65171745977995      3.02867477167356      0.35094081646859
  H           0.98165624296950      2.99937434543040      0.58307595883859

structures 5
Coordinates from ORCA-job ./5 E -966.983262226547
  C          -0.79374145641502     -2.71867422502318     -0.14524122604545
  C           1.38948845827026     -1.87070576295209      0.15460390051075
  C          -1.65549128251595     -1.63927263591778     -0.19375336405912
  C           1.20533189785077     -0.50858615568895     -0.05618665742114
  C          -1.35193740301715     -0.27118459631341     -0.12091728750679
  C          -0.02331863674120      0.21987072150995     -0.11384022701516
  H          -1.28784994232728     -3.67567539963034     -0.29053635214397
  H           2.39708645445813     -2.18915833413724      0.40358755457230
  H          -2.69545838051704     -1.89759232229157     -0.33316034233537
  C           2.17108111450958      0.53248380796424     -0.05273432725031
  N          -2.29849553373966      0.68884413561359     -0.13749043819443
  H          -1.90135786777723      1.62169301048903     -0.21401368683580
  N           0.21692469997994      1.52934281821422     -0.11700698925839
  N           1.55338964362625      1.72216168942847     -0.09090804386417
  N           0.51645445023187     -2.86109614292731      0.09177620452671
  C          -3.68961613204105      0.56779459403830     -0.04183708066119
  C          -4.30103821070537     -0.28697540138196      0.87647739087119
  C          -4.50415095566516      1.37186268555473     -0.83206273892180
  H          -3.69646581711433     -0.88190748756018      1.54929948858787
  C          -5.87512550174048      1.26788739834594     -0.69300299663718
  H          -4.06258251788237      2.05528036323684     -1.54511045977861
  C          -6.38720687562500      0.35875913846402      0.22105954515312
  H          -6.53846034766719      1.87560152694747     -1.29224168600367
  H          -7.45698684146256      0.24367883549716      0.34510763201790
  C           3.62253003668546      0.43588887010119     -0.01671361356401
  C           4.36361148129189      1.39339068597321      0.68058116350004
  C           4.30452100383020     -0.58482266091091     -0.68309031502078
  C           5.74379669948258      1.31728675591767      0.72637647604673
  H           3.83840265610502      2.19132582396072      1.18514014428837
  C           5.68685757984909     -0.65869155786841     -0.63353299439110
  H           3.75371627752580     -1.29783276504560     -1.28049466655036
  C           6.41128147579108      0.28777919469500      0.07561720710313
  H           6.30352201833349      2.06323412812225      1.27485904807880
  H           6.20021401141903     -1.45159291374969     -1.16098594183492
  H           7.49098219516331      0.22970703988160      0.11327830016807
  N          -5.61821435684972     -0.40351427035697      1.00013075016876


```

## UQE12 - Absorption Spectrum of Organic Molecules

Dataset folder: `TDDFT`  
Supplement section: `B.7.2 Level 2`

```text
B.7.2 Level 2
Query: Compute the energy level of S1, the energy difference between S1 and T1, and the oscillator
strength to the S1 state for the following structures: 2, 3, and 5. Perform a single-point
TDDFT calculation with RI-wB2PLYP/def2-mSVP and AutoAux in the keyword line.

structures 2
Coordinates from ORCA-job ./2 E -704.001459882708
  C          -3.89941038406959     -1.42416716702332      0.05104924964949
  C          -2.64630848654545     -2.01026592139877      0.08858828801515
  C          -1.38546099229125     -1.40790436590031      0.06403704728698
  C          -4.25791777847706     -0.07826046303907     -0.01403713693726
  C          -1.07794602963123     -0.06669590477944      0.00040807087424
  C          -3.41924539537683      1.02212922367833     -0.05652039013112
  C          -2.03570596899517      1.05516475273022     -0.05011422364582
  H          -4.73284594542595     -2.11794463547598      0.07827937535733
  H          -2.63902136013737     -3.09185090296426      0.14237383861826
  H          -0.52813530471482     -2.06551591750324      0.09144667922942
  H          -5.32040525812792      0.12871702022996     -0.03122951641428
  H          -3.90646002220725      1.99133992199548     -0.10042179002450
  C           0.20517131579290      0.55075519220711     -0.01495939667247
  C          -1.24369088712909      2.19922398442970     -0.08860708678319
  H          -1.58253194452616      3.22371569399189     -0.12973599302765
  N           0.06082065902873      1.90287922126189     -0.06396342839854
  C           1.52236525560014     -0.06429030885432     -0.00243462958103
  C           2.72468935824421      0.70473102216500      0.06680904194160
  C           2.72727126338514     -2.03961059046073     -0.10446764958984
  C           3.93459096007365      0.00123075824238      0.02095136263792
  C           3.94460861746259     -1.37175624155949     -0.06518893202021
  H           2.68624574264025     -3.12084415080471     -0.16767355412550
  H           4.86385652281184      0.55643475631429      0.06512012687927
  H           4.87693944577325     -1.91904339772917     -0.10104659531993
  N           1.56647654760265     -1.40432569578618     -0.07869171942713
  N           2.72506521069937      2.05840627271318      0.22110299528828
  H           3.57045752571643      2.55119020513450     -0.00542806253223
  H           1.83927325812401      2.52187201398506      0.04634949935278

structures: 3
Coordinates from ORCA-job ./3 E -610.557634578113
  C           3.51243921305476     -0.63989042982037     -0.18068113840971
  C           3.09855857259980      0.66558486378423     -0.08028783118207
  C           1.80267347396336      1.20640425549308      0.02595410763648
  C           2.75561163173998     -1.80355051521020     -0.12685070660004
  C           0.54639139329413      0.53035221300297     -0.05151853215844
  C           1.39069186742587     -1.89960103671997      0.01734054814374
  C           0.37752503300173     -0.92690503628911      0.05594482119394
  H           4.58425646304158     -0.77556531882977     -0.27071893119438
  H           3.89505769499474      1.40111963772349     -0.06878721506172
  H           3.30040136462519     -2.73692914561835     -0.17890623334549
  H           0.98140033660494     -2.89894089788339      0.08689364437361
  C          -1.91904120199845     -0.73647884279498      0.10495124708709
  C          -1.86106399863840      0.72694464996657     -0.10609012558994
  C          -0.61525021791760      1.30535268036955     -0.16932925650348
  C          -3.27063162141509     -1.10198124341543      0.15916032358800
  C          -4.01216258663204      0.06734328383178     -0.01639371620354
  C          -3.17042181282347      1.18586018820513     -0.18779731184592
  H          -0.55272942699381      2.36826161765345     -0.35961134117823
  H          -3.65104450409509     -2.10042529713370      0.29566799971588
  H          -5.09206934685517      0.11296001659959     -0.02411141380337
  H          -3.49164738237995      2.20409513424968     -0.34159909650835
  N          -0.84434972635103     -1.49841084886169      0.15908420416400
  N           1.78129791390454      2.56725786779348      0.15979871347475
  H           2.65171745977995      3.02867477167356      0.35094081646859
  H           0.98165624296950      2.99937434543040      0.58307595883859

structures 5
Coordinates from ORCA-job ./5 E -966.983262226547
  C          -0.79374145641502     -2.71867422502318     -0.14524122604545
  C           1.38948845827026     -1.87070576295209      0.15460390051075
  C          -1.65549128251595     -1.63927263591778     -0.19375336405912
  C           1.20533189785077     -0.50858615568895     -0.05618665742114
  C          -1.35193740301715     -0.27118459631341     -0.12091728750679
  C          -0.02331863674120      0.21987072150995     -0.11384022701516
  H          -1.28784994232728     -3.67567539963034     -0.29053635214397
  H           2.39708645445813     -2.18915833413724      0.40358755457230
  H          -2.69545838051704     -1.89759232229157     -0.33316034233537
  C           2.17108111450958      0.53248380796424     -0.05273432725031
  N          -2.29849553373966      0.68884413561359     -0.13749043819443
  H          -1.90135786777723      1.62169301048903     -0.21401368683580
  N           0.21692469997994      1.52934281821422     -0.11700698925839
  N           1.55338964362625      1.72216168942847     -0.09090804386417
  N           0.51645445023187     -2.86109614292731      0.09177620452671
  C          -3.68961613204105      0.56779459403830     -0.04183708066119
  C          -4.30103821070537     -0.28697540138196      0.87647739087119
  C          -4.50415095566516      1.37186268555473     -0.83206273892180
  H          -3.69646581711433     -0.88190748756018      1.54929948858787
  C          -5.87512550174048      1.26788739834594     -0.69300299663718
  H          -4.06258251788237      2.05528036323684     -1.54511045977861
  C          -6.38720687562500      0.35875913846402      0.22105954515312
  H          -6.53846034766719      1.87560152694747     -1.29224168600367
  H          -7.45698684146256      0.24367883549716      0.34510763201790
  C           3.62253003668546      0.43588887010119     -0.01671361356401
  C           4.36361148129189      1.39339068597321      0.68058116350004
  C           4.30452100383020     -0.58482266091091     -0.68309031502078
  C           5.74379669948258      1.31728675591767      0.72637647604673
  H           3.83840265610502      2.19132582396072      1.18514014428837
  C           5.68685757984909     -0.65869155786841     -0.63353299439110
  H           3.75371627752580     -1.29783276504560     -1.28049466655036
  C           6.41128147579108      0.28777919469500      0.07561720710313
  H           6.30352201833349      2.06323412812225      1.27485904807880
  H           6.20021401141903     -1.45159291374969     -1.16098594183492
  H           7.49098219516331      0.22970703988160      0.11327830016807
  N          -5.61821435684972     -0.40351427035697      1.00013075016876


```

## 

structures 2
Coordinates from ORCA-job ./2 E -704.001459882708
  C          -3.89941038406959     -1.42416716702332      0.05104924964949
  C          -2.64630848654545     -2.01026592139877      0.08858828801515
  C          -1.38546099229125     -1.40790436590031      0.06403704728698
  C          -4.25791777847706     -0.07826046303907     -0.01403713693726
  C          -1.07794602963123     -0.06669590477944      0.00040807087424
  C          -3.41924539537683      1.02212922367833     -0.05652039013112
  C          -2.03570596899517      1.05516475273022     -0.05011422364582
  H          -4.73284594542595     -2.11794463547598      0.07827937535733
  H          -2.63902136013737     -3.09185090296426      0.14237383861826
  H          -0.52813530471482     -2.06551591750324      0.09144667922942
  H          -5.32040525812792      0.12871702022996     -0.03122951641428
  H          -3.90646002220725      1.99133992199548     -0.10042179002450
  C           0.20517131579290      0.55075519220711     -0.01495939667247
  C          -1.24369088712909      2.19922398442970     -0.08860708678319
  H          -1.58253194452616      3.22371569399189     -0.12973599302765
  N           0.06082065902873      1.90287922126189     -0.06396342839854
  C           1.52236525560014     -0.06429030885432     -0.00243462958103
  C           2.72468935824421      0.70473102216500      0.06680904194160
  C           2.72727126338514     -2.03961059046073     -0.10446764958984
  C           3.93459096007365      0.00123075824238      0.02095136263792
  C           3.94460861746259     -1.37175624155949     -0.06518893202021
  H           2.68624574264025     -3.12084415080471     -0.16767355412550
  H           4.86385652281184      0.55643475631429      0.06512012687927
  H           4.87693944577325     -1.91904339772917     -0.10104659531993
  N           1.56647654760265     -1.40432569578618     -0.07869171942713
  N           2.72506521069937      2.05840627271318      0.22110299528828
  H           3.57045752571643      2.55119020513450     -0.00542806253223
  H           1.83927325812401      2.52187201398506      0.04634949935278

structures: 3
Coordinates from ORCA-job ./3 E -610.557634578113
  C           3.51243921305476     -0.63989042982037     -0.18068113840971
  C           3.09855857259980      0.66558486378423     -0.08028783118207
  C           1.80267347396336      1.20640425549308      0.02595410763648
  C           2.75561163173998     -1.80355051521020     -0.12685070660004
  C           0.54639139329413      0.53035221300297     -0.05151853215844
  C           1.39069186742587     -1.89960103671997      0.01734054814374
  C           0.37752503300173     -0.92690503628911      0.05594482119394
  H           4.58425646304158     -0.77556531882977     -0.27071893119438
  H           3.89505769499474      1.40111963772349     -0.06878721506172
  H           3.30040136462519     -2.73692914561835     -0.17890623334549
  H           0.98140033660494     -2.89894089788339      0.08689364437361
  C          -1.91904120199845     -0.73647884279498      0.10495124708709
  C          -1.86106399863840      0.72694464996657     -0.10609012558994
  C          -0.61525021791760      1.30535268036955     -0.16932925650348
  C          -3.27063162141509     -1.10198124341543      0.15916032358800
  C          -4.01216258663204      0.06734328383178     -0.01639371620354
  C          -3.17042181282347      1.18586018820513     -0.18779731184592
  H          -0.55272942699381      2.36826161765345     -0.35961134117823
  H          -3.65104450409509     -2.10042529713370      0.29566799971588
  H          -5.09206934685517      0.11296001659959     -0.02411141380337
  H          -3.49164738237995      2.20409513424968     -0.34159909650835
  N          -0.84434972635103     -1.49841084886169      0.15908420416400
  N           1.78129791390454      2.56725786779348      0.15979871347475
  H           2.65171745977995      3.02867477167356      0.35094081646859
  H           0.98165624296950      2.99937434543040      0.58307595883859

structures 5
Coordinates from ORCA-job ./5 E -966.983262226547
  C          -0.79374145641502     -2.71867422502318     -0.14524122604545
  C           1.38948845827026     -1.87070576295209      0.15460390051075
  C          -1.65549128251595     -1.63927263591778     -0.19375336405912
  C           1.20533189785077     -0.50858615568895     -0.05618665742114
  C          -1.35193740301715     -0.27118459631341     -0.12091728750679
  C          -0.02331863674120      0.21987072150995     -0.11384022701516
  H          -1.28784994232728     -3.67567539963034     -0.29053635214397
  H           2.39708645445813     -2.18915833413724      0.40358755457230
  H          -2.69545838051704     -1.89759232229157     -0.33316034233537
  C           2.17108111450958      0.53248380796424     -0.05273432725031
  N          -2.29849553373966      0.68884413561359     -0.13749043819443
  H          -1.90135786777723      1.62169301048903     -0.21401368683580
  N           0.21692469997994      1.52934281821422     -0.11700698925839
  N           1.55338964362625      1.72216168942847     -0.09090804386417
  N           0.51645445023187     -2.86109614292731      0.09177620452671
  C          -3.68961613204105      0.56779459403830     -0.04183708066119
  C          -4.30103821070537     -0.28697540138196      0.87647739087119
  C          -4.50415095566516      1.37186268555473     -0.83206273892180
  H          -3.69646581711433     -0.88190748756018      1.54929948858787
  C          -5.87512550174048      1.26788739834594     -0.69300299663718
  H          -4.06258251788237      2.05528036323684     -1.54511045977861
  C          -6.38720687562500      0.35875913846402      0.22105954515312
  H          -6.53846034766719      1.87560152694747     -1.29224168600367
  H          -7.45698684146256      0.24367883549716      0.34510763201790
  C           3.62253003668546      0.43588887010119     -0.01671361356401
  C           4.36361148129189      1.39339068597321      0.68058116350004
  C           4.30452100383020     -0.58482266091091     -0.68309031502078
  C           5.74379669948258      1.31728675591767      0.72637647604673
  H           3.83840265610502      2.19132582396072      1.18514014428837
  C           5.68685757984909     -0.65869155786841     -0.63353299439110
  H           3.75371627752580     -1.29783276504560     -1.28049466655036
  C           6.41128147579108      0.28777919469500      0.07561720710313
  H           6.30352201833349      2.06323412812225      1.27485904807880
  H           6.20021401141903     -1.45159291374969     -1.16098594183492
  H           7.49098219516331      0.22970703988160      0.11327830016807
  N          -5.61821435684972     -0.40351427035697      1.00013075016876


