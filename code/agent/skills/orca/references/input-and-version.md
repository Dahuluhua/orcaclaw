# ORCA input and version guidance

Use this reference for unfamiliar modules, multireference inputs, specialized properties, restart orbitals, and syntax whose behavior may vary by ORCA version.

## Documentation and smoke tests

- Compare the manual source version and structured version evidence with the version reported by the real server probe.
- A manual edition is source provenance, not the version in which every documented feature was introduced. A newer manual can document behavior that already existed in older releases. Infer a compatibility boundary only from an explicit introduced/changed/removed statement, version-matched authoritative documentation, or a focused runtime test that verifies the exact effective setting; the difference between the manual label and runtime version is not itself evidence of incompatibility.
- Preserve the nesting of a complete same-section manual template. Similar option names in adjacent modules are not interchangeable.
- Treat partial literal coverage and isolated option fragments as leads only. They do not establish a complete input, required reference, module compatibility, or option nesting. Retrieve the complete relevant manual section when available; otherwise verify the proposed combination with a small real calculation before relying on it.
- If exact syntax or meaning remains uncertain, submit a small real calculation before an expensive dependent job. Inspect whether the intended module ran and whether ORCA echoed the expected effective settings.
- Rejected guessed keyword forms establish only that those exact inputs failed. They do not prove that the capability is absent or belongs to a later version. Claim an installed-version boundary only from version-matched authoritative documentation, an explicit program capability message, or a complete supported route whose defining module is demonstrably unavailable; otherwise report the attempted forms and continue searching for a valid route.
- When a version-sensitive route remains ambiguous, choose and run the smallest test that distinguishes the interpretations, inspect what the installed program actually selected, then either use the verified form or move to the best supported route. This is routine method selection: continue the requested task without asking the user to choose among computational routes.
- Input artifact validation checks only the facts it reports. `preflight_status: pending` is not scientific validation or proof that all syntax is accepted.

## Orbital inputs and active-space mechanics

- ORCA parameterized notation such as `CASSCF(N,M)` is conceptual. Use `! CASSCF` and specify `nel`, `norb`, multiplicities, roots, and weights in `%casscf`.
- Automatic selectors may override requested `nel`/`norb`; identify the effective space from runtime output.
- `MOREAD` and a matching `%moinp` make ORCA read the staged orbital file. Uploading `seed.gbw` alone does not reuse it. Reading a GBW supplies starting orbitals; it does not select or chemically identify an active space.
- Population-printing keywords are diagnostics. They do not import, reorder, constrain, or select orbitals.
- Alpha and beta MO indices from an unrestricted determinant are channel-local spin orbitals, not a shared spatial-orbital list.
- Retain and reuse the exact artifact the method requires. GBW, UNO, UNSO, QRO, and natural-orbital files are not interchangeable.

For CASSCF `RIJCOSX` or `TrafoStep RI`, follow the installed manual's auxiliary-basis requirements. A `/J` basis supplies AuxJ, not automatically AuxC.

## Comparisons

Keep geometry, Hamiltonian, basis, reference/state treatment, root averaging, and energy definition consistent wherever they must be comparable. Root ordinals do not establish state identity. Relative root energies may reset within state or multiplicity blocks; use an explicit common-zero table or comparable absolute roots.
