from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


SET2_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = SET2_ROOT.parent
DATASET_ROOT = PROJECT_ROOT.parent
RELEASE_ROOT = Path(__file__).resolve().parents[5]


@dataclass(frozen=True)
class EvalConfig:
    questionnaire: Path = SET2_ROOT / "UQE_Expert_Questionnaire_12x10_binary.md"
    prompts: Path = SET2_ROOT / "prompts" / "UQE_baseline_prompts.md"
    uqe_root: Path = RELEASE_ROOT / "baseline_raw" / "UQE_best5"
    oc_root: Path = RELEASE_ROOT / "results" / "raw_runs" / "UQE_12_runs_final" / "run1"
    oc_extra_script: Path = DATASET_ROOT / "OC_extra" / "oc_uqe_keyword_extract.py"
    oc_extra_root: Path = PROJECT_ROOT / "cache" / "oc_extra_OC_UQE2_v1"
    oc_extra2_script: Path = PROJECT_ROOT / "scripts" / "oc_extra2_extract.py"
    oc_extra2_root: Path = PROJECT_ROOT / "cache" / "oc_extra2_OC_UQE2_v1"
    output_root: Path = SET2_ROOT / "outputs"
    base_url: str = "https://api.chatanywhere.tech/v1"
    model: str = "deepseek-v4.1-flash"
    temperature: float = 0.0
    max_concurrency: int = 1
    timeout_seconds: float = 900.0
    max_completion_tokens: int = 52000
    judge_repeats: int = 5
    random_seed: int = 20260812
    evidence_char_limit: int = 10000
    uqe_run: int | None = None
    mirror_positions: bool = False
    extract_mode: str = "common_v3"
    expected_uqe_runs: int = 5
    pairing_manifest: Path | None = None
    oc_physical_run: int | None = None
    uqe_common_extract_root: Path | None = None
    oc_common_extract_root: Path | None = None


TASK_DIR_HINTS = {
    "Q1": "Organic",
    "Q2": "Inorganic",
    "Q3": "carbocations",
    "Q4": "RingStrain",
    "Q5": "PKA",
    "Q6": "TDDFT",
}
