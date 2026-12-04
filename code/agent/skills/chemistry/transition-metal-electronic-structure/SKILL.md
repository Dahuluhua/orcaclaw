---
name: transition-metal-electronic-structure
description: Route transition-metal electronic-structure questions to the relevant ligand-field, active-space, spectroscopy, magnetic, or hyperfine skill.
---
# Transition-metal electronic structure

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill is only a chemistry router; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this short router when a transition-metal problem spans several electronic-structure observables or its specialized direction is initially unclear. The ORCA skill owns execution.

- Use `multireference-active-spaces` when orbital-space construction, natural occupations, static correlation, or state averaging controls the answer.
- Use `ligand-field-and-multiplets` for d-shell splitting, multiplet states, AILFT, or effective d-shell parameters.
- Use `core-level-spectroscopy` for metal L/K edges, ROCIS, XAS, or RIXS.
- Use `magnetic-resonance-and-spin-hamiltonians` for EPR g tensors, ZFS, or effective spin Hamiltonians.
- Use `hyperfine-and-mossbauer` for nuclear contact density, EFG, hyperfine, isomer shift, or quadrupole splitting.
- Use `molecular-magnetism-and-spin-phonon` for magnetic relaxation and vibrational modulation.

Load only the relevant specialized skills. For a task spanning two observables, keep their evidence distinct and combine them in the scientific interpretation rather than forcing one method to calculate both.
