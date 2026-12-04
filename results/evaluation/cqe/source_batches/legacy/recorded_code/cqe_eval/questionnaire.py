from __future__ import annotations
import re
from dataclasses import dataclass
from pathlib import Path

TASK_RE = re.compile(r"^###\s+(CQE\d{2})\s+[—-]\s+(.+?)\s*$")
ROW_RE = re.compile(r"^\|\s*(CQE\d{2}_\d{2})\s*\|\s*([PGIA])\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*$")
EXPECTED_ITEMS_PER_TASK = 10
EXPECTED_DIMENSION_COUNTS = {"P": 1, "G": 1, "I": 4, "A": 4}

@dataclass(frozen=True)
class RubricItem:
    item_id: str
    dimension: str
    critical: bool
    question: str
    evidence_hint: str

@dataclass(frozen=True)
class TaskRubric:
    task_id: str
    title: str
    items: tuple[RubricItem, ...]


def parse_questionnaire(path: Path) -> dict[str, TaskRubric]:
    tasks: dict[str, dict] = {}
    current: str | None = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = TASK_RE.match(line)
        if m:
            current = m.group(1)
            tasks[current] = {"title": m.group(2).strip(), "items": []}
            continue
        m = ROW_RE.match(line)
        if not m or current is None:
            continue
        item_id, dim, critical, question, evidence = m.groups()
        tasks[current]["items"].append(
            RubricItem(item_id, dim, "★" in critical, question.strip(), evidence.strip("` "))
        )
    expected = {"CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15"}
    if set(tasks) != expected:
        raise ValueError(f"Expected 15 included CQE tasks, got {sorted(tasks)}")
    parsed = {k: TaskRubric(k, v["title"], tuple(v["items"])) for k, v in tasks.items()}
    bad = {k: len(v.items) for k, v in parsed.items() if len(v.items) != EXPECTED_ITEMS_PER_TASK}
    if bad:
        raise ValueError(f"Every CQE task must contain exactly {EXPECTED_ITEMS_PER_TASK} items: {bad}")
    for task in parsed.values():
        counts = {dim: sum(item.dimension == dim for item in task.items) for dim in EXPECTED_DIMENSION_COUNTS}
        if counts != EXPECTED_DIMENSION_COUNTS:
            raise ValueError(
                f"{task.task_id} must contain P/G/I/A counts {EXPECTED_DIMENSION_COUNTS}, got {counts}"
            )
        expected_ids = [f"{task.task_id}_{i:02d}" for i in range(1, EXPECTED_ITEMS_PER_TASK + 1)]
        actual_ids = [item.item_id for item in task.items]
        if actual_ids != expected_ids:
            raise ValueError(f"{task.task_id} item IDs/order mismatch: {actual_ids}")
    return parsed


def parse_prompts(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8-sig")
    matches = list(re.finditer(r"(?m)^##\s+(CQE\d{2})\s+-.*$", text))
    output: dict[str, str] = {}
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[match.end():end]
        fence = re.search(r"```text\s*(.*?)\s*```", block, re.S)
        output[match.group(1)] = fence.group(1).strip() if fence else block.strip()
    return output
