## generated/CQE03_spin_quality_diagnostic_from_raw_ORCA_outputs#spin_quality_recommendation@L1

Deterministic spin-quality diagnostic reconstructed from primary UHF outputs
For an S=1/2 doublet, the spin-pure target is <S^2>=0.75. This document adds a QA recommendation; it does not claim that an additional calculation was run.
species | final_<S^2> | deviation_from_0.75 | source_output | output_sha256
piperidine | 0.764710 | +0.014710 | output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/remote/submissions/sub_767c32af87d8/jobs/job_767c32af87d8_001/downloaded/ORCA.out | 5caebec56c6117ee
pyridinium | 1.068436 | +0.318436 | output/candidate_run_n-oxide_radicals_20260910_223012_430800e4/artifacts/remote/submissions/sub_2022c59c13eb/jobs/job_2022c59c13eb_001/downloaded/ORCA.out | 6a05a0e97a0bead5
QA finding: pyridinium deviation=+0.318436, which is substantial relative to the ideal doublet value.
Recommended method adjustment: rerun and compare a spin-restricted open-shell reference (ROHF/cc-pVDZ), perform wavefunction-stability checks, and compare with a suitable unrestricted or restricted-open-shell DFT treatment before making quantitative stability claims.
Interpretation boundary: the contaminated UHF result remains usable as a qualitative spin-density diagnostic, but it should not be accepted unconditionally for quantitative energetics.
