---
name: orca
description: Plan, execute, recover, and interpret evidence-backed ORCA calculations in one Session-bound scientific workspace.
---
# ORCA

Follow the workspace execution contract throughout the Session. ORCA tools store inputs, run real calculations, and expose observed facts. You own the scientific plan, method choices, interpretation, recovery route, and decision to continue or answer. Do not invent workflow state, scores, results, or retrospective explanations.

## Keep one run as the scientific workspace

- Call `create_orca_run` once, as its own tool step, and wait for the returned `run_id` before calling run-scoped tools. Never invent or pass a placeholder run identifier. Copy the complete user request verbatim into `user_goal`; do not summarize, translate, or omit constraints.
- Pass its `run_id` to every later run-scoped tool. Keep all molecules, branches, retries, inputs, results, literature, and manual evidence for this request in that run.
- If the user supplied XYZ, attach it directly with `add_xyz_geometry_to_run(run_id, molecule, xyz_text)` and use the returned filename. Do not search for or regenerate supplied coordinates.
- Before repeating work or planning a dependent calculation, call `inspect_orca_workflow_state`. Reuse its immutable input/result links and inspect the referenced record. The index is evidence navigation, not a judgment that the science is complete.

## Plan from the requested observable

Determine what must be calculated, what must remain fixed, and what evidence would distinguish the plausible interpretations. The number of calculations follows from that question: do not manufacture branches for a single-result request, but do not infer stability, ordering, mechanism, or model sensitivity from a token pair of poorly isolated results.

Use evidence according to its role:

- `query_wikipedia_background` for unfamiliar terminology and qualitative background.
- `query_literature_guidance` for method choice, benchmark context, interpretation limits, and experimental comparison. If returned sources do not answer the decision, revise the query and ingest focused papers rather than treating no evidence as support.
- `query_orca_manual_kg` for exact ORCA syntax, nesting, output meaning, and version support. Partial or related fragments are leads, not missing syntax.
- Current ORCA output for what this calculation actually selected and computed.

Load the chemistry skill that matches the requested observable:

- `ground-state-and-spin-energetics` for minima, spin states, gaps, and biradical character.
- `multireference-active-spaces` for CASSCF/RAS/DMRG spaces and natural occupations.
- `ligand-field-and-multiplets` for ligand-field parameters and multiplet models.
- `core-level-spectroscopy` for XAS, K/L edges, ROCIS, RIXS, and core excitations.
- `magnetic-resonance-and-spin-hamiltonians` for EPR, g tensors, ZFS, and spin Hamiltonians.
- `hyperfine-and-mossbauer` for contact density, EFG, hyperfine, and Mössbauer observables.
- `state-crossings-and-photochemistry` for MECPs, conical intersections, and excited-state paths.
- `molecular-magnetism-and-spin-phonon` for relaxation, magnetic states, and mode coupling.

For transition-metal tasks whose specialized direction is not initially clear, use `transition-metal-electronic-structure` as the short router.

## Author and execute inputs

Read [input and version guidance](references/input-and-version.md) when writing a complex, unfamiliar, multireference, property, or version-sensitive input. Use a small real smoke calculation when documentation remains ambiguous. A failed keyword or module invalidates that attempt, not the scientific question.

Read [remote execution guidance](references/remote-execution.md) before submitting or reusing a producer artifact. Independent branches may run together. An output-dependent calculation must wait for and inspect the producer evidence it depends on.

Write different branches and retries to distinct paths. Preserve the variables that the comparison requires to remain fixed. Describe a retry only by changes actually present in its submitted input.

## Inspect compact evidence first

- Start numerical inspection with `inspect_orca_electronic_structure`, narrowed to the needed atoms and orbitals. It reports aggregate printed MO composition as well as the largest individual AO rows; use the aggregate totals when describing metal, ligand, or angular-shell character.
- For excited-state calculations, inspect the printed state energy range, leading hole/particle orbitals, and oscillator strengths. These facts must agree with the requested valence, core, charge-transfer, or other target manifold.
- When both spin-free/scalar and SOC-corrected absorption tables are printed, use their explicit `spectrum_kind` labels and `brightest_transitions`; do not merge the tables or transfer edge labels and intensities from one to the other.
- Navigate long output using `retrieve_orca_output_evidence` for a few precise headings and `read_orca_output_section` for the selected occurrence. Do not dump whole outputs into the prompt.
- For a labelled numerical fact not covered by the structured parser, use `extract_orca_output_values` on one exact `record_id` and preferably one exact `section_id`. Define only the fields needed for the current decision. Treat the returned source span as evidence, not as an automatic scientific assignment.
- Tie important claims to the run, submitted input, job, parser record, and raw output section.

## Judge results proportionally

Normal ORCA termination establishes execution, not scientific validity. Before relying on a result, verify three concrete things:

1. the intended method/model and geometry/state were actually used;
2. the requested observable or state manifold appears in the output;
3. the evidence supports the precision and interpretation being claimed.

Do not reject an otherwise useful result merely because of a harmless warning, small numerical noise, an acknowledged approximation, or a limitation irrelevant to the requested conclusion. Explain its scope and continue. Conversely, a missing observable, wrong state manifold, unconverged defining step, misidentified orbital, or incomparable energy definition is not repaired by normal termination or polished prose.

Separate current computed facts, cited literature, and scientific inference. A proxy can inform interpretation but does not silently replace the requested result. A parameter is computed only when its program analysis ran successfully or a reproducible derivation identifies equations, source values, assumptions, and units.

Before the final answer, reconcile every headline claim with the actual evidence obtained. If a requested observable remains a proxy, an unconverged estimate, or absent, describe the useful result and that boundary together; do not call the whole task complete or physically validated. Start directly with the report: never expose scratch deliberation, hidden-reasoning markers, abandoned interpretations, repeated plans, or optional menus.

## Recover and finish

After failure, read the exact failure evidence once, identify the smallest invalidated assumption, consult the installed-version documentation, and try a scientifically valid supported route. Avoid repeating the same deterministic error. Continue unaffected work while independent background tasks run.

On callback, inspect the referenced operation once, incorporate the new observation, and reassess the original goal. A callback is not a command to stop. Before answering, reread `user_goal` and decide whether another reasonable calculation or evidence check would materially change an important conclusion. If so, continue; otherwise answer directly. A partial answer must identify the unavailable capability, evidence, data, or authorization that prevents further in-scope progress; do not turn unfinished routine work into an optional next step or a decision for the user.
