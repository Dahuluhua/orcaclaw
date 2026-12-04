---
name: magnetic-resonance-and-spin-hamiltonians
description: Compute and interpret EPR g tensors, hyperfine/ZFS tensors, principal axes, and effective spin-Hamiltonian parameters.
---
# Magnetic resonance and spin Hamiltonians

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill for EPR g values, hyperfine tensors, zero-field splitting, and comparisons of magnetic tensors across chemically different systems.

- Establish the optimized structure, charge, multiplicity, and electronic-state character before interpreting a tensor. When a stable equilibrium structure is requested, verify the relevant Hessian rather than equating optimization convergence with a minimum. Do not force symmetry when the request asks whether the structure distorts.
- Keep electronic terminology consistent with electron count and multiplicity: a doublet monoradical is not a biradical, and a molecular term symbol requires the relevant geometry/symmetry and state evidence.
- Choose a method and relativistic/SOC treatment appropriate to the source of the tensor. A strategy adequate for a light-atom radical need not describe an orbitally near-degenerate transition-metal ion; change methods when the physical approximations differ.
- Verify that the relativistic Hamiltonian and property module actually ran. A relativistic basis name alone does not activate a relativistic Hamiltonian.
- Report the tensor convention, three principal values, ordering convention, and principal-axis orientation or molecular relation when requested. Compare like definitions rather than sorted numbers without axes.
- Distinguish a molecular-spin `S` tensor from an effective pseudospin or individual Kramers-doublet tensor. For a SOC/multireference result, identify the selected SOC state or doublet and demonstrate the effective-spin/ZFS mapping before comparing it with a perturbative DFT tensor.
- Interpret shifts using computed SOMO/state composition and SOC couplings. Do not infer mechanism from anisotropy magnitude or term labels alone. In particular, an orbital-singlet ground term does not acquire unquenched first-order orbital angular momentum merely because an orbitally degenerate excited term is nearby.
- For ZFS or strongly multiconfigurational ions, test state/root coverage and the stability of the effective spin-Hamiltonian mapping.

Modest basis, geometry, or numerical sensitivity can be reported as uncertainty rather than treated as failure. A tensor from the wrong electronic state, missing SOC/property calculation, or an unjustified single-reference description cannot support the requested mechanism merely because values were printed.
