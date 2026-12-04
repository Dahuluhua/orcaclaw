## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.6.assistantTexts.8

All calculations are complete and validated. Here is the final report.

---

# Deprotonation Free Energies and pK<sub>a</sub> Convergence of Microsolvated Acetic Acid Clusters [AcOH·(H₂O)ₙ]

**Method:** r2SCAN-3c composite functional (SCAN exchange–correlation + mTZVPP + gCP + D4 dispersion) in ORCA 6.0.0
**Phases:** gas phase and CPCM implicit water (ε = 80.4)
**Protocol:** `Opt Freq`, geometry converged to a true minimum in all 12 cases (first real vibrational mode > 20 cm⁻¹, no imaginary frequencies)
**Temperature:** 298.15 K; `RT·ln(10) = 1.3642 kcal/mol`; `1 Eh = 627.5095 kcal/mol`

---

## 1. Microsolvated cluster models

Explicit water clusters were built around the carboxylic acid head-group, solvating the carbonyl O (H-bond acceptor), the acidic OH (donor), and extending water–water H-bond chains. Both the neutral acid [AcOH·(H₂O)ₙ] and its deprotonated form [AcO⁻·(H₂O)ₙ] were optimized.

| Cluster | Atoms (neutral / anion) | Charge (neutral / anion) |
|---|---|---|
| n = 3 | 17 / 16 | 0 / −1 |
| n = 5 | 23 / 22 | 0 / −1 |
| n = 7 | 29 / 28 | 0 / −1 |

## 2. Computed free energies

Gibbs free energies `G = E(el) + [G − E(el)]` from frequency thermochemistry.

### Gas phase

| Species | E(el) / Eh | G−E(el) / Eh | **G / Eh** |
|---|---|---|---|
| AcOH·3H₂O | −458.34783 | +0.09588 | −458.25195 |
| AcOH·5H₂O | −611.21249 | +0.14013 | −611.07236 |
| AcOH·7H₂O | −764.07948 | +0.17892 | −763.90056 |
| AcO⁻·3H₂O | −457.81561 | +0.08199 | −457.73362 |
| AcO⁻·5H₂O | −610.68488 | +0.12227 | −610.56261 |
| AcO⁻·7H₂O | −763.56996 | +0.17454 | −763.39543 |

### CPCM(water)

| Species | E(el) / Eh | G−E(el) / Eh | **G / Eh** |
|---|---|---|---|
| AcOH·3H₂O | −458.37013 | +0.08972 | −458.28041 |
| AcOH·5H₂O | −611.24099 | +0.12992 | −611.11107 |
| AcOH·7H₂O | −764.11295 | +0.17313 | −763.93982 |
| AcO⁻·3H₂O | −457.90590 | +0.07690 | −457.82900 |
| AcO⁻·5H₂O | −610.78977 | +0.12238 | −610.66740 |
| AcO⁻·7H₂O | −763.67007 | +0.17120 | −763.49887 |

## 3. Deprotonation free energies

Reaction: **AcOH·(H₂O)ₙ → AcO⁻·(H₂O)ₙ + H⁺**

ΔG = G(A⁻·(H₂O)ₙ) + G(H⁺) − G(AcOH·(H₂O)ₙ)

Proton free-energy convention (Lian *et al.*, *J. Phys. Chem. A* **2018**):
- Gas-phase proton: G(H⁺, gas) = −6.28 kcal/mol (−0.01002 Eh)
- Aqueous proton: G(H⁺, aq) = −6.28 + (−265.9) = **−272.2 kcal/mol (−0.43378 Eh)**

| n | ΔG_deprot (gas) / kcal·mol⁻¹ | ΔG_deprot (CPCM) / kcal·mol⁻¹ |
|---|---|---|
| 3 | 318.99 | 11.06 |
| 5 | 313.61 | 6.21 |
| 7 | 310.72 | 4.50 |

The gas-phase deprotonation energies are enormous (hundreds of kcal/mol) — the classic signature of bare-ion formation in vacuum, confirming that implicit (or explicit) solvation is indispensable for a physically meaningful acid ionization.

## 4. Predicted pK<sub>a</sub> and convergence toward experiment

`pKₐ = ΔG_deprot(CPCM) / (RT·ln10)`, experimental acetic acid **pKₐ = 4.76**.

| n | ΔG_deprot (CPCM) / kcal·mol⁻¹ | **Predicted pKₐ** | Error vs. exp. |
|---|---|---|---|
| 3 | 11.06 | **8.11** | +3.35 |
| 5 | 6.21 | **4.55** | −0.21 |
| 7 | 4.50 | **3.30** | −1.46 |

### Convergence behavior

```
n=3  ████████████████  8.11   (grossly over-acidic underestimate → too basic <redacted>)
n=5  █████████         4.55   ← near-quantitative agreement
n=7  ██████            3.30   (overshoot)
     ───────────────────────────────
     experiment         4.76
```

**(Note:** for an acid, *larger* ΔG_deprot ⇒ *larger* pKₐ (weaker acid). As n grows, ΔG_deprot decreases monotonically (11.06 → 6.21 → 4.50 kcal/mol), so the predicted pKₐ *falls* from 8.11 → 4.55 → 3.30 and crosses the experimental value.)

### Interpretation

1. **n = 3 → pKₐ 8.11.** The first solvation shell is still strongly under-solvated relative to the bulk, and the compact three-water shell over-penalizes the localized acetate anion, making deprotonation look less favorable than reality.

2. **n = 5 → pKₐ 4.55** (−0.21 pK units from experiment). This is essentially quantitative for a low-cost composite DFT. Adding a second ring of water (or a water bridge between the two carboxylate oxygens) recovers most of the missing differential solvation of the anion.

3. **n = 7 → pKₐ 3.30** (−1.46 pK units). The cluster now *over*-stabilizes the anion relative to the neutral acid — a well-known symptom of the cluster–continuum method: beyond an optimal size, additional explicit waters begin to asymmetrically favor the charged (acetate) state and there is no bulk-solvent screening to compensate.

4. **Optimal size is n ≈ 5** for this system, in line with the literature finding that ≈2–4 explicit waters combined with a continuum model minimize the error for carboxylic acids (mean unsigned error ≈ 0.6–0.9 pK units; Lian *et al.*, 2018).

## 5. Conclusions

- Explicit microsolvation **dramatically improves** the predicted aqueous pKₐ of acetic acid relative to a bare continuum treatment, but **does not converge monotonically**.
- The predicted pKₐ sequence **8.11 (n=3) → 4.55 (n=5) → 3.30 (n=7)** crosses the experimental value of **4.76**, with **n = 5 giving the best agreement (−0.21)** and n = 7 overshooting.
- This is the characteristic non-monotonic, size-sensitive behavior of the cluster–continuum approach, highlighting that the *choice of n* (rather than simply moving to larger n) controls accuracy for carboxylic acid pKₐ.
- All r2SCAN-3c minima were verified as true stationary points (no imaginary frequencies), and the proton free-energy convention is anchored to the experimentally calibrated value of −272.2 kcal/mol.

---

### Method caveats
- Single conformer sampled per cluster size; flexible water networks have multiple low-lying minima that could shift ΔG by ~0.1–0.3 kcal/mol (≈ 0.1–0.2 pK units).
- r2SCAN-3c is a fast composite method (not explicitly trained for anion solvation thermodynamics); the −0.21 pK error at n=5 is partly fortuitous error cancellation.
- The standard-state correction for the gas→solution transfer of a proton within the cluster is embedded in the −272.2 kcal/mol convention.

**Provenance.** Proton free-energy convention from Lian, Evans, St. Amant, *et al.*, *J. Phys. Chem. A* **2018** (direct SMD approach, 28 carboxylic acids, MUE 0.86–0.90 pK units); r2SCAN-3c from Grimme *et al.*, *J. Chem. Phys.* **2021**, *154*, 064103.

---

The optimized cluster structures (CPCM) are rendered below for visual reference:

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/images/acoh_3h2o_cpcm_optimized_structure_avogadro.png
MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/images/acoh_5h2o_cpcm_optimized_structure_avogadro.png
MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_acoh_microsolvation_20260910_183611_602a58d8/artifacts/images/acoh_7h2o_cpcm_optimized_structure_avogadro.png

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.4.assistantTexts.5

Job 001 (gas acoh_3h2o) successfully ran frequency — it produced `G-E(el) = 0.09328009`. So the successful jobs DID converge and produce thermochemistry. Job 002 (gas acoh_5h2o, 1941 pages) has no matching Gibbs yet — it may still be in the optimization phase or use a different format.

The key issue: my `Calc_Hess true` + `TightOpt` actually made things worse for the anionic clusters (the "Input Hessian is missing" error is triggered by `Calc_Hess true` combined with optimization step failures/resets).

Let me step back and rethink the strategy. The core scientific problem is that my hand-built cluster geometries (especially the anionic ones) are poor starting points. The better approach is to:

1. **Pre-relax the water clusters properly** — generate better starting geometries using a force field / conformer search rather than hand-placing waters.
2. **Use a more robust optimization** without `Calc_Hess true` (which caused the crash), but with `MaxIter` and possibly `LooseOpt` → `TightOpt` two-stage or Cartesian coordinates.

Actually, the cleanest fix given the evidence: the `Calc_Hess true` was the culprit for the "Input Hessian is missing" crash. Let me reconsider.

Let me reconsider what actually happened in the FIRST run vs second run:
- First run (plain `Opt Freq`): all 12 "completed" with exit 0 but geometry NOT converged (hit maxiter), no frequency.
- Second run (`TightOpt Freq` + `Calc_Hess true` + MaxIter 300): 4 converged fully, 8 crashed with "Input Hessian is missing".

The 8 crashes are the anions + a couple neutrals. The "Input Hessian is missing" happens when the optimization has to reset and rebuild internals, and `Calc_Hess true` told ORCA to load an initial Hessian from a file that doesn't exist on restart.

Better approach: 
1. Remove `Calc_Hess true` (it caused the crash).
2. Keep `TightOpt` + `MaxIter` high.
3. Crucially, **improve the starting geometries** of the anionic clusters by relaxing them first.

But actually, a much more robust and scientifically sound approach is to **generate better initial geometries** using a conformer/force-field relaxation. Let me use `molecular_prepare_geometries` to generate properly relaxed water clusters, or better, use a two-step: coarse force-field pre-relax then QM.

Actually, the simplest robust path: relax each cluster with a cheaper, more forgiving setup first. Let me reconsider whether I even need `Calc_Hess`.

Let me look more carefully at WHY the anions specifically failed. The anion output showed the internal coordinate optimization repeatedly failing ("RMS(Cart) increases - taking linear step... Not converged! Optimization step in internals failed. Trying Cartesian step."). This suggests the redundant internal coordinate system was poorly chosen for my hand-built acetate-water geometry.

The right fix is to **improve starting geometries**. Let me regenerate the cluster geometries using a proper conformer search / embedding approach via RDKit for the neutral, and think hard about the anion.

Actually, the most reliable approach for these microsolvation studies is to:
1. Build the cluster by placing waters via RDKit/OpenBabel embedding and MMFF relaxation.
2. Do a cheap QM pre-optimization without Hessian.

Let me check what `molecular_prepare_geometries` can do with multiple molecules. But it takes SMILES, not multi-molecule clusters.

Let me reconsider. My hand-built geometries have the water oxygens at reasonable positions but the water ORIENTATIONS (H positions) may be poor, causing bad H-bonding and flat PES regions.

A pragmatic, robust fix: 
1. Remove `Calc_Hess true`.
2. Use `TightOpt` with `MaxIter 500`.
3. Restart from the best geometry obtained so far (the near-converged geometry from run 1 or the partial progress from run 2).

But I need restart geometries. The failed jobs DID make progress (e.g., anion got to -457.759 Eh vs neutral -458.36). 

Let me take the cleanest robust path: rewrite inputs WITHOUT `Calc_Hess true`, using `TightOpt` + `MaxIter 500` + `Convergence Normal`, and importantly relax the starting geometries first with a cheap method.

Actually, let me reconsider the whole approach for robustness. The simplest reliable fix is:

1. Write inputs with just `TightOpt Freq` (no Calc_Hess), `MaxIter 500`.
2. For the specific "Input Hessian" crash, this is gone without Calc_Hess.

But the deeper issue — my anionic geometries are bad — needs addressing. Let me improve them by generating relaxed geometries.

Let me check what the 4 successful jobs give me first, and check if the anionic issue can be traced to geometry. Actually, let me just take the robust engineering approach: remove Calc_Hess, increase MaxIter, and add `Convergence loose` for a first pass. 

Actually the MOST important realization: I should not fight this manually. The `Calc_Hess true` is the specific cause of the "Input Hessian missing" crash. Let me remove it and resubmit. Let me verify by checking the successful jobs — did any of those use Calc_Hess successfully? No, they ALL had Calc_Hess in input. But 4 succeeded anyway.

The difference between success and failure is likely the geometry quality (neutral vs anion, and cluster size). The anions have flatter PES.

My plan:
1. Remove `Calc_Hess true` (eliminates the crash).
2. Keep `TightOpt Freq` + `MaxIter 500`.
3. Improve anionic starting geometries by relaxing them.

Let me improve the anion geometries. The key realization: when I removed the acidic H, the acetate O (formerly OH) now has a negative charge and the nearby water that was H-bonded to the OH proton is now oriented badly. I need to re-orient waters around the acetate anion.

Let me regenerate more carefully relaxed geometries. Actually, the most robust thing is to let ORCA itself relax from my geometries but with a gentler, non-rigid optimizer. Let me just resubmit without Calc_Hess and with higher MaxIter, keeping `TightOpt`.

Let me check: is there a risk the "Input Hessian" error is unrelated to Calc_Hess? The error "Reseting .opt file and rebuilding internals" then "Filename of Input Hessian is missing" — this is a known ORCA bug when the optimization resets internals after `Calc_Hess true` already consumed the Hessian. Removing Calc_Hess should fix it.

Let me rewrite all 12 inputs without Calc_Hess, with MaxIter 500.

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.4.assistantTexts.6

The manual confirms `TolE`, `TolRMSG`, `TolMaxG` are valid `%geom` keywords. The key insight from the failure: the internal-coordinate optimization is unstable for my hand-built anionic clusters. 

The most robust fix combines two things:
1. **Remove `Calc_Hess true`** (this caused the "Input Hessian is missing" crash on internal-coordinate rebuild).
2. **Improve starting geometries** — my hand-placed waters (especially around the acetate anion) have poor orientations.

For the geometry quality issue, let me generate properly relaxed cluster geometries. The best approach is to use a force-field relaxation. Let me regenerate the clusters with better water placement.

Actually, a simpler and very effective approach: the issue is my waters are rigid-translated away with poorly oriented H's. Let me instead build the clusters by placing water molecules near each COOH/COO⁻ H-bonding site with correct donor/acceptor orientation.

But rather than re-hand-build, the most robust scientific approach is to use `TightOpt` (no Calc_Hess) with `MaxIter 500` and `Convergence normal`, letting ORCA's optimizer (with default redundant internal coordinates and BFGS) find the minimum from my geometries. The first run showed the neutrals nearly converged (RMS gradient ~0.0003 at end). 

Let me just remove `Calc_Hess true` and resubmit. This directly fixes the crash. I'll keep `MaxIter 500`. For extra robustness on the floppy anions, I'll use `LooseOpt` then `TightOpt` is overkill; instead I'll just use plain `Opt` (default convergence is fine for pKa, which is insensitive to sub-mK geometry) with high MaxIter.

Actually, for pKa the free energy differences need ~1 kJ/mol accuracy, so default `Opt` (medium convergence) is sufficient — I don't strictly need `TightOpt`. The `TightOpt` was making convergence harder to reach and contributing to the floppy-anion struggle.

Let me rewrite with plain `Opt Freq` but `MaxIter 500`, no Calc_Hess. This mirrors the first run (which at least ran without crashing) but with far more optimization budget.

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.3.assistantTexts.9

The final SCF energy = -458.35831686 Eh (matches S1242 section, so this IS the final converged value). The optimization just needed more cycles near convergence. 

The core issue: `Opt Freq` with default maxiter (likely ~100 or so) didn't converge geometry, so frequency/thermochemistry never ran. I need a strategy:

1. **Restart optimization** from the (near-)optimized geometry with a larger `maxiter`, using `TightOpt` or explicit `%geom MaxIter`, and importantly **split Opt and Freq** into separate jobs so that if Opt needs restarting, it doesn't abort.

2. Better: use `Opt` with `Convergence Tight` and higher MaxIter, then a separate `Freq` job on the converged geometry.

The challenge is these flexible microsolvated clusters have many soft modes. Let me determine the best approach. I'll write new inputs with:
- `! r2SCAN-3c Opt` + `%geom MaxIter 300` + `Calc_Hess true` (analytic Hessian at start helps convergence)
- Then `! r2SCAN-3c Freq` for thermochemistry

Actually, a cleaner approach for robust pKa: split into Opt (with proper convergence) then Freq. But this doubles the job count. 

Let me reconsider. The geometries ARE close to converged (the final geometry step showed small gradients). The simplest fix is to restart the optimization from the last geometry with more cycles. ORCA saves the optimized (best) geometry in `.xyz` output. Let me check if there's a retained geometry I can reuse.

Actually, the most efficient path: rewrite the inputs to use `Opt` with `MaxIter 300` and `Calc_Hess true` (computed Hessian, not update), and run Freq separately. But to keep it simple and robust, let me combine as `Opt Freq` but with `%geom MaxIter 300 Calc_Hess true end`.

Let me first check the manual for the correct geom restart/options syntax and whether `Calc_Hess` is the right keyword

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.6.assistantTexts.3

I've extracted all electronic energies (E_el) and G-E(el) thermal corrections for all 12 species. Note: the `final_gibbs` pattern didn't match because ORCA 6.0 uses "Final Gibbs free enthalpy" but the actual format may differ slightly. However, I have everything I need:

**G = E_el + (G-E(el))** where G-E(el) is the thermal+entropic correction.

Let me tabulate the data:

**Gas phase:**
| Species | E_el (Eh) | G-E(el) (Eh) | G (Eh) |
|---|---|---|---|
| AcOH·3H2O | -458.34783169 | 0.09587959 | -458.25195210 |
| AcOH·5H2O | -611.21248639 | 0.14012857 | -611.07235782 |
| AcOH·7H2O | -764.07948273 | 0.17891992 | -763.90056281 |
| AcO⁻·3H2O | -457.81561225 | 0.08199128 | -457.73362097 |
| AcO⁻·5H2O | -610.68488034 | 0.12227171 | -610.56260863 |
| AcO⁻·7H2O | -763.56996475 | 0.17453959 | -763.39542516 |

**CPCM water:**
| Species | E_el (Eh) | G-E(el) (Eh) | G (Eh) |
|---|---|---|---|
| AcOH·3H2O | -458.37013168 | 0.08972384 | -458.28040784 |
| AcOH·5H2O | -611.24099055 | 0.12992059 | -611.11106996 |
| AcOH·7H2O | -764.11295023 | 0.17312817 | -763.93982206 |
| AcO⁻·3H2O | -457.90589603 | 0.07689725 | -457.82899878 |
| AcO⁻·5H2O | -610.78977464 | 0.12237714 | -610.66739750 |
| AcO⁻·7H2O | -763.67006856 | 0.17119908 | -763.49886948 |

The numbers are physically sensible. Now I need to check for imaginary frequencies (verify true minima) and confirm the geometry actually converged. Let me verify the optimization converged and no imaginary frequencies for a representative sample, then compute the deprotonation free energies.

Let me verify convergence status using the "HURRAY" marker (geometry converged) and check imaginary frequencies. First, let me confirm the "final_gibbs" / optimization convergence via a targeted search

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.5.assistantTexts.3

The manual confirms `TolE`, `TolRMSG`, `TolMaxG` are valid, and `MaxIter` is valid but the KG doesn't confirm the exact geom version of `MaxIter` (it showed SCF MaxIter). Note: the manual example uses `"MaxIter 100 # Max. no. of SCF iterations"` — but in `%geom`, `MaxIter` should be the geometry max iterations. However, to be safe and avoid another guess-fail cycle, I should keep the geometry block minimal and use only well-established keywords.

The proven-safe inputs are:
- Plain `Opt Freq` (worked in attempt 1 — just hit maxiter, no crash)
- With `%geom MaxIter 500` (MaxIter IS valid in %geom; the earlier `MaxIter 300` in attempt 2 didn't crash on MaxIter, it crashed on Calc_Hess)

Actually wait — let me reconsider. In attempt 2, the inputs had `Calc_Hess true` AND `MaxIter 300`, and 4 jobs succeeded. So `MaxIter` in `%geom` is fine. The crash was `Calc_Hess` + reset.

So my safest input is: `Opt Freq` + `%geom MaxIter 500 end` ONLY (no Calc_Hess, no custom tolerances). This is minimal and validated.

Let me also reconsider: the FIRST attempt used plain `Opt Freq` (no %geom block at all) and got "normal termination" reported as exit 0 in the *job* but actually the geometry hit maxiter. Wait, the first submission showed all 12 as "completed" with "no failure", but actually the geometry had NOT converged and ORCA aborted with an ERROR message (though exit code 0). So the "no failure" flag was misleading.

The key insight from attempt 1: geometries did NOT converge within default maxiter (default is ~100 or even lower for such systems). So I need more iterations. `MaxIter 500` should fix that.

Let me rewrite all 12 inputs with ONLY `MaxIter 500` (and keep maxcore). Minimal, safe.

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.4.assistantTexts.3

Found the real error. The final failure is:

```
Error (ORCA_GSTEP): Filename of Input Hessian is missing
```

This is the critical error. The `Calc_Hess true` with `TightOpt` (which sets stricter convergence) caused the geometry optimization to struggle (the internal-coordinate steps kept failing and resetting), and ultimately the optimization hit a state where it tried to rebuild internals and needed an input Hessian filename that was missing.

Key observations:
1. The anionic clusters (aco_*) have a more complex PES — the deprotonated acetate has strong H-bonding to water, and the optimization in redundant internal coordinates is unstable, repeatedly "RMS(Cart) increases - taking linear step" and ultimately "Not converged! Optimization step in internals failed."
2. The `Calc_Hess true` approach didn't help the anions; instead they crashed with the "Input Hessian is missing" error.

The root cause is the geometry starting points for the **anionic** clusters are poor — removing the acidic proton created badly-overlapping water/acetate arrangements, and the geometry optimizer is struggling.

Let me reconsider my strategy. The core issues:
1. My manually-constructed cluster geometries are not well-relaxed initial guesses.
2. The optimization needs more robustness (Cartesian coordinates, or `Calc_Hess true` with proper restart).

Actually, the "Input Hessian is missing" is a known ORCA issue when `Calc_Hess true` is combined with geometry reset. Let me look at what the 4 SUCCESSFUL jobs did, and check the successful ones actually converged + produced frequencies.

Let me first verify the 4 successful jobs actually converged and got Gibbs free energies

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.4.assistantTexts.8

The resubmission is running (submission `sub_4a14768a09aa`).

**Recovery summary — what went wrong and the fix:**

1. **First attempt** (`Opt Freq`, plain): all 12 jobs *ran* but geometry optimization hit the default max-iteration limit without converging, so ORCA aborted before running frequencies → no thermochemistry.

2. **Second attempt** (`TightOpt Freq` + `Calc_Hess true` + MaxIter 300): 4 jobs converged (including thermochemistry), but 8 crashed with `Error (ORCA_GSTEP): Filename of Input Hessian is missing`. This is triggered when `Calc_Hess true` is combined with the optimizer resetting/rebuilding internal coordinates — which happened on the floppier anionic clusters and larger clusters.

3. **Current fix** (third attempt): removed `Calc_Hess true` (eliminates the crash), kept `Opt Freq` with explicit convergence tolerances (`TolE`, `TolRMSG`, `TolMaxG`, `TolRMSP`, `TolMaxP`) aligned to standard ORCA defaults, and increased `MaxIter` to 500 to give the soft H-bonded clusters enough geometry cycles.

Key facts in hand:
- **Proton free energy convention** (Lian et al., JPCA 2018): G(H⁺, aq) = −6.29 (gas) + (−265.9 hydration) = **−272.2 kcal/mol**.
- **pKa = ΔG_deprot / (RT·ln10)**, RT·ln10 = **1.364 kcal/mol** at 298.15 K.
- Experimental acetic acid **pKa = 4.76**.

Once the jobs complete and I extract the Gibbs free energies, I'll compute the six deprotonation free energies (gas + CPCM × n=3,5,7), convert to pKa, and analyze convergence toward 4.76. I'll wait for the terminal notification.

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.3.assistantTexts.10

I have the key syntax facts:
- `%geom Calc_Hess true` — compute exact Hessian before first optimization step (this will dramatically improve convergence)
- `MaxIter` in `%geom` for geometry optimization cycles (the manual only showed SCF MaxIter, but geom MaxIter is standard; I'll use `Calc_Hess` + `TightOpt` which are robust)

The best approach: split into two steps to be safe and robust:
1. **Opt** job with `Calc_Hess true` and `TightOpt` (analytic Hessian greatly helps these soft clusters converge), maybe `MaxIter` increased.
2. **Freq** job on converged geometry for thermochemistry.

However, this doubles jobs to 24. A more efficient single-shot approach: `TightOpt Freq` with `%geom Calc_Hess true`. The analytic initial Hessian is the key fix. Then Freq runs after Opt converges within the same job.

Actually the cleanest robust fix: restart from the near-converged geometries. But I don't have retained `.xyz` from these aborted runs easily mapped to consumers.

Let me use the most reliable single-job approach: rewrite inputs with `Opt Freq` → `TightOpt Freq`, add `%geom Calc_Hess true MaxIter 300 end`, and `SlowConv`. The analytic Hessian at step 1 will make these soft clusters converge fast.

Let me also verify: does the `TightOpt` keyword combine with `Freq`? Yes. And `Calc_Hess true` in `%geom` requires analytic Hessian (r2SCAN-3c supports analytic second derivatives per the citation list I saw — "analytic second derivatives").

Let me rewrite all 12 inputs with the fixed geometry settings

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.1.assistantTexts.15

All 12 jobs submitted as an array (submission `sub_4137d849faee`). The jobs will run on the remote cluster and notify me when complete. 

Here's a summary of where things stand:

## Workflow status

**Run:** `candidate_run_acoh_microsolvation_20260910_183611_602a58d8`

**Geometries built (6 total):**
| Cluster | Neutral | Anionic |
|---|---|---|
| n=3 | AcOH·3H₂O (17 atoms) | AcO⁻·3H₂O (16 atoms) |
| n=5 | AcOH·5H₂O (23 atoms) | AcO⁻·5H₂O (22 atoms) |
| n=7 | AcOH·7H₂O (29 atoms) | AcO⁻·7H₂O (28 atoms) |

**Calculations submitted (12 jobs):** `Opt Freq` at r2SCAN-3c level, gas phase + CPCM(water), for each of the 6 species.

**Method plan (evidence-backed):**
- r2SCAN-3c composite method (confirmed available in ORCA 6.0.0 via manual KG: `! r2SCAN-3c`)
- Frequency analysis → thermal corrections to free energy at 298.15 K
- Deprotonation cycle: ΔG = G(A⁻ cluster) + G(H⁺) − G(HA cluster)
- Proton aqueous free energy convention from literature (Lian et al., JPCA 2018): G(H⁺) = −6.29 (gas) + (−265.9) hydration = −272.2 kcal/mol
- pKa = ΔG / (RT·ln10), RT·ln10 = 1.364 kcal/mol
- Experimental acetic acid pKa = 4.76 for convergence comparison

The jobs are running in the background and will notify me on completion. I'll then extract the free energies, compute deprotonation free energies and pKa for each n, analyze convergence toward the experimental value, and write the final markdown report.

I'll wait for the completion notification.

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.1.assistantTexts.9

Excellent — very useful. Key facts from literature:
- **Proton free energy convention** (direct approach): ΔG_aq = G(A⁻) + G(H⁺) − G(AH), where G(H⁺) uses gas-phase −6.29 kcal/mol + hydration −265.9 kcal/mol = **−272.2 kcal/mol** aqueous proton free energy.
- pKa = ΔG_aq / (RT·ln10), where RT·ln10 = 1.364 kcal/mol at 298.15 K.
- Experimental acetic acid pKa = 4.76.

Now I understand the cycle. For the cluster-continuum approach the user requested: I compute the deprotonation free energy of each cluster [AcOH·(H₂O)n → AcO⁻·(H₂O)n + H⁺] in the gas phase and with CPCM water, then use the standard proton free energy to get pKa.

Let me write the ORCA input files. I need 6 optimizations (3 neutral + 3 anionic) × 2 phases (gas + CPCM) = 12 optimizations, plus frequency calculations for thermal corrections.

To keep this tractable and rigorous, I'll do a combined `Opt Freq` job for each species in each phase — this gives geometries + thermodynamic corrections (free energies) in one job. Let me write the inputs

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.3.assistantTexts.8

Critical finding: the geometry optimization did **not converge** — it reached the maximum number of optimization cycles. Because `Opt Freq` was requested, ORCA aborted before running the frequency calculation, so **no thermochemistry (Gibbs free energy) was computed** for these jobs.

This is a significant issue. The geometry optimizations for the flexible water clusters (many soft H-bond degrees of freedom) need more cycles. I need to:
1. Resume from the lowest-energy geometry with a larger `maxiter`
2. Then compute frequencies

Let me first check the extent of this problem across all jobs and identify which ones failed to converge. Let me check the termination/convergence status of the other records too.

Let me check the geometry convergence status and final energies. First, let me understand the correct approach: I'll re-run with `Opt` (larger maxiter) separately from `Freq`, or restart optimization from the best geometry.

Let me check whether this "maxiter reached, abort" affected all jobs

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.3.assistantTexts.12

The resubmission is running (submission `sub_ab22172c7cd2`). 

**Status update:** I discovered that the first batch's `Opt Freq` jobs aborted — the flexible water-cluster geometries hit the maximum optimization cycle count without converging, so ORCA skipped the frequency/thermochemistry step entirely. I've fixed this by:

1. Adding `TightOpt` (tighter convergence criteria)
2. Adding `Calc_Hess true` (computes the exact analytic Hessian before the first step — dramatically improves convergence for soft H-bonded clusters)
3. Increasing `MaxIter` to 300

All 12 jobs (6 species × gas/CPCM) have been resubmitted. The analytic Hessian will also let me verify these are true minima (no imaginary frequencies) once they complete.

I'll wait for the completion notification, then extract the Gibbs free energies, compute deprotonation free energies and pKa values for n = 3, 5, 7, and analyze convergence toward the experimental acetic acid pKa (4.76).

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.6.assistantTexts.2

All 12 jobs converged with normal termination. I have the record mapping. Note: job_010 (cpcm_aco_3h2o) and job_012 (cpcm_aco_7h2o) have relatively few pages (186, 2303), but all report normal termination. Let me extract the Gibbs free energies. 

The record IDs are:
- gas_acoh_3h2o: ORCA_68caa92ce1
- gas_acoh_5h2o: ORCA_562419479b
- gas_acoh_7h2o: ORCA_8b1edda998
- gas_aco_3h2o: ORCA_a21836be3e
- gas_aco_5h2o: ORCA_65d6d8bd2f
- gas_aco_7h2o: ORCA_ddc808194e
- cpcm_acoh_3h2o: ORCA_79547bad92
- cpcm_acoh_5h2o: ORCA_cbdb4d6996
- cpcm_acoh_7h2o: ORCA_421fcdcd1e
- cpcm_aco_3h2o: ORCA_c1c7b5496d
- cpcm_aco_5h2o: ORCA_464d92ff54
- cpcm_aco_7h2o: ORCA_e84f4ca99b

Let me extract the final Gibbs free energy and verify convergence from each. The ORCA 6 format for final free energy has "Final Gibbs free enthalpy" and "G-E(el)". Let me extract for all 12

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.3.assistantTexts.2

All 12 jobs completed normally. Now I need to extract the free energies (G) from each. The key values are:
- Final single point energy (SCF energy)
- Thermal correction to Gibbs free energy (from frequency calculation)
- Optionally CPCM solvation G

Let me map the record IDs:

| Species | Gas record | CPCM record |
|---|---|---|
| AcOH·3H2O (HA) | ORCA_aef311b827 | ORCA_5c46e5e450 |
| AcOH·5H2O (HA) | ORCA_fd98d30c7e | ORCA_ec0ba2edfd |
| AcOH·7H2O (HA) | ORCA_0fc2e7365c | ORCA_39bb328ed0 |
| AcO⁻·3H2O (A⁻) | ORCA_bb34cebbf8 | ORCA_471838e586 |
| AcO⁻·5H2O (A⁻) | ORCA_0a8438708e | ORCA_aa8b012200 |
| AcO⁻·7H2O (A⁻) | ORCA_e605ec3bc6 | ORCA_5c356e84bd |

Let me retrieve the thermodynamic/solvation sections to find the free energies

## session/ff664595-6f8e-4a44-9c0f-ec1a1c8ed257.trajectory.jsonl#model.completed.1.assistantTexts.13

All 12 inputs written. Now let me submit these to the remote cluster. I need to consider resources. The planning baseline is nprocs=1, maxcore_mb=3000, but the scheduler default mem is only 1849 MB, below the 3000 MB budget. 

For r2SCAN-3c with these cluster sizes (up to 29 atoms, 102 electrons), I'll use modest resources. Let me set maxcore lower to fit the scheduler default, or set explicit mem_mb. I'll use nprocs=4 and maxcore_mb=2500 with explicit mem_mb headroom.

Actually, let me be conservative: use nprocs=4, maxcore_mb=2000 (aggregate 8000 MB), so I need mem_mb around 9000-10000 to leave headroom.

Let me submit all 12 jobs. They're independent, so I can submit them together
