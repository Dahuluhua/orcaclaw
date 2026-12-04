from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "protocol_snapshot"))

from uqe_expert_eval_set2.evidence import load_bundle
from uqe_expert_eval_set2.llm_judge import ChatAnywhereJudge, PairJob, request_fingerprint
from uqe_expert_eval_set2.questionnaire import parse_prompts, parse_questionnaire


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline Judge×5 cache audit. Makes NO API calls.")
    ap.add_argument("--work-root", type=Path, required=True)
    args = ap.parse_args()
    work = args.work_root.resolve()
    protocol = PROJECT / "protocol_snapshot"
    rubrics = parse_questionnaire(protocol / "UQE_Expert_Questionnaire_12x10_binary.md")
    prompts = parse_prompts(protocol / "prompts" / "UQE_baseline_prompts.md")
    total_valid = total_stale = total_missing = 0
    for run_id in range(1, 6):
        run = work / "llm_runs_best5_common" / f"run{run_id}"
        cfg = json.loads((run / "audit" / "run_config.json").read_text(encoding="utf-8"))
        judge = ChatAnywhereJudge("offline", "https://offline.invalid", cfg["model_requested"], float(cfg["temperature"]),
                                 float(cfg["timeout_seconds"]), 1, int(cfg["max_completion_tokens"]))
        rows = list(csv.DictReader((run / "audit" / "blind_pair_manifest_PRIVATE.csv").open(encoding="utf-8-sig", newline="")))
        valid = stale = missing = 0
        for row in rows:
            task = row["task_id"]
            uqe_run = str(int(row["uqe_run"]))
            uqe = load_bundle(run / "evidence" / "UQE" / task / f"run_{uqe_run}.md")
            oc = load_bundle(run / "evidence" / "OC" / task / "run_1.md")
            if uqe is None or oc is None:
                missing += 1
                continue
            a, b = (uqe, oc) if row["candidate_A_system"].strip().upper() == "UQE" else (oc, uqe)
            job = PairJob(row["pair_id"], task, uqe_run, row["candidate_A_system"], row["candidate_B_system"], a, b, int(row["judge_round"]))
            expected = request_fingerprint(job, rubrics[task], prompts[task], judge)
            response = run / "raw_judge_responses" / f"{row['pair_id']}.json"
            if not response.exists():
                missing += 1
                continue
            got = str(json.loads(response.read_text(encoding="utf-8")).get("request_fingerprint", ""))
            if got == expected:
                valid += 1
            else:
                stale += 1
        print(f"run{run_id}: VALID={valid} STALE={stale} MISSING={missing}")
        total_valid += valid; total_stale += stale; total_missing += missing
    print(f"TOTAL: VALID={total_valid} STALE={total_stale} MISSING={total_missing}")
    return 0 if total_stale == 0 and total_missing == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
