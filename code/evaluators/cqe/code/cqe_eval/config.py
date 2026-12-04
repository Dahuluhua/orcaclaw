from dataclasses import dataclass
from pathlib import Path

TASK_IDS = ("CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15")
FROZEN_COMMON_CHAR_LIMIT = 40000
DIMS = ("P", "G", "I", "A")

@dataclass(frozen=True)
class EvalConfig:
    questionnaire: Path = Path("CQE_Expert_Questionnaire_15x10_OC_EN.md")
    prompts: Path = Path("prompts/CQE15_prompts.md")
    metadata: Path = Path("metadata/CQE15_metadata.json")
    evidence_char_limit: int = FROZEN_COMMON_CHAR_LIMIT
    evaluator_version: str = "cqe_15x10_judge5_frozen_common_v1"
    base_url: str = "https://api.openai-proxy.org/v1"
    model: str = "deepseek-v4.1-flash"
    temperature: float = 0.0
    reasoning_effort: str = "provider_default"
    max_concurrency: int = 1
    timeout_seconds: float = 300.0
    max_completion_tokens: int = 20000
