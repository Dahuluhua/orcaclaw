from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

TASK_DIR_HINTS = {
    "Q1": "Organic",
    "Q2": "Inorganic",
    "Q3": "carbocations",
    "Q4": "RingStrain",
    "Q5": "PKA",
    "Q6": "TDDFT",
}
RUN_RE = re.compile(r"_level(?P<level>[12])_(?P<run>\d+)$", re.I)


def discover_uqe(root: Path) -> dict[str, list[tuple[int, Path]]]:
    found = {f"UQE{2 * (q - 1) + level:02d}": [] for q in range(1, 7) for level in (1, 2)}
    for qid, top_name in TASK_DIR_HINTS.items():
        top = root / top_name
        if not top.is_dir():
            continue
        for path in top.iterdir():
            if not path.is_dir():
                continue
            match = RUN_RE.search(path.name)
            if not match:
                continue
            task_id = f"UQE{2 * (int(qid[1:]) - 1) + int(match.group('level')):02d}"
            found[task_id].append((int(match.group("run")), path))
    for task_id in found:
        found[task_id].sort(key=lambda x: x[0])
    return found


def build(uqe_root: Path, oc_root: Path, num_runs: int) -> list[dict[str, object]]:
    if num_runs != 5:
        raise ValueError("This best5 manifest builder is intentionally fixed to 5 selected UQE runs and 5 OC runs.")
    uqe = discover_uqe(uqe_root)
    rows: list[dict[str, object]] = []
    for task_id in sorted(uqe):
        selected = uqe[task_id]
        if len(selected) != 5:
            raise RuntimeError(f"{task_id}: expected exactly 5 selected UQE directories, found {len(selected)}")
        q, level = (int(task_id[3:]) + 1) // 2, (int(task_id[3:]) - 1) % 2 + 1
        for slot, (uqe_run, uqe_path) in enumerate(selected, 1):
            oc_task = oc_root / f"run{slot}" / task_id.replace("_", "")
            if not oc_task.is_dir():
                raise FileNotFoundError(f"Missing OC task directory: {oc_task}")
            # Preserves the old blocked position rule: every OC run has 6/6 A/B;
            # for each task across five runs UQE appears in A either 2 or 3 times;
            # globally 30/30 across the 60 requests.
            uqe_is_a = (q * 2 + level + slot) % 2 == 0
            pair_id = f"{task_id}__UQErun{uqe_run}__judge1"
            rows.append(
                {
                    "pair_slot": slot,
                    "task_id": task_id,
                    "pair_id": pair_id,
                    "uqe_source_run": uqe_run,
                    "uqe_source_relpath": uqe_path.relative_to(uqe_root).as_posix(),
                    "oc_physical_run": slot,
                    "oc_task_relpath": oc_task.relative_to(oc_root).as_posix(),
                    "uqe_is_A": int(uqe_is_a),
                    "candidate_A_system": "UQE" if uqe_is_a else "OC",
                    "candidate_B_system": "OC" if uqe_is_a else "UQE",
                    "pairing_note": "best5 task-specific UQE run; slot is deterministic bookkeeping, not a physical-run match",
                }
            )
    if len(rows) != 60:
        raise RuntimeError(f"Expected 60 pair rows, built {len(rows)}")
    for slot in range(1, 6):
        in_a = sum(int(row["uqe_is_A"]) for row in rows if int(row["oc_physical_run"]) == slot)
        if in_a != 6:
            raise RuntimeError(f"slot/run{slot}: expected 6 UQE-in-A rows, found {in_a}")
    if sum(int(row["uqe_is_A"]) for row in rows) != 30:
        raise RuntimeError("Expected global 30/30 A/B balance across 60 pairs")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the explicit 60-row UQE-best5 vs OC-5runs pairing manifest.")
    parser.add_argument("--uqe-root", type=Path, required=True)
    parser.add_argument("--oc-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--num-runs", type=int, default=5)
    args = parser.parse_args()

    uqe_root = args.uqe_root.resolve()
    oc_root = args.oc_root.resolve()
    rows = build(uqe_root, oc_root, args.num_runs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} pairing rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
