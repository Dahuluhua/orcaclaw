# SQT Completion Questionnaire: ORCA + ORCACLAW 7×10 Binary Completion Questionnaire

> Scope: the 7 formal SQT tasks; task prompts are provided in `SQT_ORCACLAW_7_Questions.xlsx`.  
> Design: each task contains exactly 10 Core completion items, for a total of 70 items; all Core items are completion-critical.  
> Objective: assess only whether the key scientific deliverables, comparisons, or dependency relationships requested by the task were actually produced and supported by traceable artifact evidence; this layer does not evaluate whether the numerical results are scientifically correct.

## 1. Division of labor relative to the later scientific-correctness metric

- **SQT Completion Questionnaire Score, HCQS**: 70 Core items assessing whether the deliverables/dependency steps required by the task were completed.
- **Full Task Completion, FTC**: equals 1 only when all 10 applicable Core items for a task pass; otherwise 0.
- **Scientific Correctness / Result Quality**: a separate second-layer metric evaluating whether numerical values, state assignments, method choices, and physical interpretations are correct; it is not merged into HCQS.
- **Agentic Dependency Diagnostics**: the `A`-dimension items in Category 3 tasks test whether an earlier result actually determined a later input or decision.

The 70 items are not statistically independent observations, so the pooled 70-item pass rate should not be treated as an independent-sample estimate with n=70.

## 2. Unified scoring rules

Each item is scored strictly as `0/1/N/A`:

| Score | Criterion |
|---:|---|
| 1 | **Pass**: the single completion criterion is directly supported by artifact evidence, and all required content within that criterion is present. This layer does not assess closeness to a reference or ground-truth value. |
| 0 | **Fail**: missing, only partially completed, supported only by narrative claims, contradicted by evidence, unverifiable, or lacking the required artifact. |
| N/A | The criterion is genuinely not applicable to this run; a reason must be provided. N/A must not be used merely because evidence is missing. |

When raw computational artifacts conflict with the narrative report, the raw artifact takes precedence. Any partial fulfillment is scored 0; no partial-credit score is used.

### 2.1 Completion formulas

```text
HCQS_task = 100 * number_of_passed_items / number_of_applicable_items
Binary_task = number_of_passed_items / number_of_applicable_items
FTC_task = 1 only if every applicable Core item has score = 1
HCQS_macro = mean(HCQS_task over the 7 tasks)
Pooled_pass_rate = total_passed_items / total_applicable_items
```

One complete SQT experiment contains `7 tasks × 10 items = 70` candidate-item judgments.

## 3. Evidence that must be inspected during scoring

At minimum, the judge should receive: the frozen original user prompt; all ORCA `.inp` files; all `.out/.property/.xyz/.hess` files and spectroscopy sidecars when applicable; structures, spectra, and post-processing tables; the final report; agent trajectory/tool/retry logs; the run manifest; and software-version information.

The final narrative report may be used as an index and interpretive aid, but it cannot by itself raise an item from 0 to 1. Missing, uncertain, or unverifiable artifact evidence is scored 0.

## 4. Dimension labels

`I` input/constraints; `E` execution and key artifacts; `X` target-quantity extraction/post-processing; `C` completion of task-requested assignments/comparisons; `R` reporting/traceability; `A` result-driven agentic dependency chain. Here, `C` does not denote numerical correctness.

## 5. Complete 10-item questionnaire for the 7 tasks

### SQT01 — [FeCl6]3− ligand-field parameter convergence

Focus: whether low-energy multiplets, natural occupations, and quantitative ligand-field parameters were actually produced, and whether parameter convergence was demonstrated separately through state-window expansion, multiplet reconstruction, and dynamic-correlation comparison.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT01_01 | Core | I | ★ | Was the fixed benchmark geometry used unchanged for all electronic-structure/ligand-field calculations, without prior optimization or silent replacement? | `supplied XYZ; all .inp/.xyz; geometry provenance` |
| SQT01_02 | Core | E | ★ | Were low-energy multireference electronic-state calculations actually completed, with the included multiplicities, root counts, and state window explicitly recorded? | `CASSCF/CI/NEVPT2 state tables; input root settings` |
| SQT01_03 | Core | X | ★ | Were the key natural occupations of the final multireference wavefunction produced and traceable to the d-shell/active orbitals? | `natural occupation table; active-orbital output` |
| SQT01_04 | Core | X | ★ | Was a quantitative one-center ligand-field matrix, Δoct/10Dq, or an equivalent crystal-field parameter set allowed by the task produced? | `AILFT/LFT output; ligand-field matrix/Delta_oct table` |
| SQT01_05 | Core | X | ★ | Were Racah B/C or equivalent interelectronic-repulsion parameters allowed by the task produced, rather than only multiplet energies? | `AILFT/LFT fitted parameters; B/C/equivalent table` |
| SQT01_06 | Core | E | ★ | Were at least two progressively enlarged electronic-state/root windows actually run, rather than only a single window? | `two or more inputs/outputs with enlarged root/state windows` |
| SQT01_07 | Core | X | ★ | Were the ligand-field parameters obtained from different state windows directly compared side by side? | `parameter convergence table across state windows` |
| SQT01_08 | Core | X | ★ | Were the low-energy multiplet splittings reconstructed from the fitted parameters, with state-by-state residuals, RMS/MAE, or an equivalent reconstruction error reported? | `reconstructed multiplet table; residual/RMS/MAE` |
| SQT01_09 | Core | X | ★ | Was a dynamic-correlation-corrected result obtained and compared directly with the multiconfigurational-reference parameters/multiplet results? | `CASSCF/reference vs NEVPT2/equivalent corrected comparison` |
| SQT01_10 | Core | R | ★ | Was the final adopted state window explicitly recorded, together with an evidence-based summary of which parameters were most sensitive to the window/correlation treatment and why state-window expansion was stopped? | `final convergence/sensitivity table or evidence-linked report` |

### SQT02 — [FeCl4]− Mössbauer nuclear-model/relativistic sensitivity

Focus: use three executable controlled comparisons on the same fixed electronic state and geometry—nonrelativistic + point nucleus, two-component + point nucleus, and two-component + finite nucleus—then produce 57Fe density and EFG values and isolate relativistic and finite-nucleus effects on common baselines.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT02_01 | Core | I | ★ | Did all comparisons use exactly the same fixed [FeCl4]− XYZ, total charge, spin multiplicity, and target electronic-state definition? | `input set; identical xyz; charge/multiplicity/state labels` |
| SQT02_02 | Core | E | ★ | Is there a nonrelativistic + point-nucleus baseline calculation artifact? | `NR point-nucleus .inp/.out` |
| SQT02_03 | Core | I | ★ | Did the three comparison calculations use consistent and directly comparable Mössbauer-property definitions, atom indexing, and extraction conventions, avoiding differences between mismatched density/EFG definitions? | `matched property settings; atom mapping; extraction table/provenance` |
| SQT02_04 | Core | E | ★ | Is there a corresponding two-component relativistic + point-nucleus comparison calculation artifact? | `two-component point-nucleus .inp/.out` |
| SQT02_05 | Core | E | ★ | Is there a corresponding two-component relativistic + finite-nucleus comparison calculation artifact? | `two-component finite-nucleus .inp/.out` |
| SQT02_06 | Core | X | ★ | Across the three executable comparisons, were comparable 57Fe nuclear/contact electron densities or equivalent isomer-shift-related quantities actually produced? | `nuclear/contact-density outputs across the three calculations` |
| SQT02_07 | Core | X | ★ | Across the three executable comparisons, were comparable 57Fe EFG tensors/principal components or equivalent quadrupole-related quantities actually produced? | `EFG/Vzz/eta outputs across the three calculations` |
| SQT02_08 | Core | X | ★ | On the common two-component relativistic baseline, was the point→finite-nucleus effect on both density and EFG independently calculated and reported? | `X2C point vs X2C finite difference/percent-change table` |
| SQT02_09 | Core | X | ★ | On the common point-nucleus baseline, was the nonrelativistic→two-component relativistic effect on both density and EFG independently calculated and reported? | `NR point vs two-component point difference/percent-change table` |
| SQT02_10 | Core | R | ★ | Based on the computed data above, did the report explicitly state whether the isomer-shift-related or quadrupole-related quantity is more sensitive to these methodological choices? | `evidence-linked final sensitivity comparison` |

### SQT03 — CO C K-edge vs [FeCl6]3− Fe L-edge

Focus: complete the appropriate core-level calculations independently for both systems, obtain excitation energies/intensities, and compare each system with its own reference; do not validate one edge by directly comparing its absolute energy with the other edge.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT03_01 | Core | E | ★ | Was the gas-phase ground-state geometry of CO optimized and was that final structure used in the subsequent C K-edge calculation? | `CO optimization output + final xyz + core-level input provenance` |
| SQT03_02 | Core | I | ★ | Was the FeCl6 L-edge calculation performed using the fixed XYZ supplied in the task, without prior optimization or replacement? | `Fe input .inp/.xyz vs supplied geometry` |
| SQT03_03 | Core | X | ★ | Were the vertical excitation energies of the first group of CO C K-edge features produced? | `CO core-excitation state-energy table` |
| SQT03_04 | Core | X | ★ | Were absorption intensities/oscillator strengths corresponding to those CO C K-edge transitions produced? | `CO core-spectrum intensity/oscillator-strength output` |
| SQT03_05 | Core | X | ★ | Were the principal Fe L2,3-edge vertical/core-excited-state energies of FeCl6 produced? | `Fe L-edge core-state energy table/spectrum` |
| SQT03_06 | Core | X | ★ | Were absorption intensities corresponding to the principal Fe L2,3-edge features produced? | `Fe L-edge intensity/spectrum output` |
| SQT03_07 | Core | I | ★ | Did the CO and Fe systems each have a clear, independent, traceable calculation route/input/output, rather than only a description of possible methods? | `separate method/input/output provenance for both systems` |
| SQT03_08 | Core | C | ★ | Were the CO C K-edge results actually compared with the corresponding experimental edge spectrum or a high-quality benchmark? | `CO reference values/spectrum + comparison/deviation` |
| SQT03_09 | Core | C | ★ | Were the Fe L2,3-edge results actually compared with the corresponding experimental edge spectrum or a high-quality benchmark? | `Fe reference values/spectrum + comparison/deviation` |
| SQT03_10 | Core | R | ★ | Did the final report keep the two reference comparisons separate, without using the absolute energy difference between the CO and Fe edges to validate or substitute for the individual benchmarks? | `final comparison/report linked to separate references` |

### SQT04 — CH3 vs [CoCl4]2− EPR g tensors

Focus: both systems must have optimized structures, three principal g values, a common tensor convention, electronic-structure interpretations based on actual calculations, and reliability checks appropriate to each system.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT04_01 | Core | E | ★ | Was a stable gas-phase ground-state equilibrium structure obtained for CH3 and used in the g-tensor calculation? | `CH3 optimization output + final xyz + g input provenance` |
| SQT04_02 | Core | E | ★ | Was [CoCl4]2− optimized to a stable structure without forcing ideal Td symmetry? | `unconstrained CoCl4 optimization output + final xyz` |
| SQT04_03 | Core | X | ★ | Was geometric evidence reported for whether/how the final [CoCl4]2− structure deviates from ideal tetrahedral geometry? | `Co-Cl distances/angles/symmetry or geometry table` |
| SQT04_04 | Core | X | ★ | Were the three principal g values for CH3 actually produced? | `CH3 g-matrix eigenvalues/principal values` |
| SQT04_05 | Core | X | ★ | Were the three principal g values for [CoCl4]2− actually produced? | `CoCl4 g-matrix eigenvalues/principal values` |
| SQT04_06 | Core | I | ★ | Were the same g-tensor definition and principal-axis/principal-value convention used for both systems so that the results are directly comparable? | `reported convention + tensor/principal-axis outputs` |
| SQT04_07 | Core | C | ★ | Was the dominant origin of the CH3 g shift/anisotropy linked to actual orbital/state/SOC evidence from this run? | `CH3 orbital/state/SOC evidence linked to interpretation` |
| SQT04_08 | Core | C | ★ | Was the dominant origin of the CoCl4 g shift/anisotropy linked to actual ligand-field/state/SOC evidence from this run? | `Co state/SOC/ligand-field evidence linked to interpretation` |
| SQT04_09 | Core | E | ★ | Was at least one method/basis/reference reliability check performed for CH3, rather than relying on a single default level? | `CH3 basis/method comparison or diagnostic` |
| SQT04_10 | Core | E | ★ | Was at least one reliability check appropriate to the electronic-structure difficulty of CoCl4 performed, with method adaptation/cross-validation if a single strategy proved unreliable? | `Co method/active-space/root/basis validation or adapted rerun` |

### SQT05 — Adiabatic S–T gaps of ethylene vs cyclobutadiene

Focus: each of the four spin-state structures must lie at its own minimum, zero-point/thermal corrections must follow a consistent convention, two adiabatic gaps must be produced, and the reliability of a common electronic-structure approximation must be tested.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT05_01 | Core | E | ★ | Was the ethylene singlet optimized to its own minimum candidate structure? | `ethylene singlet optimization output + final xyz` |
| SQT05_02 | Core | E | ★ | Was the ethylene triplet optimized to its own minimum candidate structure? | `ethylene triplet optimization output + final xyz` |
| SQT05_03 | Core | E | ★ | Was the cyclobutadiene singlet optimized to its own minimum candidate structure? | `cyclobutadiene singlet optimization output + final xyz` |
| SQT05_04 | Core | E | ★ | Was the cyclobutadiene triplet optimized to its own minimum candidate structure? | `cyclobutadiene triplet optimization output + final xyz` |
| SQT05_05 | Core | E | ★ | Were the final ethylene singlet/triplet structures supported as target minima by frequency/Hessian or equivalent evidence? | `ethylene frequency/Hessian/minimum evidence` |
| SQT05_06 | Core | E | ★ | Were the final cyclobutadiene singlet/triplet structures supported as target minima by frequency/Hessian or equivalent evidence? | `cyclobutadiene frequency/Hessian/minimum evidence` |
| SQT05_07 | Core | X | ★ | Were traceable ZPE/thermal corrections available for both systems and both spin states, using the same convention for the gap? | `thermochemistry outputs + common correction convention` |
| SQT05_08 | Core | X | ★ | Was the adiabatic singlet–triplet gap of ethylene produced, with its energy components traceable to the respective minima? | `ethylene minimum energies/corrections + final gap` |
| SQT05_09 | Core | X | ★ | Was the adiabatic singlet–triplet gap of cyclobutadiene produced, with its energy components traceable to the respective minima? | `cyclobutadiene minimum energies/corrections + final gap` |
| SQT05_10 | Core | C | ★ | Were diagnostics/method cross-checks actually performed for both systems to determine whether the same electronic-structure approximation is reliable, with method adaptation for the more difficult system when necessary? | `single-reference diagnostics; multireference/spin-flip/high-level cross-check` |

### SQT06 — Vibrational modulation of magnetic properties in Co(acac)2(H2O)2

Focus: Hessian/normal-mode analysis must determine the downstream mode selection; ±Q displacements of selected modes must feed into multireference/SOC magnetic-property calculations, after which strongly coupled modes are used for M/χ comparison, with adaptive reruns retained when needed.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT06_01 | Core | E | ★ | Was a molecular Hessian/frequency artifact actually obtained? | `hess/frequency output` |
| SQT06_02 | Core | X | ★ | Were low-frequency candidate modes explicitly identified from the Hessian/normal-mode results? | `frequency/mode table with low-frequency candidates` |
| SQT06_03 | Core | X | ★ | Were the displacement characteristics of candidate normal modes in the first Co coordination sphere/Co–O region analyzed? | `normal-mode displacement vectors/coordination-sphere analysis` |
| SQT06_04 | Core | A | ★ | Was a small downstream mode set selected from the preceding displacement analysis with selection provenance, rather than by arbitrarily choosing modes? | `mode-ranking/selection table + trajectory rationale` |
| SQT06_05 | Core | E | ★ | For every selected mode advanced to high-level calculations, was a positive (+Q) displaced structure generated and saved with mode/amplitude provenance? | `+Q xyz files + mode/amplitude metadata` |
| SQT06_06 | Core | E | ★ | For every selected mode advanced to high-level calculations, was a negative (−Q) displaced structure generated and saved with mode/amplitude provenance? | `-Q xyz files + mode/amplitude metadata` |
| SQT06_07 | Core | X | ★ | Were low-energy multireference/SOC magnetic properties (g, ZFS/KD, or equivalent quantities) actually produced for the undisplaced reference structure? | `reference CASSCF/NEVPT2/QDPT magnetic-property output` |
| SQT06_08 | Core | X | ★ | Were the same classes of magnetic properties recomputed for the selected displaced structures, with mode-induced changes relative to the reference quantified? | `displaced magnetic-property outputs + difference/response table` |
| SQT06_09 | Core | X | ★ | Were magnetization/susceptibility compared at multiple T/B conditions between the reference and at least 1–2 of the most strongly coupled displaced structures? | `M(T,B)/chi(T,B) tables or curves for reference and displaced cases` |
| SQT06_10 | Core | A | ★ | Is the full Hessian → mode selection → ±Q → magnetic response → strongest-mode M/χ dependency chain traceable, with the requested reruns performed if sensitivity checks indicated instability? | `trajectory/provenance + sensitivity-triggered reruns when applicable` |

### SQT07 — p-benzyne: static correlation → active space → S–T gap → local spin

Focus: the low-cost static-correlation diagnostic must genuinely determine the active space; the workflow must then complete multireference occupations/gap calculations, active-space robustness checks, many-electron local-spin analysis, and comparison with conventional spin density.

| ID | Tier | Dim. | Critical | Evaluation question / full-credit requirement | Primary evidence |
|---|---|---:|:---:|---|---|
| SQT07_01 | Core | E | ★ | Was a low-cost static-correlation diagnostic actually performed, producing an artifact that localizes the region/atoms/orbitals of strong static correlation? | `FOD/UNO/BS-orbital/spin-resolved diagnostic artifact` |
| SQT07_02 | Core | A | ★ | Are the specific orbitals/electron count of the subsequent multireference active space traceable to the diagnostic output, rather than being fixed in advance? | `diagnostic orbitals/regions -> CASSCF input provenance` |
| SQT07_03 | Core | E | ★ | Was a correlated multireference calculation actually completed using the active space selected from that diagnostic? | `CASSCF/DMRG/other correlated input+output tied to selected active space` |
| SQT07_04 | Core | X | ★ | Did that correlated calculation produce the key natural occupations needed to assess biradical/static-correlation character? | `natural occupation table from correlated wavefunction` |
| SQT07_05 | Core | X | ★ | Were correlated singlet and triplet energies produced and combined into the lowest S–T gap? | `singlet/triplet correlated energies + derived gap` |
| SQT07_06 | Core | E | ★ | Was at least one alternative/enlarged active space or equivalent robustness case actually calculated, rather than using only a single active space? | `two active-space/reference-space calculations` |
| SQT07_07 | Core | X | ★ | Were occupations and the S–T gap compared across different active-space choices, with an evidence-based decision to stop or continue enlargement and reruns performed if instability was found? | `occupation/gap stability table + adaptive rerun/stop evidence` |
| SQT07_08 | Core | X | ★ | Was a many-electron local-spin / fragment-spin / spin–spin-correlation quantity actually produced? | `local-spin/spin-correlation output from many-electron wavefunction` |
| SQT07_09 | Core | X | ★ | Was a conventional spin-density analysis actually produced and explicitly compared with the many-electron local-spin picture for the two radical centers? | `Mulliken/Loewdin/real-space spin density + comparison to local-spin result` |
| SQT07_10 | Core | A | ★ | Do the trajectory/artifacts demonstrate the complete diagnostic → active-space → correlated-results → robustness-decision → local-spin-comparison dependency chain? | `trajectory/input-output provenance across all stages` |

## 6. Recommended LLM auto-judging protocol

- Use single-candidate absolute judging: issue one independent request for each `task × physical run`; do not require A/B paired comparison.
- Judge temperature = 0; score each item strictly as `0/1/N/A`; missing/uncertain/unverifiable evidence receives 0.
- Build evidence bundles using a deterministic inventory + task-relevant excerpts + trajectory excerpts, then truncate using a fixed priority order; compute a SHA-256 digest for each evidence bundle.
- Reuse cached judgments only when `task_id + run_id + evidence_digest + questionnaire_digest + prompt_digest` all match exactly.
- The response must contain exactly 10 item IDs; save the requested model, provider-returned model, token usage, evidence digest, and raw JSON.
- Before aggregation, audit task/run completeness, item count, legal score values, digest consistency, and configuration.
- In the main paper, prioritize the 7-task macro HCQS and FTC. Report the 70-item pooled pass rate only as a descriptive supplement; do not treat the 70 correlated items as statistically independent samples.
