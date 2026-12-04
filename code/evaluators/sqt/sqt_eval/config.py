from dataclasses import dataclass
from pathlib import Path

TASK_IDS = ("SQT01", "SQT02", "SQT03", "SQT04", "SQT05", "SQT06", "SQT07")
TASK_DIRS = {
    "SQT01": "SQT01",
    "SQT02": "SQT02",
    "SQT03": "SQT03",
    "SQT04": "SQT04",
    "SQT05": "SQT05",
    "SQT06": "SQT06",
    "SQT07": "SQT07",
}

@dataclass(frozen=True)
class EvalConfig:
    questionnaire: Path = Path("SQT_Completion_Questionnaire_7x10_binary.md")
    prompts: Path = Path("prompts/SQT7_prompts.md")
    evidence_char_limit: int = 16000
    base_url: str = "https://api.openai-proxy.org/v1"
    # Fallback only. In normal runs, .env / environment variables take priority.
    model: str = "deepseek-v4-flash"
    temperature: float = 0.0
    reasoning_effort: str = "provider_default"
    max_concurrency: int = 1
    timeout_seconds: float = 240.0
    max_completion_tokens: int = 30000
    judge_repeats: int = 5
    evaluator_version: str = "sqt_completion_selected7_sqt02_fixed_5judge_envfirst_v2"
