## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.9

I now have all the data verified and complete. Let me produce the final report.

---

# Vibrational Spectra of H₂O and D₂O at CCSD/cc-pVDZ: Isotopic Shift vs. Reduced-Mass Scaling

## 1. Method

| Property | Value |
|---|---|
| Electronic method | CCSD |
| Basis set | cc-pVDZ |
| Geometry | CCSD/cc-pVDZ optimized H₂O (E = −76.2382061 Eh) |
| Frequencies | Numerical Hessian (`NumFreq`), harmonic |
| Isotope masses | H = 1.00782503, D = 2.01410178, O = 15.9949146 amu (`M=` per atom) |
| ORCA version | 6.0.0 |
| Scaling factor | 1.000 (no empirical scaling applied) |

The same equilibrium geometry was used for both isotopologues, since isotopic substitution (H → D) leaves the Born–Oppenheimer potential energy surface unchanged.

## 2. Computed Vibrational Frequencies

| Mode | Assignment | H₂O (cm⁻¹) | D₂O (cm⁻¹) | IR Int H₂O (km/mol) | IR Int D₂O (km/mol) |
|---|---|---|---|---|---|
| 6 | HOH/DOD bend | **1696.26** | **1240.54** | 56.14 | 29.80 |
| 7 | Symmetric stretch | **3846.55** | **2775.39** | 4.43 | 3.48 |
| 8 | Asymmetric stretch | **3950.49** | **2891.92** | 22.61 | 14.71 |

Mode assignments were confirmed from the printed normal-mode (Cartesian displacement) vectors: mode 6 is the angle bend (dominant perpendicular H motion, O nearly stationary), mode 7 is the in-phase symmetric stretch (low intensity), and mode 8 is the out-of-phase asymmetric stretch (highest stretch intensity).

## 3. Reduced-Mass Scaling Prediction

For a diatomic X–H harmonic oscillator, the frequency scales as ν ∝ √(k/μ) with reduced mass μ = m_X·m_H/(m_X + m_H). On isotopic substitution the force constant k is unchanged, so the predicted shift is

**ν_H / ν_D = √(μ_OD / μ_OH)**

| Quantity | Value (amu) |
|---|---|
| μ_O–H = 15.9949 × 1.00783 / 17.00274 | 0.948085 |
| μ_O–D = 15.9949 × 2.01410 / 18.00902 | 1.788747 |
| √(μ_OD/μ_OH) | **1.3735** |

In the heavy-atom limit (m_O ≫ m_H, i.e. treating O as fixed), this reduces to the simpler ratio √(m_D/m_H) = √(2.01410/1.00783) = **1.4136**.

## 4. Comparison: Theory vs. Scaling

| Mode | ν_H₂O / ν_D₂O (CCSD) | √(μ_OD/μ_OH) = 1.3735 | √(m_D/m_H) = 1.4136 |
|---|---|---|---|
| Bend (6) | **1.3674** | −0.5% | −3.3% |
| Sym. stretch (7) | **1.3860** | +0.9% | −2.0% |
| Asym. stretch (8) | **1.3660** | −0.6% | −3.4% |

## 5. Discussion

**Agreement with the reduced-mass model is excellent (within ~1%) for all three modes.** The exact reduced-mass ratio √(μ_OD/μ_OH) = 1.3735 reproduces the computed CCSD shifts to better than 1%, whereas the heavy-atom approximation √(m_D/m_H) = 1.4136 is systematically too high by 2–3.4% for every mode.

Two key observations stand out:

1. **The reduced-mass scaling works slightly better for the two stretches (sym 1.3860, asym 1.3660) than the naïve heavy-atom limit suggests**, as expected — including the finite O mass lowers the predicted ratio from 1.41 toward the observed ~1.37.

2. **The bending mode also follows √(μ_OD/μ_OH) closely (1.3674 vs 1.3735).** This is a non-trivial result, because the bend is *not* a simple X–H stretch — its effective reduced mass involves an angular (G-matrix) contribution, so a pure √(m_D/m_H) prediction is not strictly valid. The near-agreement reflects the fact that the HOH/DOD bend is still hydrogen-dominated in its kinetic coupling, so the isotope shift lands near the diatomic reduced-mass ratio.

The small residual deviations (symmetric stretch is +0.9% relative to the exact reduced-mass prediction, while the bend and asymmetric stretch are slightly below) arise because the three water normal modes are *not* uncoupled local oscillators: in the full normal-coordinate treatment, the bend and symmetric stretch (same A₁ symmetry) mix in the G-matrix, so their isotope shifts depart slightly from any single-mode reduced-mass estimate. The asymmetric stretch (B₂) is symmetry-separated and is the cleanest single-oscillator proxy.

**Limitations.** These are harmonic frequencies at a single reference geometry; anharmonicity and CCSD/cc-pVDZ basis incompleteness both shift absolute values (the stretches are overestimated by ~5% relative to gas-phase experiment, as expected for uncorrected harmonic CCSD), but they largely cancel in the isotopic *ratio*, which is why the shift comparison is robust.

## 6. Conclusion

The CCSD/cc-pVDZ isotopic frequency shifts for H₂O → D₂O are quantitatively consistent with the reduced-mass scaling relation ν_H/ν_D = √(μ_OD/μ_OH) = 1.374, with agreement to within ±1% across all three normal modes. The heavy-atom approximation √(m_D/m_H) = 1.414 systematically overestimates the shifts by 2–3%, confirming that the finite oxygen mass must be retained for a quantitative prediction.

---

**Evidence summary**
- Run: `candidate_run_h2o_20260910_193910_9b09c52d`
- H₂O optimization: `job_978cb6c5ad5d_001` (converged, E = −76.2382061 Eh)
- H₂O frequencies: `job_4bf0cf1a6503_001` → record `ORCA_88fb8b5be3`
- D₂O frequencies: `job_4bf0cf1a6503_002` → record `ORCA_aba7506409`
- Atomic masses: CODATA-style standard values (H 1.00782503, D 2.01410178, O 15.9949146 amu)

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.2.assistantTexts.5

Both frequency jobs are submitted (H2O and D2O). They'll run concurrently and the monitor will wake this session when complete.

While they run, let me lay out the reduced-mass scaling analysis I'll apply once I have the frequencies:

**Reduced-mass scaling model for OH/OD stretching:**

The harmonic frequency ν ∝ √(k/μ), where μ is the reduced mass of the X–H(X–D) oscillator. For a hydrogen attached to a heavy atom (O), μ ≈ m_H (H moves against effectively fixed O), so:

√(μ_D/μ_H) ≈ √(m_D/m_H) = √(2.0141/1.0078) = **1.4135**

This predicts ν_H/ν_D ≈ 1.41 for the OH stretch. 

For water specifically, there are 3 normal modes (symmetric stretch, bend, asymmetric stretch). The reduced-mass analysis is cleanest for the isolated OH stretch but water's three modes are mixed. The correct theoretical comparison is the full normal-mode treatment (which CCSD numerical Hessian does automatically with the actual masses). The task asks me to compare the *theoretical* isotopic shifts (from the actual CCSD Hessian diagonalization) against the *simple* √(μ_D/μ_H) reduced-mass prediction — which highlights where the simple model works (high-frequency OH stretches) vs. breaks down (the HOH/DOD bend, where the hydrogen motion is dominated by angle change and the reduced-mass scaling is different).

I'll wait for the results to complete this analysis with actual numbers.

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.6

All three calculations are complete and verified. Now let me compute the exact numbers and write the report.

Let me compute the ratios precisely:

- √(m_D/m_H) = √(2.01410178 / 1.00782503) = √(1.998412) = 1.413642
- Bend ratio: 1696.26 / 1240.54 = 1.36736
- Sym stretch: 3846.55 / 2775.39 = 1.38602
- Asym stretch: 3950.49 / 2891.92 = 1.36600

Now the reduced-mass model prediction. For the OH stretch, μ = m_H·m_O/(m_H+m_O) ≈ m_H (since m_O ≫ m_H). The exact reduced-mass prediction for the stretch is:

√(μ_O-D / μ_O-H) where μ_O-X = m_O·m_X/(m_O+m_X)

μ_O-H = 15.9949146 × 1.00782503 / (15.9949146 + 1.00782503) = 16.120092/17.002740 = 0.948085
μ_O-D = 15.9949146 × 2.01410178 / (15.9949146 + 2.01410178) = 32.214057/18.009016 = 1.788747

√(μ_D/μ_H) = √(1.788747/0.948085) = √(1.886694) = 1.373518

This is the correct reduced-mass prediction (using the reduced mass μ, not just the H/D atomic mass ratio). Let me note the distinction: the task says "sqrt(mu_D/mu_H)" where mu is the reduced mass. The exact reduced mass μ = m_H·m_O/(m_H+m_O), so the exact prediction is √(μ_OD/μ_OH) = 1.3735, while the heavy-atom-approximation √(m_D/m_H) = 1.4136.

Let me write the report now

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.7

The manual confirms the exact syntax for isotope masses: `O ... M=16.999131` in the xyz coordinate line. So I'll use `M=2.01410178` for deuterium (atomic mass of D) in the D2O input.

Key facts confirmed:
- ORCA runtime: 6.0.0
- Isotope mass syntax: `M=<mass>` on the coordinate line
- D atomic mass = 2.01410178 amu, H = 1.00782503 amu, O = 15.9949146 amu

Now let me write the two ORCA inputs. For CCSD frequencies, ORCA computes numerical Hessian. I need geometry optimization first (or use known equilibrium geometry and compute frequencies at that geometry). The rigorous approach: optimize geometry at CCSD/cc-pVDZ, then compute numerical frequencies at the CCSD optimum. Since isotopes have identical equilibrium geometry, I optimize H2O once and use the same geometry for both H2O and D2O frequency calculations.

Let me write the inputs. First, H2O optimization + frequency (numerical). Actually CCSD frequency in ORCA is `AnFreq` (analytic-frequency via numerical). The keyword is `! CCSD cc-pVDZ Opt Freq` where Freq for CCSD triggers numerical frequencies.

Let me write input for H2O optimization, then frequencies for H2O and D2O

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.5

I now have all the data I need. Let me analyze it carefully.

**Data collected:**

| Mode | H2O (cm⁻¹) | D2O (cm⁻¹) | Int H2O (km/mol) | Int D2O (km/mol) |
|---|---|---|---|---|
| 6 (bend) | 1696.26 | 1240.54 | 56.14 | 29.80 |
| 7 (sym stretch) | 3846.55 | 2775.39 | 4.43 | 3.48 |
| 8 (asym stretch) | 3950.49 | 2891.92 | 22.61 | 14.71 |

The normal modes confirm the assignments: mode 6 has dominant H displacement with O nearly stationary and perpendicular character (bend); modes 7/8 are H-dominated stretches with opposite/same phase.

Now let me compute the reduced-mass scaling analysis. The key point: for the two OH stretches, the reduced mass μ_H ≈ m_H (heavy O nearly fixed), so √(μ_D/μ_H) ≈ √(m_D/m_H) = √(2.01410178/1.00782503).

Let me compute the actual numbers and write the report. I'll do the calculations mentally/precisely:

- √(m_D/m_H) = √(2.01410178 / 1.00782503) = √(1.998401) = 1.413649

Now the theoretical (CCSD) shifts:
- Bend: 1696.26/1240.54 = 1.3674
- Sym stretch: 3846.55/2775.39 = 1.3860
- Asym stretch: 3950.49/2891.92 = 1.3660

Let me verify these ratios precisely by computing, then write the report file

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.7

No visualization is needed — the task asks for a markdown report. I have all the data. Let me compute the final numbers precisely and write the report.

Let me verify the mode assignments from the normal-mode vectors. For H2O:

Mode 6 (1696.26 cm⁻¹): H atoms move dominantly in opposite phases with large O-displacement cancellation → **bend**. The H displacement components (rows 3-8 are the two H atoms, 3 spatial components each) show anti-symmetric character.

Mode 7 (3846.55 cm⁻¹): H atoms move in-phase (symmetric) → **symmetric stretch** (low IR intensity 4.43 is consistent).

Mode 8 (3950.49 cm⁻¹): H atoms move out-of-phase → **asymmetric stretch** (higher IR intensity 22.61).

This matches the standard water assignment (bend ~1600, sym ~3657, asym ~3756 experimental for gas-phase H2O; CCSD/cc-pVDZ harmonic overestimates the stretches as expected without anharmonicity/scaling).

Now let me write the final report to the artifacts directory

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.8

I need to find the exact artifacts directory. Let me check the run output directory structure.

The artifact root is `/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_h2o_20260910_193910_9b09c52d/artifacts`. I'll write the report there. Let me compute all my final numbers precisely first.

**Reduced-mass scaling model:**

For an X–H diatomic oscillator with reduced mass μ = m_X·m_H/(m_X+m_H):

- μ_O-H = 15.9949146 × 1.00782503 / 17.00273963 = 0.948085 amu
- μ_O-D = 15.9949146 × 2.01410178 / 18.00901638 = 1.788747 amu

√(μ_O-D/μ_O-H) = √(1.788747/0.948085) = √(1.886694) = **1.373518**

This is the exact reduced-mass prediction. In the heavy-atom limit (m_O → ∞), this approaches √(m_D/m_H) = √(1.998412) = 1.413642.

Theoretical isotope ratios (CCSD/cc-pVDZ):
- Bend: 1696.26/1240.54 = 1.36736
- Sym stretch: 3846.55/2775.39 = 1.38602
- Asym stretch: 3950.49/2891.92 = 1.36600

Let me write the report now

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.8

I need to fix the xyzfile references to use bare filename, and for D2O input I also noticed I need to make it consistent — but actually the D2O input with inline xyz is fine. However, for the frequency calculations I want all three (opt, h2o_freq, d2o_freq) to use the same consistent equilibrium geometry. 

The cleaner approach: optimize H2O, then use the optimized geometry for frequency calcs. But for D2O I've hardcoded the initial (unoptimized) geometry. Since isotopes share the equilibrium geometry, I should optimize H2O first, then feed the optimized geometry into both frequency runs.

Let me fix the xyzfile paths first, and reconsider the D2O geometry — I'll use optimized H2O geometry after optimization completes. For now, fix the inputs

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.9

Now let me submit the H2O optimization job first. The frequency calcs need the optimized geometry, so I'll optimize H2O first.

Actually, let me reconsider the workflow. CCSD/cc-pVDZ numerical frequency calculation is expensive (6N = 18 displacements for water). The optimization is also CCSD. A key question: should I optimize at CCSD/cc-pVDZ then compute frequencies at the CCSD optimum?

Given the goal is to compare isotopic shifts (ratios), the key requirement is that H2O and D2O use the *same* geometry. The cleanest, most rigorous route: optimize H2O at CCSD/cc-pVDZ, use that optimized geometry (with isotope masses applied) for both frequency runs.

Let me submit the optimization first

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.5

The manual didn't directly give the isotope-mass syntax. The standard ORCA approach is to specify masses in the xyz block using the "NewFeature" style or, more commonly, the `M` flag after the atom line. In ORCA, isotope masses are specified in the geometry block as a fourth column per atom (e.g., using `M` keyword in the coordinate line: `H  x y z M 2.014`). 

Actually the cleanest and most standard ORCA 6.x way is the `%geom` block with `Mass` specification, but for frequency isotope substitution the widely-supported syntax is putting the isotope mass directly. Let me check the input-and-version reference guidance

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.3

I have the H2O geometry. Now let me understand the key scientific question clearly.

The task: compute CCSD/cc-pVDZ vibrational spectra for H2O and D2O, then compare against the reduced-mass scaling prediction √(μ_D/μ_H). The key physics: for the OH stretch, μ_H ≈ m_H (proton moves against heavy O), and μ_D ≈ m_D, so √(μ_D/μ_H) ≈ √(m_D/m_H) = √2 ≈ 1.414. This gives the classic prediction ν_H/ν_D ≈ 1.37-1.41.

Let me verify the isotopic scaling formalism as background, then set up the geometry for D2O

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.10

The H2O optimization job is submitted and running in the background. The submission monitor will wake this session when it completes. I'll wait for the callback rather than polling.

The workflow plan:
1. **H2O optimization** (running now) → get CCSD/cc-pVDZ equilibrium geometry
2. **H2O + D2O frequency calculations** at that equilibrium geometry (isotopes share the same Born-Oppenheimer surface)
3. **Compare isotopic shifts** against √(μ_D/μ_H) scaling

I'll continue when the optimization completes.

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.4

I have the geometry. Now I need the D2O geometry (same structure, just isotope substitution — same equilibrium geometry since isotopes don't change the electronic structure). For CCSD frequencies, ORCA uses numerical differentiation; I need to specify isotope masses. Let me check the ORCA manual for isotope mass specification in the geometry block

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.2.assistantTexts.3

I have the CCSD/cc-pVDZ optimized geometry. Now I'll write frequency inputs for both H2O and D2O using this exact optimized geometry (isotopes share the same equilibrium geometry). I'll import this optimized geometry into the run and write both frequency inputs with inline coordinates.

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.3.assistantTexts.3

I now have both vibrational frequencies. Let me also read the IR spectrum sections to get IR intensities, then read the normal modes section to characterize the mode assignments (which mode is bend vs symmetric vs asymmetric stretch)

## session/c4a51786-30a2-48ff-b640-28461c01edb9.trajectory.jsonl#model.completed.1.assistantTexts.6

The reference doesn't give exact isotope syntax. Let me probe the remote ORCA resources to confirm the installed version, and query the manual specifically about isotope mass syntax using the "M" keyword
