---
name: multireference-active-spaces
description: Construct and compare chemically identified multireference orbital spaces using occupations, composition, symmetry partners, and state evidence.
---
# Multireference active spaces

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

An active space is identified orbitals and electrons, not a `nel/norb` label.

## Construct the space from evidence

- Obtain a suitable spatial-orbital representation. Do not merge alpha and beta indices from an unrestricted determinant.
- Inspect the complete intended set using per-MO composition. Use aggregated element and angular-shell totals; an individual AO percentage is only one component of an MO.
- Derive the active-electron count from the occupations of selected orbitals. Adding occupied ligand or bonding combinations normally changes `nel`; extra near-empty orbitals do not prove that metal-ligand bonding entered the space.
- Include complete chemically or symmetry-related partner sets. Unexpected loss of degeneracy at fixed high symmetry is a reason to inspect orbital imbalance before treating it as physical.
- Verify the runtime effective orbital range, electron count, selector result, root coverage, convergence, occupations, and composition. Requested settings and nearby MO numbers are not runtime identity evidence.
- Natural orbitals are not automatically localized orbitals. Establish localization from an explicit localization analysis, atom-summed composition, or a suitable real-space/correlation measure; the largest individual AO row does not show that an orbital or unpaired electron belongs to one center.

## Compare spaces scientifically

Track the same physical states across spaces using energies plus configuration, symmetry, occupation, or other available character. Use natural occupations to discuss correlation after orbital identity is established; occupations alone do not prove bonding or localization. Report the occupations directly unless a named, defined biradical or unpaired-electron index and its equation are actually evaluated; do not invent a percentage of an idealized configuration.

An enlarged space can be useful even when a warning or a few occupations are numerically imperfect. Decide whether the issue affects state identity or the requested conclusion. If the defining orbital selection rotated away, failed to converge, or lacks composition evidence, limit the interpretation and repair the construction.

State-energy stability, fitted-parameter stability, and orbital-character stability are different observations. Do not substitute one for another.

New orbitals remaining near integer occupation indicate little additional static correlation in those orbitals. It does not prove that dynamic correlation is complete, that the smaller space is quantitatively converged, or that a calculated energy gap is reliable.
