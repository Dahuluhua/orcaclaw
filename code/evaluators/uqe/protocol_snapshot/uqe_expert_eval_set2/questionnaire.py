from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


TASK_RE = re.compile(r"^###\s+(UQE(?:0[1-9]|1[0-2]))\s+[—-]\s+(.+?)\s*$")
ROW_RE = re.compile(r"^\|\s*(UQE(?:0[1-9]|1[0-2])_\d{2})\s*\|\s*Core\s*\|(.+)$")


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
    focus: str
    items: tuple[RubricItem, ...]


def parse_questionnaire(path: Path) -> dict[str, TaskRubric]:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    tasks: dict[str, dict] = {}
    current: str | None = None
    focus = ""

    for line in lines:
        heading = TASK_RE.match(line)
        if heading:
            current = heading.group(1)
            tasks[current] = {"title": heading.group(2).strip(), "focus": "", "items": []}
            focus = ""
            continue
        if current and line.startswith("重点："):
            focus = line.removeprefix("重点：").strip()
            tasks[current]["focus"] = focus
            continue
        row = ROW_RE.match(line)
        if not row or current is None:
            continue
        cells = [cell.strip() for cell in ("|" + row.group(2)).strip("|").split("|")]
        if len(cells) < 4:
            raise ValueError(f"Malformed questionnaire row: {line}")
        dimension, critical, question, evidence_hint = cells[:4]
        tasks[current]["items"].append(
            RubricItem(
                item_id=row.group(1),
                dimension=dimension,
                critical="★" in critical,
                question=question,
                evidence_hint=evidence_hint.strip("` "),
            )
        )

    parsed = {
        task_id: TaskRubric(
            task_id=task_id,
            title=data["title"],
            focus=data["focus"],
            items=tuple(data["items"]),
        )
        for task_id, data in tasks.items()
    }
    expected = {f"UQE{2 * (q - 1) + level:02d}" for q in range(1, 7) for level in (1, 2)}
    if set(parsed) != expected:
        raise ValueError(f"Expected 12 task rubrics, found {sorted(parsed)}")
    bad = {task: len(r.items) for task, r in parsed.items() if len(r.items) != 10}
    if bad:
        raise ValueError(f"Every task must have 10 Core items; got {bad}")
    return parsed


def parse_prompts(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8-sig")
    matches = list(re.finditer(r"(?m)^##\s+(UQE(?:0[1-9]|1[0-2]))\s+-.*$", text))
    prompts: dict[str, str] = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        prompts[match.group(1)] = text[match.start():end].strip()
    return prompts
