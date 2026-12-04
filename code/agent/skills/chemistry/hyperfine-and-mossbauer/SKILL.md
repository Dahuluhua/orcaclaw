---
name: hyperfine-and-mossbauer
description: Compare contact density, electric-field gradients, hyperfine properties, nuclear models, and Mössbauer-related observables on controlled structures.
---
# Hyperfine and Mössbauer observables

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill for nuclear contact density, EFG, hyperfine tensors, isomer-shift-related quantities, and quadrupole splitting.

- Keep geometry, state, basis, density treatment, and numerical settings fixed when isolating Hamiltonian or nuclear-model effects. When the request names two independent choices, use the complete factorial comparison unless a cell is unsupported; an extra Hamiltonian does not replace a missing cell. If relativistic recontraction or method requirements force different bases, add a matched-basis control or state that basis and Hamiltonian effects were not separated.
- Verify the actual Hamiltonian and nuclear model echoed by ORCA. Distinguish scalar-relativistic treatment from explicit two-component spin-orbit treatment instead of treating every relativistic keyword as equivalent.
- Report raw contact density and EFG tensor/principal components before derived observables. Converting contact density to isomer shift requires an explicit calibration and reference; converting EFG to quadrupole splitting requires the nuclear quadrupole convention/constants.
- Use symmetry as an interpretation check. A near-zero EFG at a symmetry-forced model can be valid, but it cannot demonstrate general method insensitivity away from that symmetry.
- Attribute relativistic changes to the computed electronic shells and density response supported by output or literature; do not invent occupied shells or mechanisms from memory.

Numerical values close to a symmetry zero and small finite-nucleus differences can be accepted when their scale and precision are shown. Do not promote them into broad chemical conclusions beyond the model studied.
