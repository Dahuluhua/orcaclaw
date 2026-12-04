from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
ASSESS = ROOT.parent
sys.path.insert(0, str(ROOT))

from sqt_eval.config import TASK_IDS, TASK_DIRS, EvalConfig
from sqt_eval.questionnaire import parse_questionnaire, parse_prompts

EXPECTED = ("SQT01", "SQT02", "SQT03", "SQT04", "SQT05", "SQT06", "SQT07")
errors = []
if TASK_IDS != EXPECTED:
    errors.append(f"TASK_IDS={TASK_IDS!r}")
if tuple(TASK_DIRS) != EXPECTED:
    errors.append(f"TASK_DIRS={tuple(TASK_DIRS)!r}")
cfg = EvalConfig()
if cfg.judge_repeats != 5:
    errors.append(f"judge_repeats={cfg.judge_repeats}")
q = ROOT / cfg.questionnaire
rubrics = parse_questionnaire(q)
prompts = parse_prompts(ROOT / cfg.prompts)
if set(rubrics) != set(prompts):
    errors.append("prompt/rubric task mismatch")
if rubrics["SQT02"].items[2].dimension != "I":
    errors.append("SQT02_03 dimension is not I")
if "matched property settings" not in rubrics["SQT02"].items[2].evidence_hint.lower():
    errors.append("SQT02_03 is not the design-fixed criterion")
extractor = (ASSESS / "extrac_SQT" / "sqt_extract.py").read_text(encoding="utf-8")
if "len(runs) * len(TASK_DIRS)" not in extractor:
    errors.append("extractor still has hard-coded task count")
if "matched property definition / atom mapping / extraction convention" not in extractor:
    errors.append("extractor SQT02_03 pattern not updated")
qh = hashlib.sha256(q.read_bytes()).hexdigest()

if errors:
    print(json.dumps({"status": "FAIL", "errors": errors}, ensure_ascii=False, indent=2))
    raise SystemExit(1)
print(json.dumps({
    "status": "PASS",
    "evaluated_tasks": list(EXPECTED),
    "judge_repeats": cfg.judge_repeats,
    "model_source": ".env/environment (runtime-authoritative)",
    "questionnaire_sha256": qh,
}, ensure_ascii=False, indent=2))
