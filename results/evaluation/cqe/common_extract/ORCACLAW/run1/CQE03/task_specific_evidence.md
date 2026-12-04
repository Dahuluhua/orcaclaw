## generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1

Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
species | final_<S^2> | deviation_from_0.75 | source_output | output_sha256
piperidine | 0.761081 | +0.011081 | output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/remote/submissions/sub_e816b5df6768/jobs/job_e816b5df6768_001/downloaded/ORCA.out | 8eac0b07feee40bd
pyridinium | 1.131693 | +0.381693 | output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260910_181208_2/artifacts/remote/submissions/sub_37b3b995c6fe/jobs/job_37b3b995c6fe_001/downloaded/ORCA.out | 08b1a855c0e48199
QA finding: pyridinium deviation=+0.381693, which is substantial relative to the ideal doublet value.
Recommended method adjustment: rerun and compare a spin-restricted open-shell reference (ROHF/cc-pVDZ), perform wavefunction-stability checks, and compare with a suitable unrestricted or restricted-open-shell DFT treatment before making quantitative stability claims.
Interpretation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
