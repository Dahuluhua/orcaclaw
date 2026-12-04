---
name: ligand-field-and-multiplets
description: Compute and interpret transition-metal ligand-field splitting, multiplet states, AILFT projections, and effective d-shell parameters.
---
# Ligand fields and multiplets

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill when the requested result includes d-shell splitting, spectroscopic terms, multiplet energies, 10Dq-like quantities, Racah/Slater-Condon parameters, or AILFT.

- Establish the relevant oxidation/spin configuration and state manifold from cited chemistry and computed evidence. Multiplicity and root ordinal do not themselves name a spectroscopic term; use printed symmetry/term information or label a symmetry-supported assignment as inference.
- Include enough spin/state blocks to determine the requested one-electron and interelectronic-repulsion parameters. A high-spin-only block can leave parts of a multiplet model underdetermined.
- Treat a parameter set as quantitative only when its definition, projection/model space, source states, units, and fit diagnostic are present. Report the program residual with the parameters.
- Derive scalar ligand-field summaries from the printed matrix only with explicit equations, units, orbital grouping, and symmetry assumptions.
- Compare parameter sets only when both sides use the same definition and projection with scientifically comparable state treatment. If the enlarged calculation cannot produce the same projection, compare state energies, occupations, and character separately; those changes do not identify which fitted coefficient changed and do not complete a requested parameter comparison.
- Before calling a space "metal-ligand bonding enlarged," verify that the named occupied bonding combinations and their electrons entered the runtime active space. Adding empty correlating or antibonding orbitals while leaving the active-electron count unchanged is a different test.
- A small residual does not prove the underlying electronic-state model is appropriate, while a moderate residual does not automatically make every qualitative trend useless. Match the strength of the conclusion to the actual fit and state evidence.

Use `multireference-active-spaces` whenever the answer depends on which metal, ligand, bonding, or correlating orbitals were included.
