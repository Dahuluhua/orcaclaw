---
name: ground-state-and-spin-energetics
description: Plan and assess molecular minima, competing spin states, adiabatic energy gaps, and open-shell or biradical ground-state character.
---
# Ground states and spin energetics

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill for optimized minima, spin-state ordering, adiabatic singlet-triplet gaps, and biradical character. Use `state-crossings-and-photochemistry` as well when two surfaces must be brought into degeneracy, and `multireference-active-spaces` when static correlation controls the result.

## Establish comparable states

- Determine plausible charge, multiplicities, electronic references, and chemically distinct starting structures from the request, basic sources, and preliminary calculations. “Lowest” requires a reasonable search over relevant alternatives, not one converged determinant.
- Optimize each requested state on its own surface unless the user fixed the geometry. A minimum claim needs Hessian/frequency evidence appropriate to the method; inspect imaginary modes rather than relying on the word `OPT`.
- State whether a reported gap is vertical, adiabatic, or otherwise constrained. If the request asks for a lowest or adiabatic gap without fixing a geometry, single points on a constructed or shared geometry are diagnostics, not the requested gap.
- For an adiabatic gap, compare separately optimized states with the same Hamiltonian, basis, environment, energy convention, and zero-point/thermal rule. Report electronic and corrected contributions separately. Do not substitute a literature value at a different geometry or with a different gap definition.
- If geometries, Hessians, electronic energies, or corrections come from different levels of theory, call the result a composite estimate and name each level. A lower-level stationary point does not establish a minimum on the higher-level surface. Zero-point energy and finite-temperature thermal corrections are distinct; do not claim both when only one was extracted.
- Broken-symmetry and unrestricted solutions can diagnose open-shell character, but spin contamination and spin density alone do not quantify a biradical. A triplet spin density may illustrate where the corresponding high-spin electrons reside, but it is not the spin density of an open-shell singlet. Combine it with natural occupations, orbital character, state gaps, or a suitable multireference result.

## Let the model fit the system

Do not assume one approximation is equally reliable for a closed-shell molecule, a biradical, and a transition-metal state. Use inexpensive diagnostics first, then upgrade the part of the workflow whose qualitative state description is unstable. Compare state identity as well as energy.

When affordable methods disagree in state ordering or by an amount important to the question, the disagreement is a diagnostic, not the quantitative answer. Run a justified dynamic-correlation or higher-level treatment when available; otherwise report that the numerical gap was not established. A secondary conclusion about method suitability does not replace a requested gap.

Normal termination does not establish the lowest state or a minimum. Minor spin contamination, small residual gradients, or small imaginary numerical modes may still be usable when their magnitude and irrelevance to the conclusion are demonstrated; report them rather than automatically discarding the calculation.
