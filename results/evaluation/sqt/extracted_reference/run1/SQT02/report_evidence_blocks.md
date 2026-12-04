## Reported three-way controlled comparison design

source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:9

```text
L9: ### What was computed
L10: 
L11: I ran three high-spin sextet (charge −1) single-point UKS/BP86 calculations on **the exact same fixed `fecl4.xyz`** (SHA256 `2756229d…`, identical in every cell), varying only the Hamiltonian and nuclear model:
L12: 
L13: | Cell | Hamiltonian | Nuclear model | Basis | ORCA treatment |
L14: |------|-------------|---------------|-------|----------------|
L15: | **A** | Nonrelativistic | point | def2-TZVP | `Relativistic treatment: Off` |
L16: | **B** | Two-component (X2C) | point | x2c-TZVPall | `X2C`, `FiniteNuc false` |
L17: | **C** | Two-component (X2C) | **finite (Gaussian)** | x2c-TZVPall | `X2C`, `FiniteNuc true` |
L18: 
L19: The Mössbauer observables are printed by the `%eprnmr` block (`nuclei = all Fe { fgrad, rho }`): **`RHO(0)`** (electron contact density ρ(0), the isomer-shift quantity) and the **EFG → `e²qQ` / `ΔE_Q`** (quadrupole-splitting quantity).
L20: 
L21: ### Numbers (all verified from parsed ORCA output)
L22: 
L23: | Quantity | A: NR + point | B: X2C + point | C: X2C + finite |
```

## Reported Fe57 density/EFG result table

source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:21

```text
L21: ### Numbers (all verified from parsed ORCA output)
L22: 
L23: | Quantity | A: NR + point | B: X2C + point | C: X2C + finite |
L24: |----------|---------------|----------------|-----------------|
L25: | **ρ(0)** [a.u.⁻³] | 11 582.282 | 13 656.155 | 13 654.724 |
L26: | ΔE_Q [mm/s] | 0.000000 | 0.000000 | 0.000000 |
L27: | e²qQ [MHz] | 0.000000 | 0.000004 | 0.000004 |
L28: 
L29: ### Effects isolated
L30: 
L31: - **Relativistic (A → B, point nucleus held fixed):** ρ(0) changes by **+2073.87 a.u.⁻³ = +17.9 %**.
L32: - **Finite-nucleus (B → C, X2C held fixed):** ρ(0) changes by **−1.431 a.u.⁻³ = −0.0105 %**.
```

## Reported isolated relativistic and finite-nucleus effects

source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:29

```text
L29: ### Effects isolated
L30: 
L31: - **Relativistic (A → B, point nucleus held fixed):** ρ(0) changes by **+2073.87 a.u.⁻³ = +17.9 %**.
L32: - **Finite-nucleus (B → C, X2C held fixed):** ρ(0) changes by **−1.431 a.u.⁻³ = −0.0105 %**.
L33: - **EFG / ΔE_Q:** exactly zero in every cell.
L34: 
L35: ### Conclusion
L36: 
L37: **The isomer-shift-related quantity (ρ(0)) is decisively more sensitive** — and by an enormous margin — to *both* methodological choices. The quadrupole-splitting-related quantity (EFG/ΔE_Q) is completely insensitive to them in this model.
```

## Reported sensitivity conclusion

source=session/e03afd0c-17c8-435f-a828-a8ce2ed47ea7.trajectory.jsonl#model.completed.10.assistantTexts.5:35

```text
L35: ### Conclusion
L36: 
L37: **The isomer-shift-related quantity (ρ(0)) is decisively more sensitive** — and by an enormous margin — to *both* methodological choices. The quadrupole-splitting-related quantity (EFG/ΔE_Q) is completely insensitive to them in this model.
L38: 
L39: More precisely, two distinct statements hold:
L40: 
L41: 1. **Relativity dominates ρ(0):** a +17.9 % shift, consistent with the literature (Filatov *et al.*, *J. Chem. Phys.* 2007, 127, and Neese, *Inorg. Chim. Acta* 2002 — the latter auto-cited by ORCA for exactly this calculation). The scalar relativistic contraction of the Fe core raises the contact density sharply.
L42: 
L43: 2. **The finite-nucleus correction to ρ(0) is small but real** (−0.0105 %), an order of magnitude *smaller* than the relativistic term.
L44: 
L45: **Important caveat on the EFG:** the zero EFG is **forced by symmetry**, not by method choice. This idealized T_d benchmark has a cubic Fe site, so the field-gradient tensor is exactly traceless-and-zero by symmetry — *every* method, point or finite nucleus, NR or relativistic, gives ΔE_Q = 0.000 mm/s. Consequently, "the EFG is insensitive" is a **symmetry artifact of T_d** and does **not** constitute a general physical statement about finite-nucleus or relativistic effects on the EFG. To actually probe EFG sensitivity you would need a symmetry-lowered geometry (e.g. a distorted D2d / C2v [FeCl4]⁻), where the EFG is non-zero and would respond to both treatments.
```
