from __future__ import annotations

import json
import math
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from orca_kg.config import DemoConfig
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.llm_schemas import OmissionAuditBatchOutput
from orca_kg.progress import create_progress
from orca_kg.schemas import KnowledgeGraph
from orca_kg.utils import _make_run_dir


@dataclass
class BucketAuditResult:
    bucket: str
    residual_count: int
    sampled_count: int
    material_missed_link_count: int
    redundant_or_reciprocal_count: int
    optional_enrichment_count: int
    uncertain_count: int
    no_link_count: int
    estimated_material_missed_rate: float | None
    wilson_upper_bound: float | None
    judgements: list[dict]


class GlobalOmissionAuditService:
    def __init__(self, cfg: DemoConfig, llm_client: OpenAILLMClient | None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def enabled(self) -> bool:
        return bool(self.cfg.enable_global_omission_audit and self.llm_client is not None)

    def audit_round(
        self,
        graph: KnowledgeGraph,
        relation_candidates: list[Any],
        round_index: int,
        phase: str = "round",
        final: bool = False,
    ) -> dict[str, Any]:
        if not self.enabled():
            return {"pass_stop_gate": True, "additional_judgements": [], "report": None}

        debug = getattr(self.llm_client, "_last_global_candidate_debug", {}) or {}
        buckets = {
            "budget_residual_prefilter": list(debug.get("budget_residual_prefilter_pairs", [])),
            "threshold_residual": list(debug.get("threshold_residual_pairs", [])),
            "stop_residual": [
                {
                    "pair_id": c.pair_id,
                    "stage": "stop_residual",
                    "lexical_score": None,
                    "similarity": c.similarity,
                    "risk_score": c.similarity,
                    "node_a": c.node_a,
                    "node_b": c.node_b,
                    "existing_relations": c.existing_relations,
                }
                for c in relation_candidates
            ],
        }

        active_buckets, sample_per_bucket, mode, z_value = self._phase_policy(phase, final)
        bucket_results: list[BucketAuditResult] = []
        all_additional_judgements: list[dict] = []
        diagnostics: dict[str, Any] = {
            "active_buckets": active_buckets,
            "mode": mode,
            "phase": phase,
        }

        with create_progress(len(active_buckets), desc=f"Global omission audit [{phase}]", enabled=self.cfg.show_progress, unit="bucket") as progress:
            for bucket_name in active_buckets:
                residuals = buckets.get(bucket_name, [])
                ranked = self._rank_residuals(bucket_name, residuals)
                sampled = ranked[:sample_per_bucket]
                judgements = self._judge_bucket(bucket_name, sampled, round_index, phase)
                result = self._summarize_bucket(bucket_name, residuals, sampled, judgements, z_value)
                bucket_results.append(result)
                all_additional_judgements.extend(self._convert_to_relation_judgements(result.judgements, via=f"global_omission_audit:{bucket_name}"))
                progress.update(1)

        # Optional confirmatory audit for pre-stop only when screening is borderline.
        confirm_report = None
        if phase == "pre_stop":
            stop_bucket = next((b for b in bucket_results if b.bucket == self.cfg.omission_gate_bucket), None)
            if stop_bucket and self._needs_confirmatory_audit(stop_bucket):
                confirm_report = self._run_confirmatory_stop_audit(graph, relation_candidates, round_index)
                bucket_results = [b for b in bucket_results if b.bucket != self.cfg.omission_gate_bucket]
                bucket_results.extend(confirm_report["bucket_results"])
                all_additional_judgements.extend(confirm_report.get("additional_judgements", []))
                diagnostics["confirmatory_stop_audit"] = confirm_report["report"]

        stop_bucket = next((b for b in bucket_results if b.bucket == self.cfg.omission_gate_bucket), None)
        pass_stop_gate = True
        if phase == "pre_stop" and stop_bucket and stop_bucket.sampled_count > 0:
            bound = stop_bucket.wilson_upper_bound
            pass_stop_gate = (bound is None) or (bound <= self.cfg.omission_target_material_missed_rate)

        report = {
            "scope": "global_omission_audit",
            "phase": phase,
            "round_index": round_index,
            "sample_per_bucket": sample_per_bucket,
            "target_material_missed_rate": self.cfg.omission_target_material_missed_rate,
            "confidence_z": z_value,
            "gate_bucket": self.cfg.omission_gate_bucket,
            "buckets": [asdict(b) for b in bucket_results],
            "pass_stop_gate": pass_stop_gate,
            "additional_judgements": len(all_additional_judgements),
            "diagnostics": diagnostics,
        }
        self._write_report(report, round_index, phase, final)
        if self.llm_client is not None:
            setattr(self.llm_client, "_last_global_omission_report", report)
        return {
            "pass_stop_gate": pass_stop_gate,
            "additional_judgements": all_additional_judgements,
            "report": report,
        }

    def _phase_policy(self, phase: str, final: bool) -> tuple[list[str], int, str, float]:
        if final:
            return ["budget_residual_prefilter", "threshold_residual", "stop_residual"], self.cfg.global_omission_audit_final_sample_per_bucket, "final_full", self.cfg.omission_confirm_confidence_z
        if phase == "pre_stop":
            return [self.cfg.omission_gate_bucket], self.cfg.omission_pre_stop_screen_sample, "pre_stop_screen", self.cfg.omission_screen_confidence_z
        # round audits are lightweight diagnostics only
        return [self.cfg.omission_gate_bucket], self.cfg.global_omission_audit_sample_per_bucket, "round_diagnostic", self.cfg.omission_screen_confidence_z

    def _needs_confirmatory_audit(self, stop_bucket: BucketAuditResult) -> bool:
        if stop_bucket.sampled_count <= 0:
            return False
        if stop_bucket.wilson_upper_bound is None:
            return False
        # Only confirm borderline cases. Very bad buckets should fail fast; very good buckets pass directly.
        if stop_bucket.wilson_upper_bound <= self.cfg.omission_target_material_missed_rate:
            return False
        return (
            (stop_bucket.material_missed_link_count == 0) or
            ((stop_bucket.estimated_material_missed_rate or 0.0) <= self.cfg.omission_target_material_missed_rate * 1.25)
        )

    def _run_confirmatory_stop_audit(self, graph: KnowledgeGraph, relation_candidates: list[Any], round_index: int) -> dict[str, Any]:
        sampled = [
            {
                "pair_id": c.pair_id,
                "stage": "stop_residual",
                "lexical_score": None,
                "similarity": c.similarity,
                "risk_score": c.similarity,
                "node_a": c.node_a,
                "node_b": c.node_b,
                "existing_relations": c.existing_relations,
            }
            for c in relation_candidates
        ]
        ranked = self._rank_residuals("stop_residual", sampled)
        sampled = ranked[: self.cfg.omission_pre_stop_confirm_sample]
        judgements = self._judge_bucket("stop_residual_confirm", sampled, round_index, "pre_stop_confirm")
        result = self._summarize_bucket("stop_residual", ranked, sampled, judgements, self.cfg.omission_confirm_confidence_z)
        report = {
            "scope": "global_omission_audit",
            "phase": "pre_stop_confirm",
            "round_index": round_index,
            "sample_per_bucket": self.cfg.omission_pre_stop_confirm_sample,
            "target_material_missed_rate": self.cfg.omission_target_material_missed_rate,
            "confidence_z": self.cfg.omission_confirm_confidence_z,
            "gate_bucket": self.cfg.omission_gate_bucket,
            "buckets": [asdict(result)],
            "pass_stop_gate": (result.wilson_upper_bound is None) or (result.wilson_upper_bound <= self.cfg.omission_target_material_missed_rate),
            "additional_judgements": 0,
        }
        return {
            "bucket_results": [result],
            "report": report,
            "additional_judgements": self._convert_to_relation_judgements(result.judgements, via="global_omission_audit:stop_residual_confirm"),
        }

    def _rank_residuals(self, bucket: str, residuals: list[dict]) -> list[dict]:
        def score(item: dict) -> float:
            risk = float(item.get("risk_score") or 0.0)
            sim = float(item.get("similarity") or 0.0)
            lex = float(item.get("lexical_score") or 0.0)
            a_kind = str((item.get("node_a") or {}).get("kind", ""))
            b_kind = str((item.get("node_b") or {}).get("kind", ""))
            existing = item.get("existing_relations") or []
            cross_family_bonus = 0.0
            if ("Syntax" in a_kind and b_kind in {"Concept", "ExampleTemplate", "UseCase", "TemplateVariable"}) or (
                "Syntax" in b_kind and a_kind in {"Concept", "ExampleTemplate", "UseCase", "TemplateVariable"}
            ):
                cross_family_bonus = 0.08
            if {a_kind, b_kind} == {"Problem", "Solution"}:
                cross_family_bonus = 0.12
            if {a_kind, b_kind} & {"ExampleTemplate", "TemplateVariable", "UseCase"} and {a_kind, b_kind} & {"Concept", "SyntaxCommand", "SyntaxOption", "SyntaxParameter", "SyntaxBlock", "SyntaxPattern"}:
                cross_family_bonus += 0.08
            reciprocal_penalty = 0.10 if existing else 0.0
            if bucket.startswith("threshold"):
                return sim + lex + cross_family_bonus - reciprocal_penalty
            if bucket.startswith("budget"):
                return lex + cross_family_bonus - reciprocal_penalty
            return risk + cross_family_bonus - reciprocal_penalty
        return sorted(residuals, key=score, reverse=True)

    def _judge_bucket(self, bucket: str, sampled: list[dict], round_index: int, phase: str) -> list[dict]:
        if not sampled:
            return []
        batch_size = max(1, self.cfg.global_relation_batch_size)
        batches = [sampled[i:i + batch_size] for i in range(0, len(sampled), batch_size)]

        def run_batch(batch_index: int, batch: list[dict]):
            payload = {
                "scope": "global_omission_audit",
                "bucket": bucket,
                "round_index": round_index,
                "phase": phase,
                "pairs": batch,
                "instructions": {
                    "audit_not_generate_freely": True,
                    "focus_on_material_missing_links": True,
                    "treat_reciprocal_or_duplicate_links_as_redundant": True,
                    "batch_index": batch_index,
                    "total_pairs": len(sampled),
                },
            }
            return self.llm_client.complete_structured("global_omission_audit", payload, OmissionAuditBatchOutput)

        out: list[dict] = []
        max_workers = min(self.cfg.relation_judge_parallel_workers, max(1, len(batches)))
        with create_progress(len(batches), desc=f"Omission judge [{bucket}]", enabled=self.cfg.show_progress, unit="batch") as progress:
            with ThreadPoolExecutor(max_workers=max_workers) as ex:
                futures = {ex.submit(run_batch, idx, batch): idx for idx, batch in enumerate(batches)}
                for fut in as_completed(futures):
                    try:
                        output = fut.result()
                        if output is not None:
                            out.extend([j.model_dump() for j in output.judgements])
                    finally:
                        progress.update(1)
        return out

    def _summarize_bucket(self, bucket: str, residuals: list[dict], sampled: list[dict], judgements: list[dict], z_value: float) -> BucketAuditResult:
        decision_by_id = {j.get("pair_id"): j for j in judgements}
        material = sum(1 for s in sampled if (decision_by_id.get(s.get("pair_id"), {}) or {}).get("decision") == "material_missed_link")
        redundant = sum(1 for s in sampled if (decision_by_id.get(s.get("pair_id"), {}) or {}).get("decision") == "redundant_or_reciprocal")
        optional = sum(1 for s in sampled if (decision_by_id.get(s.get("pair_id"), {}) or {}).get("decision") == "optional_enrichment")
        uncertain = sum(1 for s in sampled if (decision_by_id.get(s.get("pair_id"), {}) or {}).get("decision") == "uncertain")
        no_link = sum(1 for s in sampled if (decision_by_id.get(s.get("pair_id"), {}) or {}).get("decision") == "no_link")
        rate = (material / len(sampled)) if sampled else None
        upper = self._wilson_upper_bound(material, len(sampled), z_value) if sampled else None
        return BucketAuditResult(
            bucket=bucket,
            residual_count=len(residuals),
            sampled_count=len(sampled),
            material_missed_link_count=material,
            redundant_or_reciprocal_count=redundant,
            optional_enrichment_count=optional,
            uncertain_count=uncertain,
            no_link_count=no_link,
            estimated_material_missed_rate=rate,
            wilson_upper_bound=upper,
            judgements=judgements,
        )

    def _convert_to_relation_judgements(self, judgements: list[dict], via: str) -> list[dict]:
        out: list[dict] = []
        for j in judgements:
            if j.get("decision") != "material_missed_link":
                continue
            direction = j.get("direction") or "none"
            if direction == "none":
                continue
            out.append({
                "pair_id": j.get("pair_id"),
                "decision": direction,
                "a_to_b_rel_type": j.get("a_to_b_rel_type"),
                "b_to_a_rel_type": j.get("b_to_a_rel_type"),
                "reason": f"{via} | {j.get('reason', '')}".strip(),
            })
        return out

    def _wilson_upper_bound(self, k: int, n: int, z: float) -> float | None:
        if n <= 0:
            return None
        phat = k / n
        denom = 1 + z * z / n
        centre = phat + z * z / (2 * n)
        spread = z * math.sqrt((phat * (1 - phat) + z * z / (4 * n)) / n)
        return (centre + spread) / denom

    def _write_report(self, report: dict[str, Any], round_index: int, phase: str, final: bool) -> None:
        run_dir = _make_run_dir(Path(self.cfg.output_dir))
        base = run_dir / "audit_reports"
        base.mkdir(parents=True, exist_ok=True)
        if final:
            path = base / "final_global_omission_audit.json"
        else:
            path = base / f"round_{round_index}_{phase}_global_omission_audit.json"
        path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
