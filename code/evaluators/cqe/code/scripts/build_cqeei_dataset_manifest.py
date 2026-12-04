from __future__ import annotations

import argparse
import csv
from pathlib import Path

TASK_DIR_PREFIX = {
    "CQE01": "Relativistic_Corrections",
    "CQE02": "Electrical_Properties",
    "CQE03": "Orbitals_and_Densities",
    "CQE04": "Condensed_Fukui_Functions",
    "CQE05": "Thermochemistry",
    "CQE06": "Solvation",
    "CQE07": "PES",
    "CQE08": "Transition_State_Methods",
    "CQE09": "Reaction_Mechanisms",
    "CQE10": "Isotopic_effects",
    "CQE11": "Excited_States",
    "CQE12": "Excited_State_Kinetics",
    "CQE13": "NMR_and_Magnetic_properties",
    "CQE14": "Vibrational_spectroscopy",
    "CQE15": "Custom_Optimizations",
}


def discover(root: Path, expected_runs: int = 5) -> list[dict[str, str]]:
    dirs_by_name: dict[str, list[Path]] = {}
    for path in root.rglob("*"):
        if path.is_dir():
            dirs_by_name.setdefault(path.name.lower(), []).append(path)

    rows: list[dict[str, str]] = []
    for task_id, prefix in TASK_DIR_PREFIX.items():
        for run_id in range(1, expected_runs + 1):
            wanted = f"{prefix}_iter{run_id}".lower()
            matches = dirs_by_name.get(wanted, [])
            if len(matches) != 1:
                raise RuntimeError(
                    f"{task_id}/run{run_id}: expected exactly one directory named "
                    f"{prefix}_iter{run_id}, found {len(matches)}: {[str(p) for p in matches]}"
                )
            path = matches[0]
            rows.append(
                {
                    "run_id": str(run_id),
                    "task_id": task_id,
                    "path": path.relative_to(root).as_posix(),
                    "source_dataset": "CQEEI",
                    "source_iteration": str(run_id),
                    "source_directory_name": path.name,
                }
            )
    if len(rows) != expected_runs * len(TASK_DIR_PREFIX):
        raise RuntimeError(f"Expected {expected_runs * len(TASK_DIR_PREFIX)} CQEEI units, found {len(rows)}")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Build CQE01–CQE15 x 5 manifest for the CQE 15-task benchmark tree.")
    parser.add_argument("--ei-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--expected-runs", type=int, default=5)
    args = parser.parse_args()

    root = args.ei_root.resolve()
    if not root.is_dir():
        raise FileNotFoundError(root)
    rows = discover(root, args.expected_runs)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} CQEEI manifest rows to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
