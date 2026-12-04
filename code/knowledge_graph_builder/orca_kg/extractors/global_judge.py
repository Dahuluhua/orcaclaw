from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict
import time

from orca_kg.config import DemoConfig
from orca_kg.extractors.global_validator import GlobalConflict
from orca_kg.extractors.pairwise_similarity import PairRelationCandidate
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.llm_schemas import GlobalJudgeBatchOutput, PairRelationBatchOutput
from orca_kg.progress import create_progress
from orca_kg.schemas import KnowledgeGraph


class GlobalJudgeService:
    def __init__(self, cfg: DemoConfig, llm_client: OpenAILLMClient | None) -> None:
        self.cfg = cfg
        self.llm_client = llm_client

    def enabled(self) -> bool:
        return bool(self.cfg.enable_global_judge and self.llm_client is not None)

    def resolve_round(
        self,
        graph: KnowledgeGraph,
        conflicts: list[GlobalConflict],
        relation_candidates: list[PairRelationCandidate] | None = None,
        event_callback=None,
    ) -> tuple[set[str], list[dict], list[dict], list[str], dict]:
        if not self.enabled():
            return set(), [], [], [], {}

        suppressions: set[str] = set()
        conflict_resolutions: list[dict] = []
        relation_judgements: list[dict] = []
        errors: list[str] = []
        relation_stats: dict = {}

        if conflicts:
            suppressions, conflict_resolutions, conflict_errors = self._judge_conflicts(conflicts, event_callback=event_callback)
            errors.extend(conflict_errors)

        if relation_candidates and self.cfg.enable_global_relation_judge:
            relation_judgements, relation_errors, relation_stats = self._judge_relation_candidates(relation_candidates, event_callback=event_callback)
            errors.extend(relation_errors)

        return suppressions, conflict_resolutions, relation_judgements, errors, relation_stats

    def _judge_conflicts(self, conflicts: list[GlobalConflict], event_callback=None) -> tuple[set[str], list[dict], list[str]]:
        suppressions: set[str] = set()
        resolutions: list[dict] = []
        errors: list[str] = []
        batch_size = max(1, self.cfg.global_judge_batch_size)
        max_batches = self.cfg.global_judge_max_batches_per_round
        batches = [conflicts[i:i + batch_size] for i in range(0, len(conflicts), batch_size)]
        if max_batches:
            batches = batches[:max_batches]

        def run_batch(batch_index: int, batch: list[GlobalConflict]):
            payload = {
                "conflicts": [asdict(c) for c in batch],
                "instructions": {
                    "prefer_conservative_merges": True,
                    "prefer_existing_schema": True,
                    "batch_index": batch_index,
                    "total_conflicts": len(conflicts),
                },
            }
            t0 = time.perf_counter()
            output = self.llm_client.complete_structured("global_judge", payload, GlobalJudgeBatchOutput)
            return batch_index, batch, output, time.perf_counter() - t0

        max_workers = min(self.cfg.relation_judge_parallel_workers, max(1, len(batches)))
        with create_progress(len(batches), desc="Global conflict judge", enabled=self.cfg.show_progress, unit="batch") as progress:
            with ThreadPoolExecutor(max_workers=max_workers) as ex:
                futures = {ex.submit(run_batch, idx, batch): idx for idx, batch in enumerate(batches)}
                for fut in as_completed(futures):
                    idx = futures[fut]
                    try:
                        batch_index, batch, output, elapsed = fut.result()
                        out_count = 0
                        if output is not None:
                            for item in output.resolutions:
                                item_dict = item.model_dump()
                                resolutions.append(item_dict)
                                out_count += 1
                                if item.decision in {"keep_separate", "suppress_warning"}:
                                    suppressions.add(item.normalized_name)
                        if event_callback is not None and bool(getattr(self.cfg, "run_monitor_batch_events", True)):
                            event_callback("global_conflict_judge_batch_done", {
                                "batch_index": batch_index,
                                "input_conflicts": len(batch),
                                "output_resolutions": out_count,
                                "elapsed_sec": elapsed,
                            })
                    except Exception as exc:
                        errors.append(f"[GlobalJudge] conflict_batch={idx} error={exc}")
                        if event_callback is not None and bool(getattr(self.cfg, "run_monitor_batch_events", True)):
                            event_callback("global_conflict_judge_batch_error", {"batch_index": idx, "error": str(exc)})
                    finally:
                        progress.update(1)
        return suppressions, resolutions, errors

    @staticmethod
    def _split_pair_id(pair_id: str) -> tuple[str, str] | None:
        parts = [p.strip() for p in str(pair_id or "").split("||") if p.strip()]
        if len(parts) != 2:
            return None
        return parts[0], parts[1]

    @staticmethod
    def _pair_key(a_uid: str, b_uid: str) -> tuple[str, str]:
        return tuple(sorted((str(a_uid or "").strip(), str(b_uid or "").strip())))

    @classmethod
    def _canonical_pair_key_from_pair_id(cls, pair_id: str) -> tuple[str, str] | None:
        parsed = cls._split_pair_id(pair_id)
        if parsed is None:
            return None
        return cls._pair_key(parsed[0], parsed[1])

    @staticmethod
    def _normalize_relation_judgement(item: dict) -> tuple[dict, dict]:
        """Normalize an LLM relation judgement and expose invalid-shape diagnostics.

        Directional decisions without a relation label cannot be applied by the
        graph fusion layer.  Treating them as `none` prevents the same ambiguous
        pair from repeatedly cycling through later rounds, while preserving a
        counter so prompt/schema issues remain visible.
        """
        row = dict(item or {})
        decision = str(row.get("decision") or "none")
        a_rel = row.get("a_to_b_rel_type")
        b_rel = row.get("b_to_a_rel_type")
        stats = {"directional_without_reltype": 0, "normalized_to_none": 0}

        if decision == "none":
            row["decision"] = "none"
            row["a_to_b_rel_type"] = None
            row["b_to_a_rel_type"] = None
            return row, stats

        invalid = False
        if decision == "a_to_b" and not a_rel:
            invalid = True
        elif decision == "b_to_a" and not b_rel:
            invalid = True
        elif decision == "bidirectional" and not (a_rel or b_rel):
            invalid = True
        elif decision not in {"a_to_b", "b_to_a", "bidirectional", "none"}:
            invalid = True

        if invalid:
            stats["directional_without_reltype"] = 1 if decision in {"a_to_b", "b_to_a", "bidirectional"} else 0
            stats["normalized_to_none"] = 1
            row["decision"] = "none"
            row["a_to_b_rel_type"] = None
            row["b_to_a_rel_type"] = None
            reason = str(row.get("reason") or "")
            suffix = " [normalized_to_none: directional decision missing relation label]"
            row["reason"] = reason + suffix if suffix not in reason else reason
            return row, stats

        if decision == "a_to_b":
            row["b_to_a_rel_type"] = None
        elif decision == "b_to_a":
            row["a_to_b_rel_type"] = None
        row["decision"] = decision
        return row, stats

    def _judge_relation_candidates(self, candidates: list[PairRelationCandidate], event_callback=None) -> tuple[list[dict], list[str], dict]:
        judgements: list[dict] = []
        errors: list[str] = []
        batch_size = max(1, self.cfg.global_relation_batch_size)
        batches = [candidates[i:i + batch_size] for i in range(0, len(candidates), batch_size)]
        stats: dict = {
            "input_pairs": len(candidates),
            "input_unique_pairs": len({c.pair_id for c in candidates}),
            "output_judgements": 0,
            "missing_judgements": 0,
            "unknown_pair_ids": 0,
            "duplicate_output_pair_ids": 0,
            "directional_without_reltype": 0,
            "normalized_to_none": 0,
            "missing_judgement_samples": [],
            "missing_pair_ids": [],
            "unknown_pair_id_samples": [],
            "duplicate_output_pair_id_samples": [],
            "pair_id_corrected": 0,
            "corrected_pair_id_samples": [],
        }

        def run_batch(batch_index: int, batch: list[PairRelationCandidate]):
            payload = {
                "scope": "global",
                "pairs": [c.as_payload() for c in batch],
                "instructions": {
                    "allow_free_relation_labels": True,
                    "prefer_cross_section_links": True,
                    "batch_index": batch_index,
                    "total_pairs": len(candidates),
                },
            }
            t0 = time.perf_counter()
            output = self.llm_client.complete_structured("global_relation_judge", payload, PairRelationBatchOutput)
            return batch_index, batch, output, time.perf_counter() - t0

        max_workers = min(self.cfg.relation_judge_parallel_workers, max(1, len(batches)))
        with create_progress(len(batches), desc="Global relation judge", enabled=self.cfg.show_progress, unit="batch") as progress:
            with ThreadPoolExecutor(max_workers=max_workers) as ex:
                futures = {ex.submit(run_batch, idx, batch): idx for idx, batch in enumerate(batches)}
                for fut in as_completed(futures):
                    idx = futures[fut]
                    try:
                        batch_index, batch, output, elapsed = fut.result()
                        expected = [c.pair_id for c in batch]
                        expected_set = set(expected)
                        expected_by_key: dict[tuple[str, str], str] = {}
                        ambiguous_keys: set[tuple[str, str]] = set()
                        for pid in expected:
                            key = self._canonical_pair_key_from_pair_id(pid)
                            if key is None:
                                continue
                            if key in expected_by_key and expected_by_key[key] != pid:
                                ambiguous_keys.add(key)
                            else:
                                expected_by_key[key] = pid
                        for key in ambiguous_keys:
                            expected_by_key.pop(key, None)

                        seen: set[str] = set()
                        output_rows = output.judgements if output is not None else []
                        stats["output_judgements"] += len(output_rows)
                        for j in output_rows:
                            item = j.model_dump()
                            raw_pair_id = str(item.get("pair_id") or "")
                            corrected_pair_id = raw_pair_id
                            if raw_pair_id not in expected_set:
                                key = self._canonical_pair_key_from_pair_id(raw_pair_id)
                                if key is not None and key in expected_by_key:
                                    corrected_pair_id = expected_by_key[key]
                                    item["pair_id"] = corrected_pair_id
                                    stats["pair_id_corrected"] += 1
                                    if len(stats["corrected_pair_id_samples"]) < 10:
                                        stats["corrected_pair_id_samples"].append({"from": raw_pair_id, "to": corrected_pair_id})
                            if corrected_pair_id in seen:
                                stats["duplicate_output_pair_ids"] += 1
                                if len(stats["duplicate_output_pair_id_samples"]) < 10:
                                    stats["duplicate_output_pair_id_samples"].append(corrected_pair_id)
                                continue
                            seen.add(corrected_pair_id)
                            if corrected_pair_id not in expected_set:
                                stats["unknown_pair_ids"] += 1
                                if len(stats["unknown_pair_id_samples"]) < 10:
                                    stats["unknown_pair_id_samples"].append(raw_pair_id)
                                continue
                            normalized, norm_stats = self._normalize_relation_judgement(item)
                            stats["directional_without_reltype"] += int(norm_stats.get("directional_without_reltype", 0))
                            stats["normalized_to_none"] += int(norm_stats.get("normalized_to_none", 0))
                            judgements.append(normalized)
                        missing = [pid for pid in expected if pid not in seen]
                        if missing:
                            stats["missing_judgements"] += len(missing)
                            stats["missing_pair_ids"].extend(missing)
                            if len(stats["missing_judgement_samples"]) < 10:
                                stats["missing_judgement_samples"].extend(missing[: 10 - len(stats["missing_judgement_samples"])])
                            errors.append(f"[GlobalJudge] relation_batch={batch_index} missing_judgements={len(missing)} sample={missing[:3]}")
                        if event_callback is not None and bool(getattr(self.cfg, "run_monitor_batch_events", True)):
                            event_callback("global_relation_judge_batch_done", {
                                "batch_index": batch_index,
                                "input_pairs": len(batch),
                                "output_judgements": len(output_rows),
                                "missing_judgements": len(missing),
                                "elapsed_sec": elapsed,
                            })
                    except Exception as exc:
                        errors.append(f"[GlobalJudge] relation_batch={idx} error={exc}")
                        if event_callback is not None and bool(getattr(self.cfg, "run_monitor_batch_events", True)):
                            event_callback("global_relation_judge_batch_error", {"batch_index": idx, "error": str(exc)})
                    finally:
                        progress.update(1)
        return judgements, errors, stats
