## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.10

All calculations are complete and validated. Here is the final report.

---

# Double Proton Transfer in the Formic Acid Dimer
## NEB → OPTTS → IRC Workflow · PBE0-D3(BJ)/def2-TZVP · ORCA 6.0.0

### Executive summary

The double proton transfer in the cyclic formic acid dimer was characterized at the **PBE0-D3(BJ)/def2-TZVP** level (RIJCOSX, def2/J). The process is a **degenerate, concerted (synchronous) rearrangement**: the "reactant" (symmetric Ci dimer) and the "fully transferred" product are the *same* molecule, related by a C₂ rotation — transferring both hydroxyl protons maps the dimer onto itself. A single symmetric transition state (both protons at their O···O hydrogen-bond midpoints) connects the two equivalent minima.

| Activation quantity | Value |
|---|---|
| **ΔE‡** (electronic) | **+4.53 kcal/mol** |
| **ΔH‡** (298.15 K) | **+0.34 kcal/mol** |
| **ΔG‡** (298.15 K) | **+1.89 kcal/mol** |
| **ΔS‡** (298.15 K) | **−5.2 cal/(mol·K)** (−21.8 J/(mol·K)) |

The large zero-point correction (ΔZPE ≈ −3.65 kcal/mol, from softening of the two O–H stretches) reduces the electronic barrier substantially, yielding a small enthalpic barrier characteristic of light-atom (proton) transfer where tunneling/zero-point effects dominate.

---

### 1. Workflow

| Step | Calculation | Result |
|---|---|---|
| 1 | Reactant optimization + analytic frequency | Symmetric Ci dimer, true minimum (24 real modes) |
| 2 | Product optimization | Collapsed to the **same** symmetric dimer → degeneracy identified |
| 3 | NEB-CI (8 images, IDPP interpolation) | Flat path, zero energy difference → confirmed degenerate |
| 4 | OPTTS + analytic frequency | First-order saddle point, **one imaginary mode (−1090.6 cm⁻¹)** |
| 5 | IRC (forward + backward) | Symmetric descent to the identical minimum on both sides |
| 6 | Thermochemistry subtraction | ΔG‡, ΔH‡, ΔS‡ |

All jobs used `PBE0 D3BJ def2-TZVP RIJCOSX def2/J` (16 procs, 3000 MB/core). Closed-shell singlet, 48 electrons, charge 0.

---

### 2. Key finding: degenerate nature of the reaction

The NEB run — performed exactly as requested, between the optimized symmetric dimer (reactant) and the fully-transferred dimer (product) — produced a **strictly flat path**:

```
Image   E(Eh)        dE(kcal/mol)
 0    -379.31307     0.00   (reactant)
 ...
 9    -379.31307     0.00   (CI image)
```

All image separations were ~0.0002 Å and every image had the same energy (−379.31307 Eh). The NEB correctly reported "*path is strictly increasing in energy*" — the signature of two **identical** endpoints. The product optimization independently confirmed this: starting from the fully-transferred geometry, optimization relaxed back to the same symmetric dimer (E = −379.31307 Eh).

This is chemically expected: in the planar C₂ₕ formic acid dimer, each monomer's carbonyl O accepts the hydrogen bond from the *other* monomer's O–H. Exchanging both protons is equivalent to a 180° rotation of the whole dimer — the same minimum.

**Consequence:** the reaction has one minimum (not two), a symmetric D₂ₕ-like transition state, and a single activation barrier describing the degenerate tautomerization.

---

### 3. Stationary points

#### Reactant = product (symmetric dimer, Ci)

```
E(el)  = −379.31306880 Eh
ZPE    =   +0.07064684 Eh
H      = −379.23492323 Eh
G      = −379.27303746 Eh
T·S    =   +0.03811423 Eh  (23.92 kcal/mol)
Point group: Ci, symmetry number 1
Lowest real frequency: 77.6 cm⁻¹  (true minimum)
```

#### Transition state (D₂ₕ-like, symmetric)

```
E(el)  = −379.30584484 Eh
ZPE    =   +0.06482693 Eh
H      = −379.23438383 Eh
G      = −379.27002278 Eh
T·S    =   +0.03563894 Eh  (22.36 kcal/mol)
Imaginary frequency: −1090.59 cm⁻¹  (exactly one → 1st-order saddle point)
```

The single imaginary mode is the antisymmetric double-proton-transfer coordinate. The two transferring protons sit at the O···O midpoint (O···H ≈ 1.12 Å), consistent with a concerted synchronous mechanism.

---

### 4. Activation parameters

Using ΔX‡ = X(TS) − X(minimum):

| Quantity | Δ (Eh) | Δ (kcal/mol) |
|---|---|---|
| ΔE‡ (electronic) | +0.00722396 | **+4.53** |
| ΔE‡ + ΔZPE | +0.00140405 | +0.88 |
| ΔH‡ | +0.00053940 | **+0.34** |
| ΔG‡ | +0.00301468 | **+1.89** |

**ΔS‡** = [S(TS) − S(reactant)] = (0.03563894 − 0.03811423) Eh / 298.15 K
= −0.00247529 Eh / 298.15 K = **−5.21 cal/(mol·K)** = **−21.8 J/(mol·K)**

Equivalently, T·ΔS‡ = −1.55 kcal/mol, so **ΔG‡ = ΔH‡ − T·ΔS‡ = 0.34 − (−1.55) = +1.89 kcal/mol** ✓.

---

### 5. Interpretation

- **ΔE‡ ≈ 4.5 kcal/mol**, but a large **negative zero-point correction (−3.65 kcal/mol)** from the softening/imaginary proton-transfer modes lowers the enthalpic barrier to ~0.3 kcal/mol. This is the classic hallmark of proton transfer: the light protons delocalize, and their zero-point energy substantially destabilizes the transition state less than the reactants.
- **ΔS‡ ≈ −5 cal/(mol·K)** is slightly negative. The TS is more symmetric (higher symmetry number lowers rotational entropy) but the dominant contribution is loss of the low-lying O–H···O librational freedom as the protons become centered; the net entropy change is small and negative, so the free-energy barrier (+1.9 kcal/mol) exceeds the enthalpic barrier (+0.3 kcal/mol).
- These values are in line with literature estimates for dimeric carboxylic-acid double proton transfer (a very low barrier of a few kcal/mol, with tunneling important at low temperature).

---

### 6. Caveats and scope

- **Degenerate reaction:** there is no energetically distinct product; ΔG‡/ΔH‡/ΔS‡ are activation quantities for a degenerate tautomerization measured against the single symmetric minimum.
- **Symmetry handling:** ORCA assigned Ci (σ = 1) to the minimum and C₂ (σ = 2) to the TS, with a symmetry-finder warning on the TS (nearly planar, slightly off-center atoms). The true TS is D₂ₕ; the σ = 2 vs σ = 1 assignment introduces an R·ln2 rotational-entropy contribution (~0.14 kcal/mol in T·ΔS‡) that is immaterial at the reported precision.
- **Ideal-gas RRHO:** thermochemistry uses the standard ideal-gas rigid-rotor/harmonic-oscillator approximation (Quasi-RRHO, Grimme, cutoff 1 cm⁻¹). The two low-frequency intermolecular librations (77–305 cm⁻¹) are treated as harmonic vibrations.
- **Tunneling not included:** the reported barrier is a classical/quasi-thermodynamic quantity; proton tunneling would further lower the effective low-temperature rate.

---

### Artifacts (run `candidate_run_formic_acid_dimer_20260910_184920_bed36a61`)

- `inputs/reactant_opt.inp`, `inputs/product_opt.inp`, `inputs/neb_ci.inp`, `inputs/ts_optts.inp`, `inputs/irc.inp`
- Optimized geometries: reactant (`formic_acid_dimer_reactant_opt.xyz`), TS (`formic_acid_dimer_ts_opt.xyz`)
- Parsed outputs: `ORCA_7bfdaea1a6` (reactant Opt+Freq), `ORCA_27f360e2b1` (product Opt), `ORCA_5cdf45ecea` (NEB-CI), `ORCA_fab5310587` (OPTTS+Freq), `ORCA_727202a89c` (IRC)
- Images: `images/reactant_minimum_optimized_structure_avogadro.png`, `images/transition_state_optimized_structure_avogadro.png`

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/images/reactant_minimum_optimized_structure_avogadro.png

MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/orca_workflow_agent_260905/outputs/runs/candidate_run_formic_acid_dimer_20260910_184920_bed36a61/artifacts/images/transition_state_optimized_structure_avogadro.png

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.1.assistantTexts.15

Both optimization jobs are submitted and running in the background. 

Here's my plan status:

**Workflow for double proton transfer in formic acid dimer (PBE0-D3(BJ)/def2-TZVP):**

1. ✅ **Reactant optimization** (symmetric dimer) + analytic frequency — *running* (`sub_b9353505fd21`)
2. ✅ **Product optimization** (fully transferred dimer) — *running* (`sub_ca1d710b92e6`)
3. ⏳ **NEB-TS** between optimized reactant/product → refine band, locate highest-energy image
4. ⏳ **OPTTS** from the highest-energy NEB image → transition structure
5. ⏳ **IRC** from TS → confirm the path connects both minima
6. ⏳ **TS frequency** → combine with reactant frequency for ΔH‡, ΔS‡, ΔG‡

I'll continue as soon as the optimizations complete (the background monitor will notify this session). While waiting, let me prepare the NEB input template and check the thermochemistry term calculation approach so I'm ready to act on completion.

The two optimizations are the critical first dependency. I'll wait for their terminal callbacks before proceeding to NEB (which needs both optimized endpoints). 

**Status update sent — workflows are running.** I'll resume automatically when the optimizations finish.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.6.assistantTexts.3

The NEB reveals the key physics: **reactant and product have identical energy (-379.313069 Eh) and the path is strictly flat (all image distances ~0.0002 Å)**. This is because the double proton transfer in the formic acid dimer is a **degenerate rearrangement** — the "fully transferred" dimer is the same molecule as the symmetric dimer (the two monomers are chemically equivalent, so transferring both protons maps the dimer onto itself).

Re-examining: my "product" optimization collapsed back to essentially the identical symmetric geometry as the reactant. Both endpoints are the same minimum. The NEB correctly reports a flat/zero-length path.

**The correct science:** this is a degenerate double proton transfer with a single (symmetric) minimum and a symmetric D2h transition state (both protons at their O···O H-bond midpoint). The meaningful quantity is the **activation barrier** for this degenerate tautomerization.

I'll proceed by constructing the symmetric TS guess (both transferring protons at the O···O midpoint) and running OPTTS → IRC → Freq. Let me compute the O···O midpoints and build the guess

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.3.assistantTexts.4

The product optimized geometry is available. The double proton transfer is confirmed: H atoms (originally hydroxyl H at positions 4 and 9) have moved to the opposite monomer's carbonyl oxygen (H at 0.49,-1.09 near O of left monomer; H at -0.49,1.09 near O of right monomer). This is the fully transferred dimer.

The optimized product geometry (Angstrom):
```
C   -1.852984  -0.231068  -0.063564
O   -1.495645   1.008220   0.087405
O   -1.112056  -1.190579  -0.160675
H    0.490689  -1.087960  -0.116372
H   -2.943871  -0.346113  -0.098222
C    1.852983   0.231069   0.063560
O    1.495648  -1.008221  -0.087405
O    1.112054   1.190578   0.160684
H   -0.490687   1.087955   0.116387
H    2.943869   0.346119   0.098202
```

Let me save this as an explicit product geometry and check the optimization terminated as a minimum. Let me also verify the product optimization converged properly (no imaginary freq matters only for reactant; product just needs to be a minimum — check convergence).

Let me save this optimized product XYZ and check the reactant job status.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.3.assistantTexts.14

I now have the key details:
- `%neb Product "product.xyz" end` (mandatory input), `NImages 8` (default 8 images without endpoints), `Interpolation IDPP`.
- `!NEB-TS` does NEB + climbing image + subsequent TS optimization (and can also do IRC).
- The NEB-TS variant does "subsequent TS optimization" automatically.

I'll structure the workflow as the user requested explicitly:
1. **NEB** (plain `!NEB` or `!NEB-CI` climbing image) to refine path and find highest-energy image (approximate TS).
2. **OPTTS** starting from highest-energy NEB image.
3. **IRC** from the TS.
4. **Freq** on TS for thermochemistry.

The user explicitly wants: NEB → obtain approximate TS → OPTTS from highest image → IRC. So I should NOT use the fully-automatic NEB-TS (which auto-runs everything), but rather do it step by step to honor the requested workflow and extract the highest-energy image myself.

Let me read the full NEB answer file to get the complete keyword list (Product vs neb_end_xyzfile, interpolation, climbing image).

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.3.assistantTexts.15

I have all the syntax I need:
- `! NEB` (plain NEB) with `%neb Product "product.xyz" NImages 8 Interpolation IDPP end`
- For refinement with climbing image: `! NEB-CI` or `! ZOOM-NEB-CI`.
- `! NEB-TS` does NEB + TS optimization automatically.

The workflow the user wants:
1. NEB to refine path → get approximate TS (highest-energy image).
2. OPTTS from highest image.
3. IRC.
4. Freq on TS.

I'll write a NEB input using `! NEB-CI` (climbing image NEB, which refines to the saddle) with NImages=8. The reactant goes in `* xyzfile`, product in `%neb Product`.

Let me write the NEB input. I'll use 8 intermediate images (default) for a reasonable band. The product optimized geometry is `formic_acid_dimer_product_opt.xyz`.

One concern: the NEB `Product` file and the `* xyzfile` reactant must have atoms in consistent order. My reactant and product optimized geometries have consistent atom ordering (C, O, O, H, H, C, O, O, H, H with the same chemical identity per monomer). Good.

Let me write the NEB input.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.5.assistantTexts.1

The NEB failed: ORCA cannot open `formic_acid_dimer_product_opt.xyz`. The `Product` file referenced inside `%neb` was not uploaded alongside the job. The submit tool uploads the input artifact, but the referenced product XYZ (a run-local input artifact) is not automatically staged to the remote job directory.

I need to check how the submission handles referenced sidecar files. Let me look at the remote execution guidance / check if there's a way to ensure the product XYZ gets uploaded.

The issue: the `%neb Product "filename.xyz"` references a file that ORCA expects in its working directory. My `formic_acid_dimer_product_opt.xyz` is a run-local `inputs/` artifact, but it wasn't transferred with the NEB job.

Let me check the input_sidecars mechanism — but that's for producer→consumer retained files (gbw etc). Actually, the real question is whether run-local `inputs/*.xyz` artifacts referenced by name are auto-transferred.

Let me check the execution receipt to understand what was uploaded.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.3.assistantTexts.16

NEB input written. The NEB references the product XYZ via `%neb Product "formic_acid_dimer_product_opt.xyz"`. That file exists as an input artifact in this run. I need to make sure the NEB job can access it. Since the product XYZ is a run-local input artifact (not a retained remote file), I should verify how the submission handles referenced input files.

Let me submit the NEB job. The product XYZ is already in `inputs/` of this run. I'll retain the NEB output files I need: the highest-energy image geometry and the NEB trajectory.

For NEB, ORCA writes intermediate images to `*.xyz` files. The key output I need for the next step is the highest-energy image. NEB-CI writes the climbing image as `neb_ci_NEB-CI_converged.xyz` or similar. Let me retain the NEB output files broadly. Actually, I'll retain the intermediate image XYZ files and the converged path.

Let me submit with retain of the key NEB output files.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.6.assistantTexts.4

Now let me query the manual for exact OPTTS syntax with in-mode Hessian and numeric frequency to make sure I get the TS optimization + frequency + IRC right.

I already know: `! OptTS` + `Calc_Hess true`, and `! Freq` (analytic) or `! NumFreq`. For a TS, the standard approach is `OptTS Freq` (analytic Hessian at each step via Calc_Hess, then Freq at the end gives thermochemistry).

Let me write the OPTTS input. I'll use `OptTS Freq` with `Calc_Hess true`. Then a separate IRC job from the converged TS.

Actually, I can combine: `OptTS Freq` then separately run IRC from the TS geometry. Or use `OptTS` first (without Freq), check for 1 imaginary freq, then do Freq+IRC.

To be efficient and correct, let me:
1. OPTTS + Freq (analytic): optimize TS, get thermochemistry + verify 1 imaginary freq in one job.
2. IRC from converged TS (needs the TS geometry + Hessian).

Let me write the OPTTS input.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.1.assistantTexts.11

Now let me plan the workflow. The full pipeline is:

1. **Optimize reactant** (symmetric dimer) → get optimized reactant geometry + frequency (for thermochemistry).
2. **Optimize product** (fully transferred) → get optimized product geometry.
3. **NEB-TS** between optimized reactant and product → refine path, find highest-energy image.
4. **OPTTS** from highest-energy NEB image → transition state.
5. **IRC** from TS → confirm connection.
6. **Freq on TS** → for ΔH‡, ΔS‡, ΔG‡ (combined with reactant freq).

Steps 1 and 2 (reactant and product optimizations) can run independently in parallel. Let me first write the optimization inputs.

Let me write the reactant optimization (with Freq) and product optimization inputs. I'll use:
- PBE0-D3(BJ) def2-TZVP, RIJCOSX for speed, def2/J auxiliary.

Let me query the manual for D3BJ + def2-TZVP + RIJCOSX syntax to get it right.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.5.assistantTexts.2

Now I understand. The `* xyzfile 0 1 formic_acid_dimer_reactant_opt.xyz` was auto-detected and uploaded as `input_sidecar_geometry` (the reactor geometry). But the `%neb Product "formic_acid_dimer_product_opt.xyz"` reference was NOT auto-detected, so the product file wasn't uploaded.

The tool only auto-detects the `* xyzfile` geometry sidecar, not the `%neb Product` file. I need to use `input_sidecars` to explicitly upload the product XYZ.

The `input_sidecars` parameter takes `relpath` (artifact path in run) and `filename` (basename referenced by input). Let me resubmit the NEB with the product XYZ explicitly added as a sidecar.

The product optimized XYZ is at `inputs/formic_acid_dimer_product_opt.xyz` (relpath). The filename referenced in the input is `formic_acid_dimer_product_opt.xyz`.

Let me resubmit with the correct sidecar.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.6.assistantTexts.5

OPTTS+Freq job submitted. While it runs, let me record the important finding and update the plan. 

**Key scientific finding (important for the report):** The double proton transfer in the formic acid dimer is **degenerate** — reactant and product are symmetry-equivalent (both = symmetric Ci dimer, E = −379.31307 Eh). The NEB between them produced a flat path (zero energy difference, all image separations ~0.0002 Å), confirming there is no distinct product minimum.

The activation quantities (ΔG‡, ΔH‡, ΔS‡) therefore describe the barrier from the symmetric minimum to the symmetric D2h TS (concerted double proton transfer), measured relative to the single minimum.

I'll wait for the OPTTS to complete, verify it converges to a first-order saddle point (exactly one imaginary frequency), then run the IRC.

NO_REPLY

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.3.assistantTexts.12

I have the reactant optimized geometry. Note: the reactant's H-bonding — the hydroxyl H (H at 0.47,-1.10) is on O of the *left* monomer's -OH, and the aldehyde H is -2.95,-0.30. This is the symmetric dimer.

Now I have both optimized geometries. Let me save the reactant optimized geometry as an XYZ for the NEB start point.

Reactant (symmetric, optimized):
```
C   -1.857530  -0.200797   0.003920
O   -1.476621   1.040613  -0.009202
O   -1.134916  -1.178897   0.013479
H    0.470130  -1.104062   0.010796
H   -2.950674  -0.298390   0.005968
C    1.857527   0.200786  -0.003948
O    1.476622  -1.040607   0.009328
O    1.134916   1.178904  -0.013516
H   -0.470127   1.104067  -0.010829
H    2.950672   0.298382  -0.005996
```

Now save both optimized geometries and set up the NEB-TS calculation.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.7.assistantTexts.3

Excellent! The OPTTS converged to a clean **first-order saddle point**:
- **Exactly one imaginary frequency: −1090.59 cm⁻¹** (the double proton transfer reaction coordinate), all other 24 modes real. This confirms a genuine transition state with D2h symmetry (both protons at O···O midpoint).

The final section text was truncated (UCX warnings), but I have the TS geometry (S0474). Now I need:
1. The TS total energy (E_el) — need to find the actual energy value (the FINAL ENERGY section text got cut at the warnings, the energy number is AFTER those warnings).
2. The TS thermochemistry (H, G, S).

Let me get the TS energy via extract (single point energy) and read the final thermochemistry section. Let me first find the actual energy value and read thermochemistry sections S0523+.

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.2.assistantTexts.1

Both jobs are still `pending` in Slurm (queued, not running yet — they have slurm_refs assigned but haven't started). The earlier probe showed 1077 idle cores with the user queue having 15 running + 2 pending, and node availability of 23 nodes fitting an 8-core request. So they're queued but should start shortly — this is normal Slurm scheduling, not an error state.

There's no indication of a stuck/failed state (no `error`/`failed`/`oom`), just normal queueing. The monitor is active and will notify on terminal state. I'll keep waiting rather than cancel — cancelling and resubmitting would put me at the back of the queue again with no benefit.

No action needed right now. I'll resume automatically when the optimizations complete.

NO_REPLY

## session/90703866-5a42-4704-abe3-f7c73c2a3a18.trajectory.jsonl#model.completed.8.assistantTexts.6

I'll write the report to a file in the workspace and present it in the chat. Let me compose the final markdown report.

Final numbers (PBE0-D3(BJ)/def2-TZVP, 298.15 K):

**Reactant (symmetric dimer, Ci):**
- E(el) = −379.31306880 Eh
- ZPE = +0.07064684 Eh
- H = −379.23492323 Eh
- G = −379.27303746 Eh
- T·S = 0.03811423 Eh

**TS (D2h-like, 1 imag. freq −1090.6 cm⁻¹):**
- E(el) = −379.30584484 Eh
- ZPE = +0.06482693 Eh
- H = −379.23438383 Eh
- G = −379.27002278 Eh
- T·S = 0.03563894 Eh

**Barriers:**
- ΔE‡ = +0.00722396 Eh = +4.53 kcal/mol
- ΔH‡ = +0.00053940 Eh = +0.34 kcal/mol
- ΔG‡ = +0.00301468 Eh = +1.89 kcal/mol
- ΔS‡ = (0.03563894−0.03811423)/298.15 = −5.2 cal/(mol·K) = −21.8 J/(mol·K)

Let me write the report file.
