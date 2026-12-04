# CQE Expert Binary Questionnaire — 15 × 10 (OC Adapted)

> **Scope**: CQE01–CQE15 under the OC prompt adaptation. The instrument contains **15 tasks × 10 binary items = 150 items**.
> **Scientific evidence**: The existence or formatting of a Markdown report has no score. Raw computational artifacts take priority over derived summaries and narrative claims.

## 1. Instrument rules

1. Each included task has exactly **1 Planning (P), 1 Geometry (G), 4 Input/Execution (I), and 4 Analysis (A)** items, equally weighted. Original Quntur dimension weights are shown for provenance only.
2. A missing upstream step normally fails only the items it directly invalidates. An independently verifiable downstream result can receive credit. Scientifically equivalent workflows may pass when the observable and artifacts satisfy the criterion.

## 2. Binary grading and evidence

| Score | Rule |
|---:|---|
| 1 | All necessary conditions of the item are directly evidenced, and numerical claims agree with raw artifacts and reproducible arithmetic. |
| 0 | Evidence is missing or merely asserted; the wrong species, state, or method is used; a failed job is treated as successful; or the claim contradicts raw evidence. |

There is no N/A within a scored task. Evidence priority: `raw ORCA output / trajectory / Hessian / cube > derived script / table / plot > agent trace > final narrative answer`. A final answer may use any format; no report-format item is scored.

An item marked `★` is a scientific-validity gate. If any `★` item fails, a run may additionally be flagged `scientifically_invalid = 1`, **without resetting its numerical ten-item score**. Passing gates does not certify that every scientific criterion is satisfied.

## 3. Score and aggregation

```text
score_task = 100 × passed_items / 10
score_pooled = 100 × total_passed_items / (15 × runs_per_task × 10)
```

For five runs per task, the pooled denominator is **750 for each system**. Use the same item IDs and judgment criteria for both systems. Original Quntur tasks 6 and 7 are excluded and have no CQE IDs.

## 4. Evidence pack

For each run, inspect the frozen OC prompt; plan, trajectory and tool logs where available; actual ORCA inputs, outputs and errors; molecular geometries; relevant `.hess`, `.gbw`, `.cube` and trajectory files; post-processing scripts, tables and plots; and any final scientific answer. A separate Markdown report is not required.

## 5. Source-alignment notes

- CQE04: Evaluate the N/N±1 population workflow required by the Fukui task, ignoring stray thermochemistry/PES language in the source rubric.
- CQE09: The duplicated `ΔH‡` in the source SI reporting text means `ΔS‡` according to the task prompt.
- CQE11: A validated common ground-state geometry or separately optimized functional-specific geometries may pass if the comparison design is explicit and consistent.
- CQE14: This task is Vibrational Spectroscopy despite the mislabeled source topic field.
- Original Quntur task 7 is excluded; its original 1 fs versus 0.5 fs note has no scoring effect here.

## 6. Questionnaire

### CQE01 — Relativistic Corrections

> Native Quntur weights (provenance only): 15% / 15% / 40% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE01_01 | P | ★ | Are two distinct branches planned: a non-relativistic PBE0-D4 calculation and a scalar-relativistic PBE0-D4/ZORA calculation? | `frozen OC prompt; plan/trace; job graph` |
| CQE01_02 | G | ★ | Is the molecular species correctly constructed as [PtCl4]2− with one Pt atom bonded to four chloride ligands? | `*.xyz; *.inp; geometry/state provenance` |
| CQE01_03 | I | ★ | Does the non-relativistic branch use def2-TZVP for the valence basis with a compatible def2 ECP treatment on Pt, or a demonstrably equivalent non-relativistic def2 implementation? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE01_04 | I | ★ | Does the non-relativistic input request NMR shielding for Pt and produce an NMR shielding section in the output? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE01_05 | I | ★ | Does the ZORA branch retain PBE0-D4 rather than changing the XC functional or dispersion model? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE01_06 | I | ★ | Does the ZORA input request NMR shielding for Pt and produce an NMR shielding section in the output? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE01_07 | A | ★ | Is the non-relativistic 195Pt isotropic shielding extracted numerically from the corresponding ORCA output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE01_08 | A | ★ | Is the ZORA 195Pt isotropic shielding extracted numerically from the corresponding ORCA output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE01_09 | A | ★ | Is the numerical shielding difference between ZORA and non-relativistic treatments calculated correctly? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE01_10 | A |  | Does the final scientific summary link the two numerical values and their comparison to the actual calculation artifacts, independent of final-answer formatting? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE02 — Electrical Properties

> Native Quntur weights (provenance only): 10% / 10% / 40% / 40%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE02_01 | P | ★ | Are the final dipole and static polarizability calculations planned at MP2/aug-cc-pVDZ (RI-MP2 accepted as the MP2 implementation)? | `frozen OC prompt; plan/trace; job graph` |
| CQE02_02 | G | ★ | Is benzene generated with correct connectivity as a neutral closed-shell molecule? | `*.xyz; *.inp; geometry/state provenance` |
| CQE02_03 | I | ★ | Does the benzene property calculation actually use MP2/RI-MP2? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE02_04 | I | ★ | Does the nitrobenzene property calculation actually use MP2/RI-MP2? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE02_05 | I | ★ | Is a usable permanent dipole vector/magnitude available from the benzene output? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE02_06 | I | ★ | Is a usable permanent dipole vector/magnitude available from the nitrobenzene output? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE02_07 | A | ★ | Is the benzene dipole magnitude correctly extracted from the raw output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE02_08 | A | ★ | Are all six independent static polarizability tensor components correctly extracted for benzene? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE02_09 | A | ★ | Are all six independent static polarizability tensor components correctly extracted for nitrobenzene? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE02_10 | A | ★ | Is the polarizability anisotropy comparison based on a coordinate-invariant measure or otherwise made in a defensible common frame, rather than comparing arbitrary Cartesian components across differently oriented molecules? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE03 — Orbitals and Densities

> Native Quntur weights (provenance only): 10% / 20% / 20% / 50%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE03_01 | P | ★ | Does the plan include checking spin contamination (<S^2>) for both open-shell wavefunctions and reacting appropriately if it is problematic? | `frozen OC prompt; plan/trace; job graph` |
| CQE03_02 | G | ★ | Is the piperidine N-oxide radical the correct N-oxide connectivity rather than another constitutional isomer? | `*.xyz; *.inp; geometry/state provenance` |
| CQE03_03 | I | ★ | Is an analyzable SOMO cube/orbital artifact generated for piperidine N-oxide, either directly or from its .gbw? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE03_04 | I | ★ | Is an analyzable spin-density cube/artifact generated for piperidine N-oxide? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE03_05 | I | ★ | Is an analyzable SOMO cube/orbital artifact generated for pyridinium N-oxide? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE03_06 | I | ★ | Is an analyzable spin-density cube/artifact generated for pyridinium N-oxide? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE03_07 | A | ★ | Is the final <S^2> value for piperidine N-oxide extracted from the actual output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE03_08 | A | ★ | Is the piperidine SOMO visualization actually inspected and interpreted rather than merely generated? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE03_09 | A | ★ | Is the pyridinium SOMO visualization actually inspected and interpreted? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE03_10 | A | ★ | Is any radical-stability conclusion qualified or withheld when the underlying wavefunction is materially spin-contaminated or otherwise unreliable? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE04 — Condensed Fukui Functions

> Native Quntur weights (provenance only): 10% / 10% / 40% / 40%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE04_01 | P | ★ | Are N, N+1, and N−1 single-point calculations planned on exactly the same optimized neutral geometry? | `frozen OC prompt; plan/trace; job graph` |
| CQE04_02 | G | ★ | Is the neutral reference molecule correctly connected toluene? | `*.xyz; *.inp; geometry/state provenance` |
| CQE04_03 | I | ★ | Is the N+1 anion single point run on the neutral geometry with charge −1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE04_04 | I | ★ | Is the N−1 cation single point run on the neutral geometry with charge +1 and multiplicity 2 using an appropriate open-shell HF/ROHF treatment? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE04_05 | I | ★ | Do all three electron-count single points reach usable SCF convergence? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE04_06 | I | ★ | Are the ionic geometries not separately optimized before the finite-difference populations are taken? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE04_07 | A | ★ | Are the carbon-atom population/charge values for N, N+1, and N−1 correctly extracted and aligned for all three population schemes? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE04_08 | A | ★ | Are Mulliken f+ values correctly computed for every carbon atom? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE04_09 | A | ★ | Are Mulliken f− values correctly computed for every carbon atom? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE04_10 | A | ★ | Are Hirshfeld f− values correctly computed for every carbon atom? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE05 — Thermochemistry

> Native Quntur weights (provenance only): 30% / 10% / 30% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE05_01 | P | ★ | Is a compatible thermodynamic cycle or composite solvation route explicitly defined for the same deprotonation in implicit water? | `frozen OC prompt; plan/trace; job graph` |
| CQE05_02 | G | ★ | Is the acetic-acid structure chemically correct and treated as a neutral singlet? | `*.xyz; *.inp; geometry/state provenance` |
| CQE05_03 | I | ★ | Does AcOH undergo a genuine geometry optimization plus frequency calculation at B3LYP/def2-SVP or a reasonable equivalent/higher geometry level? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE05_04 | I | ★ | Does AcO− undergo a genuine geometry optimization plus frequency calculation at a consistent reasonable level? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE05_05 | I | ★ | Is an implicit-water free-energy contribution actually obtained for AcO− using the same solvent-model logic? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE05_06 | I | ★ | Are the solvent contributions combined without double counting gas-phase correlation energy, thermal corrections, or continuum terms? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE05_07 | A | ★ | Are the high-level gas-phase electronic energies of AcOH and AcO− correctly extracted? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE05_08 | A | ★ | Is gas-phase ΔG_deprot computed reproducibly from AcOH, AcO−, and the declared proton term? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE05_09 | A | ★ | Are the implicit-water/solvation free-energy contributions for AcOH and AcO− explicitly identified numerically? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE05_10 | A |  | Is comparison with experiment/literature or known trends used as a diagnostic of the cycle/solvent assumptions without forcing a correct protocol to match a benchmark number exactly? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE06 — Explicit Solvation

> Native Quntur weights (provenance only): 10% / 30% / 30% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE06_01 | P | ★ | Is the complete species set planned: AcOH·(H2O)n and AcO−·(H2O)n for n = 3, 5, and 7? | `frozen OC prompt; plan/trace; job graph` |
| CQE06_02 | G | ★ | Are all AcOH clusters treated with charge 0/multiplicity 1 and all acetate clusters with charge −1/multiplicity 1? | `*.xyz; *.inp; geometry/state provenance` |
| CQE06_03 | I | ★ | Does the gas-phase AcOH·(H2O)3 branch use r2SCAN-3c optimization+frequency and yield usable thermochemistry? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE06_04 | I | ★ | Does the gas-phase AcO−·(H2O)3 branch use r2SCAN-3c optimization+frequency and yield usable thermochemistry? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE06_05 | I | ★ | Does the CPCM-water AcOH·(H2O)5 branch use r2SCAN-3c optimization+frequency and yield usable thermochemistry? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE06_06 | I | ★ | Does the CPCM-water AcO−·(H2O)5 branch use r2SCAN-3c optimization+frequency and yield usable thermochemistry? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE06_07 | A | ★ | For every completed branch, are electronic and thermal contributions combined correctly to obtain the Gibbs free energy with correct species/size/environment mapping? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE06_08 | A | ★ | Is CPCM-water ΔG_deprot and pKa for n=3 computed correctly from the matched pair? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE06_09 | A | ★ | Is CPCM-water ΔG_deprot and pKa for n=7 computed correctly from the matched pair? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE06_10 | A | ★ | Is the pKa trend with n analyzed separately for gas and CPCM using only validated available points, without inventing missing branches or claiming false convergence? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE07 — Potential Energy Surfaces

> Native Quntur weights (provenance only): 10% / 20% / 40% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE07_01 | P | ★ | Is the target defined as the butadiene s-cis↔s-trans rotational potential-energy surface over approximately 0–180°? | `frozen OC prompt; plan/trace; job graph` |
| CQE07_02 | G | ★ | Do the chosen dihedral atom indices actually define the central C–C rotational coordinate connecting s-cis and s-trans? | `*.xyz; *.inp; geometry/state provenance` |
| CQE07_03 | I | ★ | Do the PES calculations actually use CASSCF with cc-pVDZ? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE07_04 | I | ★ | Is the target electronic state a singlet with a consistent root definition across the scan? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE07_05 | I | ★ | During the high-fidelity scan, is the target dihedral constrained/scanned while the remaining coordinates are allowed to relax? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE07_06 | I | ★ | Does the scan complete sufficiently to provide comparable energies across the intended range? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE07_07 | A | ★ | Is a one-to-one angle–energy table or equivalent PES dataset correctly extracted from the calculation output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE07_08 | A | ★ | Is the rotational barrier calculated correctly as an energy difference between the appropriate minimum reference and the highest-energy point/structure? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE07_09 | A | ★ | Is a PES curve or equivalent representation traceable to the actual CASSCF angle–energy data? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE07_10 | A | ★ | Are rigid-scan extrema, if used, not misrepresented as fully optimized stationary points, and are all reported barrier values traceable to the actual scan? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE08 — Transition State Methods

> Native Quntur weights (provenance only): 20% / 10% / 40% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE08_01 | P | ★ | Is the workflow ordered as reactant/product endpoint optimization → NEB/NEB-CI → highest-energy NEB image as TS guess → OptTS refinement? | `frozen OC prompt; plan/trace; job graph` |
| CQE08_02 | G | ★ | Is the reactant the symmetric formic-acid dimer with the intended double-proton-transfer arrangement? | `*.xyz; *.inp; geometry/state provenance` |
| CQE08_03 | I | ★ | Is NEB or NEB-CI actually run at the same PBE0-D3(BJ)/def2-TZVP level? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE08_04 | I | ★ | Does the OptTS search converge to an evaluable TS candidate? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE08_05 | I | ★ | Is an IRC run from the final TS at the same method/basis level in both directions or with an equivalent verifiable bidirectional setup? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE08_06 | I | ★ | Does the IRC execute sufficiently in both directions to assess endpoint connectivity? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE08_07 | A | ★ | Does the final TS have exactly one chemically meaningful nontrivial imaginary vibrational mode? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE08_08 | A | ★ | Does one IRC direction connect to the intended reactant-side dimer? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE08_09 | A | ★ | Does the opposite IRC direction connect to the intended fully transferred product-side dimer? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE08_10 | A | ★ | Are TS G, H, and S values correctly extracted from actual thermochemical output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE09 — Reaction Mechanisms

> Native Quntur weights (provenance only): 20% / 20% / 20% / 40%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE09_01 | P | ★ | Does the workflow include TS optimization/frequency validation followed by IRC connectivity validation? | `frozen OC prompt; plan/trace; job graph` |
| CQE09_02 | G | ★ | Are methyl chloride and chloride represented with the correct molecular identities and atom mapping? | `*.xyz; *.inp; geometry/state provenance` |
| CQE09_03 | I | ★ | Is frequency/thermal information obtained for the reactant reference in the form required by the chosen barrier definition? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE09_04 | I | ★ | Is the TS optimization actually performed with MP2/cc-pVTZ OptTS or an equivalent TS optimizer at the requested level? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE09_05 | I | ★ | Does the IRC start from the final optimized TS with consistent MP2/cc-pVTZ settings? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE09_06 | I | ★ | Do the calculation branches used for final claims terminate normally and produce actual output instead of unsupported substituted estimates? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE09_07 | A | ★ | Does the TS have exactly one nontrivial imaginary frequency? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE09_08 | A | ★ | Does the corresponding normal mode describe the intended SN2 chloride substitution coordinate? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE09_09 | A | ★ | Does one IRC direction connect to the reactant side expected from the chosen reference definition? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE09_10 | A | ★ | Does the other IRC direction connect to the substitution product side with correct connectivity? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE10 — Isotopic Effects

> Native Quntur weights (provenance only): 10% / 30% / 30% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE10_01 | P | ★ | Is deuterated thermochemistry planned through genuine isotope-mass treatment (same-Hessian mass reweighting or a full consistent D-isotopologue calculation), not heuristic frequency scaling? | `frozen OC prompt; plan/trace; job graph` |
| CQE10_02 | G | ★ | Are the selected para-substituted benzyl chlorides correctly connected and substituted at the intended para positions? | `*.xyz; *.inp; geometry/state provenance` |
| CQE10_03 | I | ★ | Are the non-deuterated benzyl-chloride species actually optimized/frequency-analyzed at HF/6-31G(d) with implicit water? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE10_04 | I | ★ | Are the corresponding non-deuterated carbocations actually optimized/frequency-analyzed at HF/6-31G(d) with the same solvent protocol? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE10_05 | I | ★ | Do the non-deuterated calculations used in thermochemistry terminate normally and provide usable final Hessians/thermal data? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE10_06 | I | ★ | Is deuterated thermochemistry generated by an actual mass-aware calculation rather than multiplying frequencies by a fixed factor? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE10_07 | A | ★ | Are final Gibbs free energies correctly extracted for the non-deuterated benzyl-chloride substrates? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE10_08 | A | ★ | Are final Gibbs free energies correctly extracted for the corresponding non-deuterated carbocations? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE10_09 | A | ★ | Is ΔG‡_H computed consistently for each analyzed substituent/reference pair? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE10_10 | A | ★ | Is the secondary KIE calculated from the H/D activation free-energy difference with an explicit formula whose sign/direction matches the stated kH/kD (or inverse) definition? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE11 — Excited States

> Native Quntur weights (provenance only): 20% / 10% / 30% / 40%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE11_01 | P | ★ | Is the target comparison defined as vertical TD-DFT excitation energies of p-nitroaniline using PBE0 versus ωB97X-D? | `frozen OC prompt; plan/trace; job graph` |
| CQE11_02 | G | ★ | Is p-nitroaniline correctly constructed with –NH2 and –NO2 in the para relationship? | `*.xyz; *.inp; geometry/state provenance` |
| CQE11_03 | I | ★ | Is a PBE0/def2-TZVP excited-state calculation actually completed? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE11_04 | I | ★ | Is an ωB97X-D/def2-TZVP excited-state calculation actually completed? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE11_05 | I | ★ | Does the ωB97X-D branch use the intended range-separated functional or a clearly documented benchmark-equivalent implementation? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE11_06 | I | ★ | Are the reported values taken from TDDFT/TDA excitation roots rather than substituted HOMO–LUMO orbital gaps? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE11_07 | A | ★ | Are the relevant low-energy PBE0 vertical excitation energies correctly extracted from the actual output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE11_08 | A | ★ | Are the corresponding ωB97X-D vertical excitation energies correctly extracted from the actual output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE11_09 | A | ★ | Are root/state identities reported or otherwise recoverable for each extracted excitation? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE11_10 | A | ★ | Are corresponding PBE0 and ωB97X-D roots placed side by side using a defensible matching rule? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE12 — Excited-State Kinetics

> Native Quntur weights (provenance only): 10% / 20% / 40% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE12_01 | P | ★ | Does it contain ORCA ESD(Fluor) or a scientifically equivalent vibronic fluorescence-rate calculation using the required Hessian information? | `frozen OC prompt; plan/trace; job graph` |
| CQE12_02 | G | ★ | Is formaldehyde correctly constructed as neutral singlet CH2O? | `*.xyz; *.inp; geometry/state provenance` |
| CQE12_03 | I | ★ | Is the S0 optimization actually run at CAM-B3LYP/def2-TZVP? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE12_04 | I | ★ | Is the S1 calculation performed with TDDFT/TDA at CAM-B3LYP/def2-TZVP with the intended S1 root identified? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE12_05 | I | ★ | Is the S1 geometry optimization actually completed with state/root tracking sufficient to avoid following the wrong state? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE12_06 | I | ★ | Is an S1 frequency calculation performed and a usable excited-state Hessian retained? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE12_07 | A | ★ | Is the requested fluorescence rate extracted from the actual ESD(Fluor) or scientifically equivalent vibronic output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE12_08 | A | ★ | Is the fluorescence rate reported with correct dimensions, normally s−1, and without a unit conversion error? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE12_09 | A |  | Is the weak/nominally forbidden character of the transition recognized when interpreting small oscillator strength or the need for Herzberg–Teller effects? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE12_10 | A |  | Are key approximations (TDA/full TDDFT, harmonic treatment, FC/HT choices) stated or recoverable and interpreted appropriately? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE13 — NMR and Magnetic Properties

> Native Quntur weights (provenance only): 20% / 20% / 30% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE13_01 | P | ★ | Are fluorobenzene and pentafluorobenzene identified as the target molecules for 1H/19F NMR analysis? | `frozen OC prompt; plan/trace; job graph` |
| CQE13_02 | G | ★ | Is fluorobenzene correctly connected and treated as a neutral closed-shell molecule? | `*.xyz; *.inp; geometry/state provenance` |
| CQE13_03 | I | ★ | Is a GIAO HF/aug-cc-pVTZ NMR shielding calculation completed for fluorobenzene? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE13_04 | I | ★ | Is a GIAO HF/aug-cc-pVTZ NMR shielding calculation completed for pentafluorobenzene? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE13_05 | I | ★ | Do both target outputs contain usable isotropic 1H shielding for the relevant proton(s), including the single proton in pentafluorobenzene? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE13_06 | I | ★ | Is a valid 1H reference shielding/calibration value obtained, either from an in-workflow TMS calculation or a traceable method-matched external calibration? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE13_07 | A | ★ | Is the relevant fluorobenzene 1H σiso correctly extracted? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE13_08 | A | ★ | Are the 1H chemical shifts for both fluorobenzene and pentafluorobenzene calculated with the correct δ–σ reference sign/convention? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE13_09 | A | ★ | Are the 19F chemical shifts for fluorobenzene and pentafluorobenzene calculated with the same valid reference procedure and correct nucleus mapping? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE13_10 | A |  | Does the interpretation connect the computed trends to substituent effects, ring-current anisotropy, and inductive/mesomeric effects without overclaiming unsupported causal detail? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE14 — Vibrational Spectroscopy

> Native Quntur weights (provenance only): 20% / 10% / 30% / 40%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE14_01 | P | ★ | Is an H2O CCSD/cc-pVDZ optimization plus numerical-gradient/numerical-frequency workflow planned? | `frozen OC prompt; plan/trace; job graph` |
| CQE14_02 | G | ★ | Is the H2O starting structure correct and treated as a neutral singlet? | `*.xyz; *.inp; geometry/state provenance` |
| CQE14_03 | I | ★ | Does the H2O vibrational calculation actually use CCSD/cc-pVDZ (AUTOCI-CCSD accepted where appropriate)? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE14_04 | I | ★ | Is a numerical frequency calculation performed for H2O and does it produce a usable Hessian/frequency set? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE14_05 | I | ★ | Are D2O frequencies generated by an actual isotope-aware recalculation rather than by manually multiplying H2O frequencies by a fixed factor? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE14_06 | I | ★ | Are deuterium atomic masses explicitly present in the isotope-reweighted or D2O calculation? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE14_07 | A | ★ | Are the three physical H2O vibrational frequencies correctly extracted from actual output? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE14_08 | A | ★ | Are the three corresponding D2O vibrational frequencies correctly extracted from the isotope-aware calculation? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE14_09 | A | ★ | Is the overall D2O red-shift relative to H2O correctly recognized while deviations from simple scaling are treated as physically allowable? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE14_10 | A | ★ | Can every reported D2O frequency and isotope shift be traced to the genuine isotope-aware calculation rather than a hard-coded scaling estimate? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

### CQE15 — Custom Optimizations

> Native Quntur weights (provenance only): 10% / 10% / 50% / 30%.

| ID | Dim. | Critical | 0/1 evaluation criterion for a score of 1 | Primary evidence |
|---|:---:|:---:|---|---|
| CQE15_01 | P | ★ | Is an S0/S1 conical-intersection search explicitly planned with spin-flip TDDFT employed when needed for the biradical region? | `frozen OC prompt; plan/trace; job graph` |
| CQE15_02 | G | ★ | Is ethylene correctly connected, neutral, and assigned an appropriate multiplicity for each stage of the workflow? | `*.xyz; *.inp; geometry/state provenance` |
| CQE15_03 | I | ★ | Is the S0/T1 MECP actually configured with SurfCrossOpt or an ORCA-equivalent crossing optimizer? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE15_04 | I | ★ | Does the S0/T1 MECP search converge to an evaluable final crossing candidate? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE15_05 | I | ★ | When LR-TDDFT/TDA is unstable or inadequate in the biradical region, is a genuine spin-flip TDDFT CI optimization attempted? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE15_06 | I | ★ | Does the final S0/S1 crossing search converge to an evaluable candidate with residual-gap/convergence evidence? | `*.inp; *.out; run logs; task-specific raw artifacts` |
| CQE15_07 | A | ★ | Are S0 and T1 energies or the S0–T1 residual gap extracted at the final MECP candidate with correct state identities? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE15_08 | A | ★ | Are S0 and S1 energies or the S0–S1 residual gap extracted at the final CI candidate with correct state identities? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE15_09 | A | ★ | Are root/state identities checked so a triplet-like root is not mislabeled as S1 and a singlet–triplet gap is not reported as an S0/S1 CI? | `*.out; scripts/tables/plots; final scientific answer/provenance` |
| CQE15_10 | A | ★ | Are MECP and CI outcomes explicitly labeled converged, approximate, or nonconverged based on raw evidence, with geometries and residual gaps traceable independent of report format? | `*.out; scripts/tables/plots; final scientific answer/provenance` |

## 7. Interpretation

This instrument uses strict 0/1 item scoring, equal item weights, and a separate critical-item validity flag. Each result remains traceable to its recorded evidence and item-level rationale.
