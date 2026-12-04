from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline finalization of an existing Judge×5 WORK_ROOT. No LLM/API calls.")
    ap.add_argument("--work-root", type=Path, required=True)
    args = ap.parse_args()

    project = Path(__file__).resolve().parents[1]
    work = args.work_root.resolve()
    runs = work / "llm_runs_best5_common"
    pairing = work / "pairing_manifest_best5_60rows.csv"
    summary = work / "summary"
    validator = project / "scripts" / "validate_set2_results.py"
    auditor = project / "scripts" / "audit_best5_5runs.py"
    aggregator = project / "scripts" / "aggregate_best5_5runs.py"

    for r in range(1, 6):
        run([sys.executable, str(validator), "--output-root", str(runs / f"run{r}")])
    summary.mkdir(parents=True, exist_ok=True)
    run([sys.executable, str(auditor), "--runs-root", str(runs), "--pairing-manifest", str(pairing),
         "--num-runs", "5", "--judge-repeats", "5", "--report", str(summary / "protocol_audit.json")])
    run([sys.executable, str(aggregator), "--runs-root", str(runs), "--output-root", str(summary),
         "--num-runs", "5", "--judge-repeats", "5", "--pairing-manifest", str(pairing)])
    print("FINALIZATION COMPLETE. No LLM/API calls were made.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
