"""Offline preflight for frozen CQE common evidence and current paired prompts."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import socket
import sys
from pathlib import Path


def blocked_socket(*_args, **_kwargs):
    raise RuntimeError("Network is blocked: frozen-common preflight is local only")


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT.parent / "CQE_CQEEI_vs_ORCACLAW_15x10_Judge5_MERGED_R18_20261011T161800"
TASKS = ("CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15")
SYSTEMS = ("CQEEI", "ORCACLAW")
sys.path.insert(0, str(ROOT))

from cqe_eval.config import EvalConfig
from cqe_eval.evidence import build_evidence, render_display_view
from cqe_eval.pair_judge import PairJudgeJob, build_pair_user_prompt, make_pair_judge_config_digest
from cqe_eval.questionnaire import parse_prompts, parse_questionnaire

# Imports define prompt helpers only. Block socket construction before any preflight work.
socket.socket = blocked_socket


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Offline-only frozen common evidence and paired-prompt preflight")
    parser.add_argument("--output", required=True, type=Path, help="Independent empty directory outside code, results, and inputs")
    parser.add_argument("--common-root", type=Path, default=RESULTS / "common_extract")
    parser.add_argument("--paired-evidence", type=Path, default=RESULTS / "paired_eval" / "evidence")
    parser.add_argument("--pairing-manifest", type=Path, default=RESULTS / "pairing_manifest_75rows.csv")
    parser.add_argument("--questionnaire", type=Path, default=ROOT / "CQE_Expert_Questionnaire_15x10_OC_EN.md")
    parser.add_argument("--prompts", type=Path, default=ROOT / "prompts" / "CQE15_prompts.md")
    parser.add_argument("--metadata", type=Path, default=ROOT / "metadata" / "CQE15_metadata.json")
    parser.add_argument("--item-mapping", type=Path, default=ROOT / "metadata" / "CQE15_150_item_map.csv")
    parser.add_argument("--evidence-char-limit", type=int, default=40000)
    return parser.parse_args()


def read_bundle(path: Path) -> tuple[dict[str, object], str]:
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---\n"):
        raise ValueError(f"Missing display-view frontmatter: {path}")
    _, metadata_line, marker, tail = raw.split("\n", 3)
    if marker != "---":
        raise ValueError(f"Malformed display-view frontmatter: {path}")
    metadata = json.loads(metadata_line)
    text = tail[1:] if tail.startswith("\n") else tail
    if "text" in metadata or not isinstance(metadata.get("display_digest"), str):
        raise ValueError(f"Display view must not duplicate source text in frontmatter: {path}")
    if hashlib.sha256(text.encode()).hexdigest() != metadata["display_digest"]:
        raise ValueError(f"Display text digest mismatch: {path}")
    return metadata, text


def _overlaps(left: Path, right: Path) -> bool:
    return left == right or left in right.parents or right in left.parents


def safe_output(path: Path, protected: tuple[Path, ...]) -> Path:
    output = path.resolve()
    if any(_overlaps(output, entry.resolve()) for entry in protected):
        raise ValueError("--output must be an independent directory outside code, results, common evidence, and input paths")
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"--output must be empty: {output}")
    return output


def load_pairs(path: Path) -> dict[tuple[str, str], dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    index = {(row["task_id"], str(row["run_id"])): row for row in rows}
    expected = {(task, str(run)) for task in TASKS for run in range(1, 6)}
    if len(rows) != 75 or set(index) != expected:
        raise ValueError("Pairing manifest must contain exactly 75 unique retained task/run records")
    for row in rows:
        expected_pair_id = f"{row['task_id']}__run{row['run_id']}__judge1"
        if row.get("pair_id") != expected_pair_id:
            raise ValueError(f"Pairing manifest pair_id mismatch: expected {expected_pair_id}")
    return index


def main() -> int:
    args = parse_args()
    common_root = args.common_root.resolve()
    paired_root = args.paired_evidence.resolve()
    qpath, ppath = args.questionnaire.resolve(), args.prompts.resolve()
    mpath, mapping_path, pairing_path = args.metadata.resolve(), args.item_mapping.resolve(), args.pairing_manifest.resolve()
    output = safe_output(args.output, (ROOT, RESULTS, common_root, paired_root, qpath, ppath, mpath, mapping_path, pairing_path))
    rubrics = parse_questionnaire(qpath)
    prompts = parse_prompts(ppath)
    metadata = json.loads(mpath.read_text(encoding="utf-8"))
    if set(rubrics) != set(TASKS) or set(prompts) != set(TASKS) or set(metadata) != set(TASKS) or any(len(rubrics[task].items) != 10 for task in TASKS):
        raise ValueError("Questionnaire/prompts/metadata are not the current 15-task, 10-item protocol")
    pairs = load_pairs(pairing_path)
    cfg = EvalConfig()
    input_digests = {
        "questionnaire_sha256": hashlib.sha256(qpath.read_bytes()).hexdigest(),
        "prompts_sha256": hashlib.sha256(ppath.read_bytes()).hexdigest(),
        "metadata_sha256": hashlib.sha256(mpath.read_bytes()).hexdigest(),
        "item_mapping_sha256": hashlib.sha256(mapping_path.read_bytes()).hexdigest(),
        "pairing_manifest_sha256": hashlib.sha256(pairing_path.read_bytes()).hexdigest(),
        "current_config_sha256": hashlib.sha256((ROOT / "cqe_eval" / "config.py").read_bytes()).hexdigest(),
    }
    judge_config_digest = make_pair_judge_config_digest(cfg.model, cfg.temperature, cfg.reasoning_effort, cfg.max_completion_tokens)
    bundles: dict[tuple[str, str, str], object] = {}
    checked = 0
    for system in SYSTEMS:
        for run in range(1, 6):
            for task in TASKS:
                expected_items = [(item.item_id, item.question) for item in rubrics[task].items]
                extra = common_root / system / f"run{run}" / task
                bundle = build_evidence(task, extra, extra, str(run), args.evidence_char_limit, expected_items, mapping_path)
                delivery_meta, delivery_text = read_bundle(paired_root / system / f"run{run}" / f"{task}.md")
                display = render_display_view(bundle)
                if display.text != delivery_text or bundle.digest != delivery_meta.get("source_bundle_digest") or bundle.extra_digest != delivery_meta.get("source_index_digest") or display.display_digest != delivery_meta.get("display_digest"):
                    raise ValueError(f"Frozen common bundle differs from delivered display view: {system}/run{run}/{task}")
                if list(bundle.item_id_mapping) != delivery_meta.get("item_id_mapping"):
                    raise ValueError(f"Delivered item mapping differs from loader mapping: {system}/run{run}/{task}")
                bundles[(system, str(run), task)] = bundle
                checked += 1
    rendered_prompts: list[tuple[str, str]] = []
    for task in TASKS:
        for run in range(1, 6):
            row = pairs[(task, str(run))]
            a_system, b_system = row["candidate_A_system"], row["candidate_B_system"]
            if {a_system, b_system} != set(SYSTEMS):
                raise ValueError(f"Invalid candidate systems in pairing manifest: {task}/run{run}")
            job = PairJudgeJob(
                pair_id=row["pair_id"], task_id=task, run_id=str(run), judge_id=1,
                candidate_a_system=a_system, candidate_b_system=b_system,
                candidate_a=bundles[(a_system, str(run), task)], candidate_b=bundles[(b_system, str(run), task)],
                questionnaire_digest=input_digests["questionnaire_sha256"], prompt_digest=input_digests["prompts_sha256"], metadata_digest=input_digests["metadata_sha256"],
                judge_config_digest=judge_config_digest, pairing_manifest_digest=input_digests["pairing_manifest_sha256"],
            )
            prompt = build_pair_user_prompt(job, rubrics[task], prompts[task])
            if prompt.count("Candidate A evidence reference:") != 10 or prompt.count("Candidate B evidence reference:") != 10:
                raise ValueError(f"Prompt does not expose both declarative evidence references: {task}/run{run}")
            rendered_prompts.append((row["pair_id"], prompt))
    output.mkdir(parents=True, exist_ok=True)
    for pair_id, prompt in rendered_prompts:
        (output / f"{pair_id}.md").write_text(prompt, encoding="utf-8")
    prompt_count = len(rendered_prompts)
    (output / "preflight_manifest.json").write_text(json.dumps({
        "status": "PASS", "network_blocked": True, "api_calls_made": 0, "network_clients_created": 0,
        "complete_bundles_checked": checked, "paired_prompts_constructed": prompt_count,
        "items_per_prompt": 10, "systems_per_prompt": 2, "input_digests": input_digests,
        "judge_config_digest": judge_config_digest,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PASS", "complete_bundles_checked": checked, "paired_prompts_constructed": prompt_count, "output": str(output)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

