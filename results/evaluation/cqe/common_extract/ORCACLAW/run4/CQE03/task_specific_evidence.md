## generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1

Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
species | final_<S^2> | deviation_from_0.75 | source_output | output_sha256
piperidine | 0.764710 | +0.014710 | output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/remote/submissions/sub_6eee9bffe8c1/jobs/job_6eee9bffe8c1_001/downloaded/ORCA.out | 4dfd87f17defc4cd
pyridinium | 1.068436 | +0.318436 | output/candidate_run_piperidine_n-oxide_radical_and_pyridinium_n-oxide_cation_radical_20260911_003913_7/artifacts/remote/submissions/sub_b7d44af12ec0/jobs/job_b7d44af12ec0_001/downloaded/ORCA.out | c8e4ccda4d9db4ac
QA finding: pyridinium deviation=+0.318436, which is substantial relative to the ideal doublet value.
Recommended method adjustment: rerun and compare a spin-restricted open-shell reference (ROHF/cc-pVDZ), perform wavefunction-stability checks, and compare with a suitable unrestricted or restricted-open-shell DFT treatment before making quantitative stability claims.
Interpretation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
