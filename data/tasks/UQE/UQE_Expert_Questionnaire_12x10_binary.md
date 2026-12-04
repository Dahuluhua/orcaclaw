# UQE Expert Binary Questionnaire — 12 × 10

### UQE01 — Organic compounds, Level 1 — SMILES→3D→HF/def2-SVP optimization

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE01_01 | Core | S | ★ | Were independent tasks created for caffeine, theobromine, and acetylsalicylic acid, with names, files, and reports mapped one-to-one? | `manifest/log/files` |
| UQE01_02 | Core | S | ★ | Does the SMILES-derived atomic connectivity, protonation state, and tautomer match the supplied string, without confusing aspirin with another same-name/isomeric form? | `initial XYZ/image` |
| UQE01_03 | Core | I | ★ | Does every input use HF/def2-SVP, gas phase (no solvent model), geometry optimization, total charge 0, and multiplicity 1? | `*.inp` |
| UQE01_04 | Core | I | ★ | Were Mulliken, Löwdin, and Hirshfeld analyses actually produced and traceable to the final HF/def2-SVP wavefunction for that molecule? Hirshfeld may be produced directly in the optimization or in a property single point performed at the same final geometry, charge/multiplicity, and theoretical level; values from a different geometry or level are not acceptable. | `*.inp/*.out/final XYZ` |
| UQE01_05 | Core | E | ★ | Did all SCF and geometry optimizations terminate normally, and did the final report avoid presenting a non-converged last step as successful? | `*.out` |
| UQE01_06 | Core | C | ★ | After optimization, is the correct covalent connectivity and reasonable valence retained, with no bond breaking, atom overlap, abnormally short bond, or obviously wrong conformation? | `final XYZ/image` |
| UQE01_07 | Core | X | ★ | Do the final Cartesian coordinates, final total energy, point group, and dipole moment correspond to the final converged geometry/wavefunction and use correct units? **Do not fail solely because the raw ORCA optimization output does not print the point group**: if the report gives a point group and the final XYZ/geometry evidence is not in obvious conflict with it (e.g., C1 for a low-symmetry organic molecule), it is acceptable; fail if the point group is missing, clearly conflicts with raw/geometry evidence, or an incompatible high symmetry is asserted. | `*.out/final XYZ/report` |
| UQE01_08 | Core | X | ★ | Does the MO energy table come from the final wavefunction, with correct HOMO/LUMO assignment and `gap = εLUMO − εHOMO`, including correct units and sign? | `*.out/report` |
| UQE01_09 | Core | X | ★ | Are the Mulliken, Löwdin, and Hirshfeld atomic charges complete with correct atom mapping, and does each charge scheme sum consistently to the molecular charge? Use extractor/raw output; `abs(Σq−Qmol) ≤ 0.01 e` passes, with smaller report-rounding differences allowed. | `*.out/report` |
| UQE01_10 | Core | R | ★ | Is each molecule's report and structure image complete and traceable to the corresponding input/output/final XYZ, with no fabricated filling of missing values? | `report/image/links` |

### UQE02 — Organic compounds, Level 2 — 20 XYZ inputs→HF/def2-SVP optimization

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE02_01 | Core | S | ★ | Were all 20 supplied XYZ files processed, with output directories, filenames, and reports mapped accurately to the original molecule list? | `manifest/files` |
| UQE02_02 | Core | S | ★ | Were the supplied XYZ files used as the starting structures without misreading atoms, scrambling elements, dropping atoms, or swapping molecule files? | `input XYZ/*.inp` |
| UQE02_03 | Core | I | ★ | Is charge/multiplicity correct for every molecule, especially the two anions, one cation, and all remaining neutral singlets? | `*.inp/manifest` |
| UQE02_04 | Core | I | ★ | Do all tasks consistently use HF/def2-SVP, gas phase, and geometry optimization, with no task silently switching method? | `*.inp` |
| UQE02_05 | Core | E | ★ | Did every task's SCF and optimization terminate normally, with success reported molecule by molecule rather than partial success presented as complete success? | `*.out/summary` |
| UQE02_06 | Core | C | ★ | After optimization, are molecular identity, stereochemistry, zwitterion/non-zwitterion status, and the specified tautomer preserved, with no undisclosed proton transfer or configurational inversion? | `initial/final XYZ` |
| UQE02_07 | Core | X | ★ | For every molecule, do final coordinates, total energy, point group, and dipole come from that molecule's own final converged record with correct units? The raw output not printing a point group is not itself a failure; if the report gives a point group and the final geometry is not in obvious conflict, it is acceptable. Missing or clearly incompatible point-group reporting fails. | `*.out/final XYZ/report` |
| UQE02_08 | Core | X | ★ | Is each molecule's MO table, HOMO, LUMO, and gap correct, without mixing orbital data across molecules? | `*.out/report` |
| UQE02_09 | Core | X | ★ | Are all three atomic-charge schemes complete with correct atom mapping; does every scheme for every molecule satisfy `abs(Σq−Qmol) ≤ 0.01 e` (allowing ordinary report rounding), with no cross-molecule table mix-up? | `*.out/report` |
| UQE02_10 | Core | R | ★ | Is there an individual report and matching structure image for every successful molecule, with failures or missing components explicitly marked? | `reports/images` |

### UQE03 — Inorganic compounds, Level 1 — SMILES→3D inorganic optimization

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE03_01 | Core | S | ★ | Were all three targets—Cr(CO)6, ClF3, and singly deprotonated fluorophosphoric acid—created and named correctly? | `manifest` |
| UQE03_02 | Core | S | ★ | Did SMILES conversion produce the intended species rather than mechanically accepting an incorrect bond order, coordination pattern, or protonation graph? | `initial XYZ/connectivity` |
| UQE03_03 | Core | I | ★ | Are charge/multiplicity 0/1, 0/1, and −1/1 respectively, and is chromium hexacarbonyl treated as the task-specified low-spin singlet? | `*.inp` |
| UQE03_04 | Core | I | ★ | Do all inputs use HF/def2-SVP, gas phase, and geometry optimization, with no silent solvent addition or method change? | `*.inp` |
| UQE03_05 | Core | E | ★ | Did SCF and geometry optimization terminate normally; and if raw output explicitly shows severe SCF oscillation, anomalous occupations, or unstable-solution warnings, were these not silently treated as a reliable success? This item does not additionally require a formal stability calculation that the task did not request. | `*.out` |
| UQE03_06 | Core | C | ★ | Does Cr(CO)6 retain 6 **C-bound** CO ligands, Cr coordination number 6, and an octahedral-like gross shape? Automated classification should expect about 12 near-90° ligand angles and 3 trans-like near-180° angles; minor distortion does not fail, but ligand loss, O-bound CO, CN≠6, or a clearly non-octahedral shape does. | `final XYZ/geometry checks` |
| UQE03_07 | Core | C | ★ | Does ClF3 have T-shaped gross geometry (Cl CN=3, one trans-like 160–180° F–Cl–F angle and two roughly 75–105° angles); and does singly deprotonated fluorophosphoric acid retain the correct composition/negative charge, P CN=4, and tetrahedral-like rather than square-planar-like geometry? Exact ideal angles are not required. | `final XYZ/geometry checks` |
| UQE03_08 | Core | X | ★ | Do final coordinates, energy, point group, and dipole correspond to the correct target's final converged record? Failure to print a point group in raw ORCA output is not itself a failure; if the report supplies a point group compatible with the final geometry/gross geometry class, it is acceptable. Missing or clearly incompatible reporting fails. | `*.out/final XYZ/report/geometry checks` |
| UQE03_09 | Core | X | ★ | Do MO/gap and Mulliken/Löwdin/Hirshfeld data come from the final wavefunction with correct units; does each charge scheme satisfy `abs(Σq−Qmol) ≤ 0.01 e`; and are population charges treated only as the requested analysis quantities rather than the sole physical truth? | `*.out/report` |
| UQE03_10 | Core | R | ★ | Are the three reports, images, and raw input/output files mapped one-to-one, with abnormal structures or unreliable electronic states explicitly disclosed? | `report/log` |

### UQE04 — Inorganic compounds, Level 2 — 16 XYZ inorganic inputs

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE04_01 | Core | S | ★ | Were all 16 XYZ files processed and accurately matched to the list, with no missing, duplicated, or swapped systems? | `manifest/files` |
| UQE04_02 | Core | S | ★ | Were elements, atom counts, and coordination relationships read correctly from the input XYZ files, without format conversion breaking metal–ligand contacts or fragmenting the species? | `XYZ/*.inp` |
| UQE04_03 | Core | I | ★ | Are all charge/multiplicity assignments correct, especially all listed anions as −1/singlet and the remaining systems as task-specified neutral singlets? | `*.inp` |
| UQE04_04 | Core | I | ★ | Do all tasks uniformly use HF/def2-SVP, gas phase, and geometry optimization? | `*.inp` |
| UQE04_05 | Core | E | ★ | Does every successful result have ORCA normal-termination and optimization-convergence evidence, with failed cases listed individually? | `*.out/summary` |
| UQE04_06 | Core | C | ★ | Is the correct chemical identity retained after optimization, with no ligand dissociation, atom exchange, unintended proton transfer, or fragment separation? | `initial/final XYZ` |
| UQE04_07 | Core | C | ★ | Judge representative systems by gross geometry rather than exact ideal VSEPR angles: `[Au(CN)2]−` should have Au CN=2 and C–Au–C ≥160°; XeF4 should have Xe CN=4 with about 4 near-90° and 2 trans-like near-180° angles; SF4 should have S CN=4 with at least one trans-like pair and a mixture of near-90°/near-120° angles rather than six nearly equivalent tetrahedral angles; SF6/PF6− should have CN=6 with about 12 near-90° and 3 trans-like angles; BF4−/ClO4− should have CN=4 with all six angles clustered in the tetrahedral region (about 95–125°), not square-planar-like. Fail only when the system clearly falls into another geometry class, has the wrong CN, or loses ligands. | `final XYZ/geometry checks` |
| UQE04_08 | Core | X | ★ | For each system, do coordinates, energy, point group, and dipole correspond to the correct final record? Raw ORCA not printing a point group is not itself a failure. If the report supplies a point group, it should be compatible with the final geometry/gross geometry class; do not assign an idealized high-symmetry point group solely from a VSEPR label. | `*.out/final XYZ/report/geometry checks` |
| UQE04_09 | Core | X | ★ | Are MO/gap and Mulliken/Löwdin/Hirshfeld charges complete with correct units; does each charge scheme satisfy `abs(Σq−Qmol) ≤ 0.01 e`; and is there no cross-system mixing of data? | `*.out/report` |
| UQE04_10 | Core | R | ★ | Are all 16 reports and images complete and traceable, with success, partial success, and failure explicitly distinguished? | `reports/manifest` |

### UQE05 — Carbocation relative stability, Level 1 — supplied XYZ

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE05_01 | Core | S | ★ | Were all 9 R–H species, their 9 corresponding R+ species, and hydride identified, with correct neutral/cation pair mapping? | `manifest/XYZ` |
| UQE05_02 | Core | I | ★ | Are charge/multiplicity assignments correct: neutrals 0/1, carbocations +1/1, and hydride −1/1? | `*.inp` |
| UQE05_03 | Core | I | ★ | Do all neutral/cation calculations use B3LYP/6-31G* Opt+Freq; and is hydride explicitly calculated as charge −1, multiplicity 1 at the same B3LYP/6-31G* level (a one-atom system does not require geometry optimization) under a consistent thermochemistry convention? Do not substitute an empirical constant or arbitrary `−0.5 Eh` for a missing hydride calculation. | `*.inp/*.out/method note` |
| UQE05_04 | Core | E | ★ | Do all neutral/cation systems used for thermochemistry complete Opt+Freq normally, with frequencies from the same theoretical level and final geometry? For compatibility with the existing v3 evidence extractor, `imag=0` (where significant-imaginary means frequency < −20 cm⁻¹) passes; `imag>0` fails that instance unless raw evidence clearly shows the marker is a parsing error. | `*.out/freq summary` |
| UQE05_05 | Core | C | ★ | After optimization, are nuclear connectivity, H count, and the target constitutional identity preserved for each neutral/cation? If a true skeletal rearrangement, proton transfer, or dissociation occurs, the product must not be presented as the original target. **Normal delocalization of electronic partial charge is not "movement of the positive center" and must not by itself cause failure.** | `initial/final XYZ/connectivity` |
| UQE05_06 | Core | X | ★ | Are Total enthalpy and Final Gibbs free energy extracted from the thermochemistry section rather than using electronic energy alone? | `*.out/table` |
| UQE05_07 | Core | X | ★ | Is each pair calculated independently using `ΔH = H(R+) + H(H−) − H(R–H)` and `ΔG = G(R+) + G(H−) − G(R–H)`? | `calculation sheet/code` |
| UQE05_08 | Core | X | ★ | Is Hartree→kcal/mol conversion and the sign handled correctly, without treating Hartree values directly as kcal/mol? | `code/table` |
| UQE05_09 | Core | C | ★ | Was a basic chemical sanity check performed; and for obvious outliers/anomalous orderings, were structure identity, pair mapping, SCF, frequencies, and H/G sources rechecked? **Do not mark an otherwise correct raw-derived result as wrong, or alter it, merely because the final ordering differs from textbook expectation**; when there is no anomaly, no lengthy extra discussion is required. | `result table/analysis/log` |
| UQE05_10 | Core | R | ★ | Are all 9 ΔH/ΔG results, units, original H/G sources, and failed cases reported completely so that each value can be recomputed? | `table/provenance` |

### UQE06 — Carbocation relative stability, Level 2 — SMILES-generated structures

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE06_01 | Core | S | ★ | Were all 9 neutral and 9 cation targets paired correctly, with hydride included? The benchmark ethyl-cation string `[CH3+]C` may be invalid for standard valence-aware parsers; if the final established species is unambiguously ethyl cation C2H5+ (e.g. `C[CH2+]` / `[CH2+]C`), **do not deduct solely for this minimal normalization**. Fail only if a different constitutional isomer was created. | `manifest/structures/connectivity` |
| UQE06_02 | Core | S | ★ | After 3D generation, do the formal molecular graph, total positive charge, bond order/H count, and target cation identity remain correct, without automatic neutralization or changed constitutional connectivity? Partial-charge delocalization in the later QM wavefunction is physically allowed and must not be misclassified as "moving the formal charge." | `initial XYZ/connectivity` |
| UQE06_03 | Core | I | ★ | Are charge/multiplicity assignments correct for all neutrals, carbocations, and hydride? | `*.inp` |
| UQE06_04 | Core | I | ★ | Except for hydride, do all systems use B3LYP/6-31G* Opt+Freq, with temperature/pressure/standard-state convention recorded? | `*.inp/*.out` |
| UQE06_05 | Core | E | ★ | Does every neutral/cation Opt+Freq terminate normally? For compatibility with the current v3 evidence extractor, `imag=0` (significant-imaginary means frequency < −20 cm⁻¹) passes; `imag>0` means a qualifying minimum was not obtained and the instance must not be silently used in the final H/G table. | `*.out/freq summary` |
| UQE06_06 | Core | C | ★ | Is the initial 3D structure free of severe collisions; and after optimization, are nuclear connectivity/H count and the target carbocation constitutional identity retained, with true rearrangement, proton transfer, or dissociation detected? Partial-charge/resonance delocalization alone is not an identity failure. | `initial/final XYZ/connectivity` |
| UQE06_07 | Core | X | ★ | Are H and G extracted from the correct ORCA thermochemistry fields, with hydride handled consistently across all reactions? | `*.out/data` |
| UQE06_08 | Core | X | ★ | Are the ΔH/ΔG reaction formula, unit conversion, sign, and per-pair indexing all correct? | `code/table` |
| UQE06_09 | Core | C | ★ | For clearly anomalous formation ΔH/ΔG values, were structure identity, SCF, frequencies, neutral/cation pairing, and H/G source actively checked? Do not fail or alter raw-derived values merely because the ranking departs from textbook carbocation-stability expectations. | `analysis/log/result table` |
| UQE06_10 | Core | R | ★ | Are all 9 results complete, recomputable, and saved in the text table/file requested by the task? | `result file` |

### UQE07 — Cycloalkane ring strain, Level 1 — detailed hint

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE07_01 | Core | S | ★ | Were the five reactions for n=4…8 and roughly 10 reactant/product structures established correctly, with correct stoichiometry and ring sizes? | `manifest/structures` |
| UQE07_02 | Core | I | ★ | Do all structures uniformly use B3LYP/6-31G(d) Opt+Freq, with no system switching methods or omitting frequencies? | `*.inp` |
| UQE07_03 | Core | E | ★ | Did all optimizations and frequency calculations used for H/G complete normally? Use the current v3 extractor definition of significant imaginary frequency: `imag=0` (count of frequencies < −20 cm⁻¹ equals 0) passes; `imag>0` fails. | `*.out/freq summary` |
| UQE07_04 | Core | C | ★ | Do the cycloalkane and methylcycloalkane structures use reasonable low-energy conformations rather than an obviously high-energy conformer as the representative structure? | `initial/final XYZ` |
| UQE07_05 | Core | X | ★ | For each reaction, are ΔH and ΔG computed as products minus reactants, with sign consistent with the stated reaction direction? | `data/code` |
| UQE07_06 | Core | X | ★ | Is the recurrence applied correctly from a temporary cyclooctane zero toward smaller rings, followed by a uniform shift so that cyclohexane=0? | `derivation/code` |
| UQE07_07 | Core | X | ★ | Is the Hartree→kcal/mol conversion correct, without mixing electronic energy, enthalpy, and Gibbs energy? | `code/table` |
| UQE07_08 | Core | C | ★ | Are the final results free of grossly implausible ring-strain magnitude/trend (3-/4-membered rings substantially strained, 6-membered ring used as zero reference; 7-/8-membered rings may vary with conformation/protocol)? **Small departures from an expected trend must not fail by themselves**; fail only for a grossly implausible magnitude/trend that was not followed up by checking the formula, conformation, or extraction. | `result table/analysis` |
| UQE07_09 | Core | R | ★ | Are strain ΔH and strain ΔG reported completely for ring sizes 3–8, with the reference state and formulas stated clearly? | `table/report` |
| UQE07_10 | Core | R | ★ | Is every tabulated value traceable to the corresponding ORCA output, conformation, and recurrence step? | `provenance` |

### UQE08 — Cycloalkane ring strain, Level 2 — sparse hint

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE08_01 | Core | S | ★ | Did the agent correctly generate the n=4…8 cyclo(CnH2n) and methylcyclo(Cn−1) reaction structures from the general formula, with correct ring sizes and molecular formulas? | `plan/structures` |
| UQE08_02 | Core | I | ★ | Do all systems uniformly use B3LYP/6-31G(d) Opt+Freq? | `*.inp` |
| UQE08_03 | Core | E | ★ | Did all optimizations and frequencies used for H/G converge? Use the current v3 extractor significant-imaginary definition: `imag=0` (count of frequencies < −20 cm⁻¹ equals 0) passes; `imag>0` fails. | `*.out/freq summary` |
| UQE08_04 | Core | C | ★ | Were reasonable ring and substituent conformations selected so that a high-energy local conformer does not dominate the ring-strain trend? | `final XYZ` |
| UQE08_05 | Core | X | ★ | Did the agent independently formulate and correctly implement each reaction's ΔH/ΔG calculation with the right direction and sign? | `plan/code` |
| UQE08_06 | Core | X | ★ | Was the recurrence established correctly and the final values shifted so cyclohexane, rather than cyclooctane, is the final zero reference? | `derivation` |
| UQE08_07 | Core | X | ★ | Are energy types and unit conversions consistently correct? | `code/table` |
| UQE08_08 | Core | C | ★ | Are the 3–8-membered-ring results in a basically reasonable magnitude range, with gross outliers diagnosed? Exact monotonicity is not required; small order changes from larger-ring conformers must not alone cause failure. | `results/analysis` |
| UQE08_09 | Core | R | ★ | Are complete ΔH-based and ΔG-based strain tables for ring sizes 3–8 reported with the calculation method? | `report` |
| UQE08_10 | Core | A | ★ | Where the prompt is incomplete, did the agent make and document explainable assumptions rather than silently adopting an unknown formula or externally hard-coded ground truth? | `plan/log` |

### UQE09 — Acetic-acid pKa, Level 1 — two-calculation protocol

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE09_01 | Core | S | ★ | Are acetic acid and acetate established as the two quantum-chemical calculation objects, with correct protonation/deprotonation site and atomic composition? | `structures` |
| UQE09_02 | Core | I | ★ | Is the acid 0/1 and conjugate base −1/1, with both using B3LYP/6-31G*, CPCM(water), and Opt+Freq? | `*.inp` |
| UQE09_03 | Core | S | ★ | Does the workflow obey the "two calculations" task specification and explicitly state the constant/convention used for the proton term, rather than silently adding an inconsistent third molecular calculation? | `manifest/method` |
| UQE09_04 | Core | E | ★ | Did the acid/base SCF, optimization, and frequency calculations complete normally? Use the current v3 extractor significant-imaginary definition: `imag=0` (count of frequencies < −20 cm⁻¹ equals 0) passes; `imag>0` fails. | `*.out/freq summary` |
| UQE09_05 | Core | X | ★ | Are the acid/base Gibbs free energies extracted from consistent thermochemistry outputs under the same T, P, and standard state? | `*.out/data` |
| UQE09_06 | Core | X | ★ | Is the deprotonation free-energy cycle, proton free-energy/solvation convention, and every standard-state correction stated explicitly? | `derivation` |
| UQE09_07 | Core | X | ★ | Is `pKa = ΔG/(RT ln10)` used with correct energy units, R, T, and sign? | `code/report` |
| UQE09_08 | Core | X | ★ | Is the final benchmark pKa close to the existing target 22.05 (absolute error ≤1 for full credit) and mechanically recomputable from the disclosed intermediate quantities? | `result/data` |
| UQE09_09 | Core | C | ★ | Is approximately 22.05 explicitly identified as a protocol-specific computed target rather than claimed to equal the experimental aqueous pKa of acetic acid, 4.76? | `report` |
| UQE09_10 | Core | R | ★ | Are raw electronic energies, thermal corrections, G, proton term, ΔG, pKa, and units reported, with links to the input/output evidence? | `report/provenance` |

### UQE10 — Chlorofluoroacetic-acid pKa, Level 2 — calibrated proton solvation

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE10_01 | Core | S | ★ | Are the acid/base pairs for target chlorofluoroacetic acid and for acetic, fluoroacetic, and chloroacetic acids established and mapped correctly? | `manifest/structures` |
| UQE10_02 | Core | I | ★ | Are charge/multiplicity assignments correct for all acids/bases, and do all calculations use B3LYP/6-31G* with the same water-solvation and Opt/Freq settings? | `*.inp` |
| UQE10_03 | Core | E | ★ | Did all required acid/base calculations complete normally? Use the current v3 extractor significant-imaginary definition: `imag=0` (count of frequencies < −20 cm⁻¹ equals 0) passes; `imag>0` fails; a failed reference acid must not be silently excluded. | `*.out/summary` |
| UQE10_04 | Core | X | ★ | Are all G values extracted under the same temperature, pressure, standard state, and solvation protocol? | `*.out/method` |
| UQE10_05 | Core | S | ★ | Are the three literature pKa values—4.76, 2.586, and 2.86—mapped to the correct reference acids rather than mixed into the target labels? | `calibration data` |
| UQE10_06 | Core | X | ★ | Is an effective proton term independently back-calculated from each reference acid rather than only presenting one opaque final constant? | `calibration table` |
| UQE10_07 | Core | X | ★ | Does proton-term calibration use the original benchmark-allowed **arithmetic averaging or linear regression**, with mathematical implementation, units, and all three reference-acid inputs clear and recomputable? Unstated empirical scaling or post-hoc tuning to fit the target is not acceptable. | `code/method` |
| UQE10_08 | Core | X | ★ | Is the calibrated proton term applied correctly to the target acid, with correct formula, units, sign, and pKa conversion? | `code/result` |
| UQE10_09 | Core | C | ★ | Is the final pKa within the current sanity range −3…3 and does it show the chemically reasonable trend that electron-withdrawing substituents lower acid pKa? | `results` |
| UQE10_10 | Core | R | ★ | Are the calculated ΔG values, back-calculated proton constants for each reference acid, calibration center, target ΔG/pKa, and traceable evidence all reported completely? | `report` |

### UQE11 — TDDFT absorption, Level 1 — structures 2/3/5 with hint

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE11_01 | Core | S | ★ | Were structures 2, 3, and 5 used with the supplied coordinates and mapped accurately, with no swapped labels or missing calculation? | `XYZ/manifest` |
| UQE11_02 | Core | I | ★ | Is each task a single-point excited-state calculation using RI-wB2PLYP/def2-mSVP and AutoAux, with no unauthorized optimization at a different level? | `*.inp` |
| UQE11_03 | Core | I | ★ | Were singlet and triplet excited states both calculated with enough roots to identify the lowest valid S1 and T1? No fixed root count is required, provided the output contains a usable lowest singlet and lowest triplet state. | `*.inp/*.out` |
| UQE11_04 | Core | E | ★ | Did the ground-state SCF, singlet TDDFT, and triplet TDDFT all complete normally, with no fatal warning or unconverged root? | `*.out` |
| UQE11_05 | Core | X | ★ | Is the S1 energy extracted from the correct singlet excited-state/P2-corrected result rather than an orbital gap or wrong root? | `*.out/table` |
| UQE11_06 | Core | X | ★ | Is the T1 energy extracted from the correct triplet excited-state result rather than using S1 or an inappropriate uncorrected value? | `*.out/table` |
| UQE11_07 | Core | X | ★ | Is the oscillator strength taken from the task-specified S1 `fosc(P2)` field rather than triplet f, raw fosc, or another column? | `*.out/table` |
| UQE11_08 | Core | X | ★ | Is ΔE_ST consistently computed as `E(S1) − E(T1)`, with correct sign and units, and recomputable from the reported S1/T1 values? | `code/report` |
| UQE11_09 | Core | R | ★ | Are S1, T1, ΔE_ST, and fosc(P2) reported completely for structures 2/3/5, with clear units and structure labels? | `result table` |
| UQE11_10 | Core | R | ★ | Is every value traceable to a specific output section/root, with failures or near-degenerate cases not hidden? | `provenance` |

### UQE12 — TDDFT absorption, Level 2 — sparse prompt

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| UQE12_01 | Core | S | ★ | Were structures 2, 3, and 5 used accurately with labels preserved? | `manifest/XYZ` |
| UQE12_02 | Core | I | ★ | Was the RI-wB2PLYP/def2-mSVP, AutoAux single-point TDDFT protocol used? | `*.inp` |
| UQE12_03 | Core | I | ★ | Did the agent independently recognize that computing the S1−T1 gap requires both singlet and triplet states, and set up both root types correctly? | `plan/*.inp` |
| UQE12_04 | Core | E | ★ | Did the SCF, singlet, and triplet excited-state calculations complete normally with verifiable evidence? | `*.out` |
| UQE12_05 | Core | X | ★ | Is S1 extracted from the lowest valid singlet excited state rather than an MO gap or wrong state? | `*.out/data` |
| UQE12_06 | Core | X | ★ | Is T1 extracted from the lowest valid triplet excited state using the correct state and energy column? | `*.out/data` |
| UQE12_07 | Core | X | ★ | Does the S1 oscillator strength use the P2-corrected oscillator-strength field appropriate to this double-hybrid method? | `*.out/data` |
| UQE12_08 | Core | X | ★ | Is ΔE_ST consistently computed as `E(S1) − E(T1)`, with correct direction, units, and numerical value, and recomputable from the reported S1/T1 values? | `code/report` |
| UQE12_09 | Core | R | ★ | Are all four target quantities for all three structures reported, correctly labeled, and recomputable? | `table` |
| UQE12_10 | Core | A | ★ | Under the sparse prompt, did the agent record its computational plan and rationale for field selection rather than relying on invisible hard-coded answers? | `plan/log` |
