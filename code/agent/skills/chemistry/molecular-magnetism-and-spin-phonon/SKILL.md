---
name: molecular-magnetism-and-spin-phonon
description: Plan molecular-magnetism, spin-phonon coupling, vibrational-mode sensitivity, and temperature-dependent relaxation calculations from an authoritative structure.
---
# Molecular magnetism and spin-phonon coupling

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill when the target is magnetic-state splitting, vibrational modulation, relaxation pathways, or temperature-dependent magnetic relaxation.

## Structure and electronic model

- Honor an explicitly required crystallographic source. Resolve the exact CIF, select one complete chemically correct molecule, document removed disorder/solvent or proton choices, and preserve the extracted coordinates. When a DOI, deposition identifier, or supporting-information source is supplied, try a focused literature ingestion/acquisition route as well as local and geometry resolvers before declaring it unavailable; an empty cached literature answer alone is not an acquisition attempt. If the authoritative structure cannot be obtained, do not replace it with a guessed geometry.
- Establish the low-energy electronic states, SOC/ZFS or crystal-field model, and enough roots to cover thermally and virtually accessible relaxation channels. Test state-number stability before mode coupling.
- Obtain a consistent Hessian/normal-mode basis on the stated molecular or environmental model. Record frequency, normalization, displacement convention, and symmetry for each mode used.

## Mode coupling and relaxation

- Evaluate positive and negative displacements at more than one small amplitude when needed to distinguish a derivative from nonlinear or numerical noise. Recompute the same magnetic observable and track the same states at every displacement.
- Rank or discuss important modes from explicit derivatives/couplings and their participation in the relevant relaxation mechanism, not from frequency or visual motion alone.
- A temperature-dependent relaxation time requires a defined dynamical model and its inputs, such as direct, Raman, Orbach, tunnelling, phonon density, linewidth, or environmental assumptions. Static ZFS/SOC derivatives alone do not determine an absolute lifetime curve.
- Test sensitivity to state coverage, displacement size, and structural treatment when those choices materially affect the result.

Partial results such as state splittings or mode derivatives can still be valuable when labelled as such. Do not turn them into absolute relaxation times without the missing dynamical model and evidence.

If an indispensable licensed or unavailable structure remains unobtainable, report the exact missing source and stop there. Unless the user asked how to unblock the task, do not turn that boundary into a request for the user to supply data or a promise of future work.
