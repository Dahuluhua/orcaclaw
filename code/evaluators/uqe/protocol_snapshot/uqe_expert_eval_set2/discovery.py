from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from .config import TASK_DIR_HINTS


RUN_RE = re.compile(r"_level(?P<level>[12])_(?P<run>\d+)$", re.I)
OC_GROUP_RE = re.compile(r"^(?:UQE(?P<n>0[1-9]|1[0-2])|Q(?P<q>[1-6])\s*L(?P<level>[12]))$", re.I)


@dataclass(frozen=True)
class RunSource:
    system: str
    task_id: str
    run_id: str
    root: Path
    physical_run_n: int = 1


def discover_uqe_runs(uqe_root: Path) -> dict[str, list[RunSource]]:
    found: dict[str, list[RunSource]] = {f"UQE{2 * (q - 1) + level:02d}": [] for q in range(1, 7) for level in (1, 2)}
    for qid, top_name in TASK_DIR_HINTS.items():
        top = uqe_root / top_name
        if not top.exists():
            continue
        for path in top.iterdir():
            if not path.is_dir():
                continue
            match = RUN_RE.search(path.name)
            if not match:
                continue
            task_id = f"UQE{2 * (int(qid[1:]) - 1) + int(match.group('level')):02d}"
            found[task_id].append(
                RunSource(system="UQE", task_id=task_id, run_id=match.group("run"), root=path)
            )
    for task_id in found:
        found[task_id].sort(key=lambda run: int(run.run_id))
    return found


def discover_oc_runs(oc_root: Path) -> dict[str, list[RunSource]]:
    found: dict[str, list[RunSource]] = {f"UQE{2 * (q - 1) + level:02d}": [] for q in range(1, 7) for level in (1, 2)}
    if not oc_root.exists():
        return found
    for group in oc_root.iterdir():
        if not group.is_dir():
            continue
        match = OC_GROUP_RE.match(group.name)
        if not match:
            continue
        task_id = f"UQE{int(match.group('n')) if match.group('n') else 2 * (int(match.group('q')) - 1) + int(match.group('level')):02d}"
        found[task_id].append(
            RunSource(system="OC", task_id=task_id, run_id="1", root=group)
        )
    return found


def validate_discovery(uqe: dict[str, list[RunSource]], oc: dict[str, list[RunSource]], expected_uqe_runs: int = 10) -> list[str]:
    warnings: list[str] = []
    for task_id in sorted(uqe):
        if len(uqe[task_id]) != expected_uqe_runs:
            warnings.append(f"{task_id}: expected {expected_uqe_runs} UQE runs, found {len(uqe[task_id])}")
        if len(oc.get(task_id, [])) != 1:
            warnings.append(f"{task_id}: expected 1 OC run, found {len(oc.get(task_id, []))}")
    return warnings
