from __future__ import annotations
import csv
from pathlib import Path
from .config import TASK_IDS


def _direct_mapping(root: Path) -> dict[str, Path] | None:
    """Return a normalized mapping for the retained CQE 15-task protocol.

    The ORCACLAW export uses CQE1..CQE15 while the frozen protocol uses
    zero-padded IDs.  Accept both spellings but reject ambiguous duplicates.
    """
    mapping: dict[str, Path] = {}
    for task in TASK_IDS:
        number = int(task[3:])
        candidates = [root / task, root / f"CQE{number}"]
        found = [path for path in candidates if path.is_dir()]
        unique = list(dict.fromkeys(found))
        if len(unique) != 1:
            return None
        mapping[task] = unique[0]
    return mapping


def discover(root: Path, manifest: Path | None = None) -> dict[str, dict[str, Path]]:
    """Discover CQE task roots.

    Accepted layouts:
      root/CQE1..CQE15 or zero-padded forms (one run)
      root/run1/... or root/R1/...                      (multiple runs)
      CSV manifest with columns run_id,task_id,path  (arbitrary layout)
    """
    if manifest is not None:
        rows: dict[str, dict[str, Path]] = {}
        with manifest.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                run_id = str(row.get("run_id", "")).strip()
                task_id = str(row.get("task_id", "")).strip()
                raw_path = str(row.get("path", "")).strip()
                if not run_id or task_id not in TASK_IDS or not raw_path:
                    raise ValueError(f"Malformed dataset manifest row: {row}")
                path = Path(raw_path)
                if not path.is_absolute():
                    path = (root / path).resolve()
                if not path.is_dir():
                    raise FileNotFoundError(path)
                rows.setdefault(run_id, {})[task_id] = path
        for run_id, mapping in rows.items():
            missing = set(TASK_IDS) - set(mapping)
            if missing:
                raise ValueError(f"run {run_id} is missing tasks: {sorted(missing)}")
        if not rows:
            raise RuntimeError("Dataset manifest contains no rows")
        return rows

    direct = _direct_mapping(root)
    if direct:
        return {"1": direct}

    runs: dict[str, dict[str, Path]] = {}
    for child in sorted(path for path in root.iterdir() if path.is_dir()):
        low = child.name.lower()
        if not (low.startswith("run") or re_run_name(low)):
            continue
        mapping = _direct_mapping(child)
        if mapping:
            run_id = low.removeprefix("run").removeprefix("r").strip("_- ") or child.name
            runs[run_id] = mapping
    if runs:
        return runs

    # Last-resort recursive detection: find parents containing a complete task set.
    candidates: dict[Path, dict[str, Path]] = {}
    for spelling in ("CQE01", "CQE1"):
        for p in root.rglob(spelling):
            if not p.is_dir():
                continue
            parent = p.parent
            mapping = _direct_mapping(parent)
            if mapping:
                candidates[parent] = mapping
    if candidates:
        for index, (parent, mapping) in enumerate(sorted(candidates.items()), start=1):
            run_id = parent.name.lower().removeprefix("run").removeprefix("r").strip("_- ") or str(index)
            while run_id in runs:
                run_id = f"{run_id}_{index}"
            runs[run_id] = mapping
        return runs
    raise RuntimeError("Could not discover all retained CQE01–CQE15 task directories. Use --dataset-manifest for arbitrary layouts.")


def re_run_name(name: str) -> bool:
    if name.startswith("r") and len(name) > 1 and name[1:].split("_")[0].isdigit():
        return True
    return "official_r" in name or "cqe_" in name
