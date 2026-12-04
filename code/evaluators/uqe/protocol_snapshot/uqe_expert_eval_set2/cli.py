from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

from .config import EvalConfig
from .pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    defaults = EvalConfig()
    parser = argparse.ArgumentParser(description="Blind UQE-Expert 12x10 LLM evaluation for UQE vs OC_UQE.")
    parser.add_argument("--uqe-root", type=Path, default=defaults.uqe_root)
    parser.add_argument("--oc-root", type=Path, default=defaults.oc_root)
    parser.add_argument("--questionnaire", type=Path, default=defaults.questionnaire)
    parser.add_argument("--prompts", type=Path, default=defaults.prompts)
    parser.add_argument("--oc-extra-script", type=Path, default=defaults.oc_extra_script)
    parser.add_argument("--oc-extra-root", type=Path, default=defaults.oc_extra_root)
    parser.add_argument("--oc-extra2-script", type=Path, default=defaults.oc_extra2_script)
    parser.add_argument("--oc-extra2-root", type=Path, default=defaults.oc_extra2_root)
    parser.add_argument("--output-root", type=Path, default=defaults.output_root)
    parser.add_argument("--model", default=defaults.model)
    parser.add_argument("--temperature", type=float, default=defaults.temperature)
    parser.add_argument("--max-concurrency", type=int, default=defaults.max_concurrency)
    parser.add_argument("--timeout", type=float, default=defaults.timeout_seconds)
    parser.add_argument("--max-completion-tokens", type=int, default=defaults.max_completion_tokens)
    parser.add_argument("--judge-repeats", type=int, default=defaults.judge_repeats, help="Independent LLM judge repeats for each evidence pair.")
    parser.add_argument("--seed", type=int, default=defaults.random_seed)
    parser.add_argument("--evidence-char-limit", type=int, default=defaults.evidence_char_limit)
    parser.add_argument("--force-extra", action="store_true", help="Re-run OC_extra even when its manifest exists.")
    parser.add_argument("--uqe-run", type=int, choices=range(1, 11), help="Use one UQE physical run per task.")
    parser.add_argument("--mirror-positions", action="store_true", help="Judge each physical pair twice with swapped A/B positions.")
    parser.add_argument("--extract-mode", choices=("v4", "v5", "common_v1", "common_v2", "common_v3", "none"), default=defaults.extract_mode)
    parser.add_argument("--expected-uqe-runs", type=int, default=defaults.expected_uqe_runs)
    parser.add_argument("--pairing-manifest", type=Path, help="Optional explicit task-specific UQE/OC pairing manifest.")
    parser.add_argument("--oc-physical-run", type=int, help="Physical OC run number selected from the pairing manifest.")
    parser.add_argument("--uqe-common-extract-root", type=Path, help="Common extractor output root for UQE.")
    parser.add_argument("--oc-common-extract-root", type=Path, help="Common extractor output root for OC.")
    parser.add_argument("--max-pairs", type=int, help="Debug only: score the first N pairs.")
    parser.add_argument(
        "--pair-id",
        action="append",
        help="Score only an exact pair id; repeat for multiple ids. Existing digest-matched responses remain cached.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Build evidence and manifests without calling the LLM.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    config = EvalConfig(
        questionnaire=args.questionnaire.resolve(),
        prompts=args.prompts.resolve(),
        uqe_root=args.uqe_root.resolve(),
        oc_root=args.oc_root.resolve(),
        oc_extra_script=args.oc_extra_script.resolve(),
        oc_extra_root=args.oc_extra_root.resolve(),
        oc_extra2_script=args.oc_extra2_script.resolve(),
        oc_extra2_root=args.oc_extra2_root.resolve(),
        output_root=args.output_root.resolve(),
        model=args.model,
        temperature=args.temperature,
        max_concurrency=args.max_concurrency,
        timeout_seconds=args.timeout,
        max_completion_tokens=args.max_completion_tokens,
        judge_repeats=args.judge_repeats,
        random_seed=args.seed,
        evidence_char_limit=args.evidence_char_limit,
        uqe_run=args.uqe_run,
        mirror_positions=args.mirror_positions,
        extract_mode=args.extract_mode,
        expected_uqe_runs=args.expected_uqe_runs,
        pairing_manifest=args.pairing_manifest.resolve() if args.pairing_manifest else None,
        oc_physical_run=args.oc_physical_run,
        uqe_common_extract_root=args.uqe_common_extract_root.resolve() if args.uqe_common_extract_root else None,
        oc_common_extract_root=args.oc_common_extract_root.resolve() if args.oc_common_extract_root else None,
    )
    run_pipeline(
        config,
        force_extra=args.force_extra,
        max_pairs=args.max_pairs,
        pair_ids=set(args.pair_id or []),
        dry_run=args.dry_run,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
