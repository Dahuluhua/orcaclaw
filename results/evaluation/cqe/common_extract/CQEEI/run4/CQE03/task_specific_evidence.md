## generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1

Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
species | final_<S^2> | deviation_from_0.75 | source_output | output_sha256
piperidine | 0.765576 | +0.015576 | piperidine_N_oxide_radical/piperidine_N_oxide_radical_opt.out | f79a4fb6c2f26ee1
pyridinium | 1.167254 | +0.417254 | pyridinium_N_oxide_cation_radical/pyridinium_N_oxide_cation_radical_opt.out | e8ca4cef22d59553
QA finding: pyridinium deviation=+0.417254, which is substantial relative to the ideal doublet value.
Recommended method adjustment: rerun and compare a spin-restricted open-shell reference (ROHF/cc-pVDZ), perform wavefunction-stability checks, and compare with a suitable unrestricted or restricted-open-shell DFT treatment before making quantitative stability claims.
Interpretation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
