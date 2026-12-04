---
name: state-crossings-and-photochemistry
description: Locate and assess MECPs, conical intersections, excited-state paths, state character changes, and crossing-topology evidence.
---
# State crossings and photochemistry

For any calculation task, read the [ORCA workflow foundation](../../orca/SKILL.md) before planning or execution. This skill adds observable-specific validation; it does not replace the workflow's autonomy, version-checking, recovery, or completion guidance.

Use this skill for minimum-energy crossing points, conical intersections, photochemical paths, and changes in electronic character between regions.

- Define which electronic states and Hamiltonian are being intersected. Track state character along the path using configurations, natural transition orbitals, occupations, or other appropriate evidence; root number alone is unsafe near crossings.
- Optimize each requested minimum and locate the crossing with a method that represents both states consistently. Energies from state-specific and state-averaged orbital optimizations are different energy definitions; do not subtract them as a quantitative barrier without a common evaluation or validated correction.
- Distinguish a sampled path, a bracketed crossing, and an optimized minimum-energy crossing. A sign change along a chosen interpolation shows that the two surfaces cross somewhere on that path; linear interpolation of the gap does not locate an MECP, establish that it is the lowest crossing, or provide a stationary crossing energy. An optimizer failure, oscillating roots, or NaN gradients are failures near a difficult region, not evidence of degeneracy.
- For a same-spin conical intersection, first demonstrate near-degeneracy at the same geometry. A materially nonzero smallest sampled gap is not a bracketed or near crossing merely because it is lower than the Franck-Condon gap. Then provide topology evidence such as branching-plane gradient-difference and derivative-coupling directions or a local multidirectional energy-splitting scan around that same point. State-character exchange, a dark transition, or a few widely separated geometries alone do not prove a conical intersection.
- If a crossing optimizer is unavailable or fails, use a scientifically motivated local scan with enough independent coordinates to report the smallest sampled gap and state character. This can identify a candidate region, but it cannot be called the lowest crossing or replace a converged stationary crossing.
- For different-spin surfaces, distinguish a MECP from a conical intersection. Report an MECP energy relative to both minima only after a converged crossing or clearly label a path bracket as an estimate.
- Read SOC only from an explicitly labelled spin-orbit matrix-element or state-mixing quantity whose units and state pair are established. A SOC-corrected absorption/CD table, oscillator strength, rotatory strength, or transition-moment component is not itself a SOC matrix element.
- A static SOC value or barrier alone does not determine a lifetime. Without a rate model and relevant vibrational/environmental inputs, limit the conclusion to whether the computed landscape and coupling favor or disfavor intersystem crossing; do not claim a long or short lifetime.

Small residual gaps or imperfect gradients may be acceptable when method and optimizer tolerances explain them and topology is otherwise supported. A crossing between misidentified roots or inconsistent models is a defining error.
