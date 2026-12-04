from __future__ import annotations

import argparse
import csv
from pathlib import Path


TASK_IDS = (1, 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def oc_task_path(root: Path, run_id: int, task_id: str) -> Path:
    number = int(task_id[3:])
    run_root = root / f"run{run_id}"
    candidates = [run_root / task_id, run_root / f"CQE{number}"]
    found = [p for p in candidates if p.is_dir()]
    found = list(dict.fromkeys(found))
    if len(found) != 1:
        raise RuntimeError(f"{task_id}/run{run_id}: expected one OC task directory, found {found}")
    return found[0]


def build(ei_root: Path, ei_manifest: Path, oc_root: Path, expected_runs: int = 5) -> list[dict[str, str]]:
    ei_rows = read_csv(ei_manifest)
    ei_index = {(int(r["run_id"]), r["task_id"]): r for r in ei_rows}
    if len(ei_index) != expected_runs * len(TASK_IDS):
        raise RuntimeError(f"EI manifest must contain {expected_runs * len(TASK_IDS)} unique run-task rows")

    rows: list[dict[str, str]] = []
    for run_id in range(1, expected_runs + 1):
        for task_num in TASK_IDS:
            task_id = f"CQE{task_num:02d}"
            ei = ei_index.get((run_id, task_id))
            if ei is None:
                raise RuntimeError(f"Missing CQEEI row for run{run_id}/{task_id}")
            ei_path = (ei_root / ei["path"]).resolve()
            if not ei_path.is_dir():
                raise FileNotFoundError(ei_path)
            oc_path = oc_task_path(oc_root, run_id, task_id)

            ei_is_a = (task_num + run_id) % 2 == 0
            rows.append(
                {
                    "pair_id": f"{task_id}__run{run_id}__judge1",
                    "run_id": str(run_id),
                    "task_id": task_id,
                    "cqeei_source_relpath": ei_path.relative_to(ei_root).as_posix(),
                    "oc_source_relpath": oc_path.relative_to(oc_root).as_posix(),
                    "cqeei_is_A": "1" if ei_is_a else "0",
                    "candidate_A_system": "CQEEI" if ei_is_a else "ORCACLAW",
                    "candidate_B_system": "ORCACLAW" if ei_is_a else "CQEEI",
                    "pairing_note": "same CQE task and repetition index; A/B position is deterministically blocked",
                }
            )

    if len(rows) != expected_runs * len(TASK_IDS):
        raise RuntimeError(f"Expected {expected_runs * len(TASK_IDS)} pair rows, found {len(rows)}")
    total_a = sum(r["candidate_A_system"] == "CQEEI" for r in rows)
    if total_a not in {(len(rows) // 2), (len(rows) // 2 + 1)}:
        raise RuntimeError(f"Unexpected global A/B balance: CQEEI-in-A={total_a}/{len(rows)}")
    for run_id in range(1, expected_runs + 1):
        subset = [r for r in rows if int(r["run_id"]) == run_id]
        count = sum(r["candidate_A_system"] == "CQEEI" for r in subset)
        if count not in {7, 8}:
            raise RuntimeError(f"run{run_id}: expected 8/9 A/B split, found CQEEI-in-A={count}")
    for task_num in TASK_IDS:
        task_id = f"CQE{task_num:02d}"
        subset = [r for r in rows if r["task_id"] == task_id]
        count = sum(r["candidate_A_system"] == "CQEEI" for r in subset)
        if count not in {2, 3}:
            raise RuntimeError(f"{task_id}: expected 2/3 A/B split, found CQEEI-in-A={count}")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Build explicit 75-unit CQE 15-task CQEEI vs ORCACLAW A/B pairing manifest.")
    parser.add_argument("--ei-root", required=True, type=Path)
    parser.add_argument("--ei-manifest", required=True, type=Path)
    parser.add_argument("--oc-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--expected-runs", type=int, default=5)
    args = parser.parse_args()

    rows = build(args.ei_root.resolve(), args.ei_manifest.resolve(), args.oc_root.resolve(), args.expected_runs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} pair rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
