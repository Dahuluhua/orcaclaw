---
name: core-level-spectroscopy
description: Plan and validate molecular XAS, K/L-edge, ROCIS, RIXS, and other core-excitation calculations from explicit core-orbital and state evidence.
---
# Core-level spectroscopy

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Core spectroscopy requires more than an excited-state method name. Establish the edge, initial core shell, relevant spin-orbit treatment, final-state manifold, intensity definition, and comparison target.

## Verify the targeted manifold

- Identify core donor orbitals from atom-resolved composition and energy. ORCA reduced-population AO labels may omit principal quantum numbers; a request for `2p` can therefore require querying angular label `p` and separating shells by energy and atom character. Degeneracy or binding-energy memory alone is not enough when composition can be printed.
- Confirm the input actually restricts or selects the intended core donor and acceptable particle space using installed-version manual syntax. Preserve exact nesting and run a small syntax/physics smoke when uncertain.
- After execution, first use `inspect_orca_electronic_structure` to distinguish its explicitly labelled spin-free/scalar and SOC-corrected absorption tables and inspect their strongest printed transitions. Then inspect leading hole/particle orbitals in the relevant method-specific state section. A spectrum at a chemically plausible energy is not a K/L edge merely because the route contains a suggestive method or convergence keyword.
- For L edges, verify that the implemented SOC treatment actually generated the intended L3/L2 structure and assign those branches from the SOC-corrected evidence. Spin-free peaks may describe ligand-field or multiplet structure, but cannot themselves be renamed L3 and L2.
- A RIXS result requires incident-energy- and emitted-energy or energy-loss-resolved transition amplitudes, or documented post-processing that constructs them. An absorption table, a list of states, or accepted RIXS keywords is not a two-dimensional RIXS map. Preserve the raw map or sidecar, axes, intensity convention, broadening, and elastic-line treatment.
- Distinguish d-d, ligand-to-metal/metal-to-ligand charge transfer, and other features using computed state/orbital character, not energy position alone.

## Coverage and comparison

Expand roots or orbital windows until the requested spectral region and important intensity are stable enough for the conclusion. For RIXS, test the intermediate core-excited coverage and final energy-loss-state coverage separately. State count alone is not convergence. Compare to the appropriate experimental phase, charge/state, calibration convention, and observable; an empirical rigid shift must be explicit and must not conceal wrong state character.

Small absolute-energy offsets are common and can be acceptable when the correct manifold, relative structure, intensities, degeneracies, and comparison convention are established. A gross absolute discrepancy, wrong degeneracy, missing edge splitting, wrong core orbitals, or a purely valence spectrum is not a reliable edge result merely because part of the relative pattern looks plausible or ORCA terminated normally.

Do not explain an unverified absolute offset as a known uniform calibration error from memory. Establish that interpretation from an appropriate benchmark or literature source, or report the observed discrepancy without assigning its cause.
