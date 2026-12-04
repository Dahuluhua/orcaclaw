from __future__ import annotations

from collections import defaultdict
import copy
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field

from orca_kg.config import DemoConfig
from orca_kg.cache_manager import CacheManager
from orca_kg.extractors import (
    ContentExtractor,
    ContentLLMAgent,
    ExampleExtractor,
    FusionService,
    GlobalFusionService,
    GlobalJudgeService,
    GlobalValidator,
    RouterAgent,
    SyntaxExtractor,
    SyntaxLLMAgent,
    TemplateLLMAgent,
    Validator,
)
from orca_kg.extractors.graph_adapter import repair_bidirectional_anchors
from orca_kg.extractors.global_omission_audit import GlobalOmissionAuditService
from orca_kg.extractors.pairwise_similarity import (
    PairRelationCandidate,
    _build_non_anchor_neighbor_summary_map,
    _build_non_anchor_relation_pair_map,
    existing_non_anchor_relations,
    summarize_node,
)
from orca_kg.extractors.source_omission_audit import SourceOmissionAuditService, annotate_relation_scopes
from orca_kg.graph_builder import GraphStructureBuilder
from orca_kg.section_profile import build_section_profile, build_corpus_profile
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.loader import SimpleDocument
from orca_kg.progress import create_progress
from orca_kg.schemas import GraphRelation, KnowledgeGraph
from orca_kg.utils import _make_run_dir


@dataclass
class ExtractionResult:
    subgraph: KnowledgeGraph
    errors: list[str]
    diagnostics: dict = field(default_factory=dict)


class OrcaKnowledgeGraphAgent:
    def __init__(self, cfg: DemoConfig) -> None:
        self.cfg = cfg
        self.structure_builder = GraphStructureBuilder(cfg.graph_namespace, cfg.graph_build_id)
        self.last_errors: list[str] = []
        self.llm_client = OpenAILLMClient(cfg) if cfg.use_llm else None
        self.fusion = FusionService(cfg, self.llm_client)
        self.validator = Validator()
        self.global_fusion = GlobalFusionService()
        self.global_validator = GlobalValidator(cfg, self.llm_client)
        self.global_omission_audit = GlobalOmissionAuditService(cfg, self.llm_client)
        self.source_omission_audit = SourceOmissionAuditService(cfg, self.llm_client)
        self._frozen_best_screening_state: dict | None = None
        self._rejected_relation_pairs: dict[tuple[str, str], dict] = {}
        self._relation_judge_pair_history: dict[tuple[str, str], dict] = {}
        self._relation_missing_judgement_pairs: dict[tuple[str, str], dict] = {}
        self._channel_allocator_weights: dict[str, float] = {}
        self._channel_yield_history: list[dict] = []
        self._run_dir: Path | None = None
        self._run_monitor_path: Path | None = None
        self.cache = CacheManager(cfg)

        self.router = RouterAgent(cfg, self.llm_client)
        self.global_judge = GlobalJudgeService(cfg, self.llm_client)
        self.llm_agents = {}
        if self.llm_client is not None:
            self.llm_agents = {
                "syntax": SyntaxLLMAgent(self.llm_client),
                "content": ContentLLMAgent(self.llm_client),
                "template": TemplateLLMAgent(self.llm_client),
            }

        self.rule_fallback_extractors = {
            "syntax": SyntaxExtractor(),
            "content": ContentExtractor(),
            "template": ExampleExtractor(),
        }

    def _ensure_run_dir(self) -> None:
        """Initialize the per-run monitor directory and files lazily."""
        if self._run_dir is not None:
            return
        self._run_dir = _make_run_dir(self.cfg.output_dir)
        if not bool(getattr(self.cfg, "enable_run_monitor_log", True)):
            return
        self._run_monitor_path = self._run_dir / str(getattr(self.cfg, "run_monitor_log_filename", "global_judge_monitor.jsonl"))
        self._run_monitor_latest_path = self._run_dir / str(getattr(self.cfg, "run_monitor_latest_filename", "global_judge_monitor.latest.json"))
        self._run_monitor_path.parent.mkdir(parents=True, exist_ok=True)
        self._run_monitor_path.touch(exist_ok=True)
        if self.cfg.show_progress:
            print(f"[RUN LOG] monitor={self._run_monitor_path}", flush=True)

    def _json_safe(self, value):
        if isinstance(value, (str, int, float, bool)) or value is None:
            return value
        if isinstance(value, Path):
            return str(value)
        if isinstance(value, dict):
            return {str(k): self._json_safe(v) for k, v in value.items()}
        if isinstance(value, (list, tuple, set)):
            return [self._json_safe(v) for v in value]
        return str(value)

    def _log_run_event(self, event: str, payload: dict | None = None) -> None:
        """Append one JSONL monitor event and update a latest-state JSON file."""
        if not bool(getattr(self.cfg, "enable_run_monitor_log", True)):
            return
        try:
            if self._run_dir is None:
                self._ensure_run_dir()
            if self._run_monitor_path is None:
                return
            record = {
                "ts": datetime.now(timezone.utc).isoformat(),
                "event": str(event),
                "payload": self._json_safe(payload or {}),
            }
            with self._run_monitor_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
                f.flush()
            latest_path = getattr(self, "_run_monitor_latest_path", None)
            if latest_path is not None:
                latest_path.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception as exc:
            self.last_errors.append(f"[RunMonitor] event={event} error={exc}")

    def _make_judge_event_callback(self, round_index: int):
        def _callback(event: str, payload: dict | None = None) -> None:
            merged = {"round_index": int(round_index)}
            if isinstance(payload, dict):
                merged.update(payload)
            self._log_run_event(event, merged)
        return _callback

    def build(self, docs: list[SimpleDocument]) -> KnowledgeGraph:
        graph, contexts = self.structure_builder.build_structure(docs)
        self.last_errors = []
        self._frozen_best_screening_state = None
        self._rejected_relation_pairs = {}
        self._relation_judge_pair_history = {}
        self._relation_missing_judgement_pairs = {}
        self._channel_allocator_weights = {}
        self._channel_yield_history = []
        self._ensure_run_dir()
        self._log_run_event("build_start", {
            "documents": len(docs),
            "contexts": len(contexts),
            "output_dir": self.cfg.output_dir,
            "graph_namespace": self.cfg.graph_namespace,
            "graph_build_id": self.cfg.graph_build_id,
        })

        if not contexts:
            self._log_run_event("build_no_contexts", {"documents": len(docs)})
            return graph

        self._prepare_section_profiles(contexts)

        cached_pre_global = self.cache.try_load_pre_global(contexts)
        if cached_pre_global is not None:
            graph = cached_pre_global
            print(f"[CACHE] reused pre-global snapshot for {len(contexts)} sections")
            self._log_run_event("pre_global_cache_reused", {
                "sections": len(contexts),
                "nodes": len(graph.nodes),
                "relations": len(graph.relations),
            })
        else:
            if self.cfg.enable_parallel and len(contexts) > 1:
                self._build_parallel(contexts, graph)
            else:
                self._build_sequential(contexts, graph)
            repair_bidirectional_anchors(graph, None)
            self.cache.save_pre_global(contexts, graph)
            self._log_run_event("pre_global_cache_saved", {
                "sections": len(contexts),
                "nodes": len(graph.nodes),
                "relations": len(graph.relations),
            })

        prep_t0 = time.perf_counter()
        self._log_run_event("global_prep_start", {"nodes": len(graph.nodes), "relations": len(graph.relations)})
        if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
            print(f"[GLOBAL PREP] start (nodes={len(graph.nodes)}, rels={len(graph.relations)})", flush=True)

        if self.cfg.enable_post_cache_anchor_repair:
            stage_t0 = time.perf_counter()
            repair_bidirectional_anchors(graph, None)
            anchor_sec = time.perf_counter() - stage_t0
            self._log_run_event("global_prep_anchor_repair_done", {
                "sec": anchor_sec,
                "nodes": len(graph.nodes),
                "relations": len(graph.relations),
            })
            if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
                print(f"[GLOBAL PREP] anchor repair done (sec={anchor_sec:.2f}, "
                      f"nodes={len(graph.nodes)}, rels={len(graph.relations)})", flush=True)
        else:
            self._log_run_event("global_prep_anchor_repair_skipped", {"reason": "cached pre-global snapshot is assumed anchored"})
            if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
                print("[GLOBAL PREP] anchor repair skipped (cached pre-global snapshot is assumed anchored)", flush=True)

        stage_t0 = time.perf_counter()
        self._capture_local_build_profile(contexts, graph)
        local_profile_sec = time.perf_counter() - stage_t0
        self._log_run_event("global_prep_local_build_profile_done", {"sec": local_profile_sec})
        if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
            print(f"[GLOBAL PREP] local build profile captured (sec={local_profile_sec:.2f})", flush=True)

        suppressed_names: set[str] = set()
        if self.cfg.enable_global_processing:
            if self.cfg.enable_global_fusion:
                stage_t0 = time.perf_counter()
                fusion_stats = self.global_fusion.consolidate(
                    graph,
                    repair_anchors=self.cfg.enable_global_fusion_anchor_repair,
                )
                fusion_sec = time.perf_counter() - stage_t0
                self._log_run_event("global_prep_fusion_done", {
                    "sec": fusion_sec,
                    "stats": fusion_stats,
                    "nodes": len(graph.nodes),
                    "relations": len(graph.relations),
                })
                if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
                    print(f"[GLOBAL PREP] global fusion consolidate done "
                          f"(sec={fusion_sec:.2f}, stats={fusion_stats}, "
                          f"nodes={len(graph.nodes)}, rels={len(graph.relations)})", flush=True)
            prep_sec = time.perf_counter() - prep_t0
            self._log_run_event("global_prep_done", {"sec": prep_sec, "nodes": len(graph.nodes), "relations": len(graph.relations)})
            if self.cfg.show_progress and self.cfg.enable_global_prep_timing:
                print(f"[GLOBAL PREP] done (total_sec={prep_sec:.2f})", flush=True)
            if self.cfg.enable_global_judge and self.global_judge.enabled():
                self._run_adaptive_global_judge(graph, suppressed_names)

        self._link_sections_by_shared_entities(graph)
        self._link_examples_to_sections(graph)
        repair_bidirectional_anchors(graph, None)

        if self.cfg.enable_global_processing and self.cfg.enable_global_fusion:
            self.global_fusion.finalize(graph)
            repair_bidirectional_anchors(graph, None)
        annotate_relation_scopes(graph)
        if self.cfg.enable_validator and self.cfg.enable_global_processing and self.cfg.enable_global_validator:
            global_validation = self.global_validator.validate_graph(graph, suppressed_names=suppressed_names)
            self.last_errors.extend(global_validation.warnings)
        if self.source_omission_audit.enabled():
            try:
                self.source_omission_audit.audit(docs, contexts, graph)
            except Exception as exc:
                self.last_errors.append(f"[SourceOmissionAudit] {exc}")
        if self.global_omission_audit.enabled():
            try:
                final_candidates: list[PairRelationCandidate] | None = None
                if self._frozen_best_screening_state is not None:
                    final_candidates = self._restore_frozen_screening_state(graph, self._frozen_best_screening_state)
                    if self.cfg.show_progress:
                        reused_from = self._frozen_best_screening_state.get("round_index")
                        print(f"[GLOBAL OMISSION AUDIT] reusing frozen screening state from best snapshot round {reused_from}")
                if final_candidates is None:
                    final_candidates = self.global_validator.collect_relation_candidates(graph, rejected_pairs=self._active_rejected_pair_keys(graph), conflict_uids=set())
                audit = self.global_omission_audit.audit_round(graph, final_candidates, round_index=0, phase="final", final=True)
                if audit.get("additional_judgements"):
                    changed = self.global_fusion.apply_relation_judgements(graph, audit["additional_judgements"])
                    if changed:
                        repair_bidirectional_anchors(graph, None)
                        self.global_fusion.finalize(graph)
            except Exception as exc:
                self.last_errors.append(f"[GlobalOmissionAudit] {exc}")
        return graph


    def _prepare_section_profiles(self, contexts: list[tuple[SimpleDocument, object]]) -> None:
        if not getattr(self.cfg, "enable_block_aware_profile", True):
            return
        profiles: list[dict] = []
        ordered_contexts: list[object] = []
        for doc, context in contexts:
            profile = build_section_profile(doc.page_content or "", doc.metadata or {})
            setattr(context, "section_profile", profile)
            profiles.append(profile)
            ordered_contexts.append(context)
        corpus = build_corpus_profile(profiles, self.cfg.llm_max_chars)
        for context in ordered_contexts:
            profile = getattr(context, "section_profile", {}) or {}
            profile["corpus"] = corpus
            setattr(context, "section_profile", profile)
        if self.llm_client is not None:
            setattr(self.llm_client, "_last_section_profile_corpus", corpus)

    def _augment_selected_agents(self, selected_agents: tuple[str, ...], context: object) -> tuple[str, ...]:
        ordered = list(dict.fromkeys(selected_agents or ("content",)))
        profile = getattr(context, "section_profile", {}) or {}
        adaptive = profile.get("adaptive") or {}
        block_counts = profile.get("block_counts") or {}
        if adaptive.get("syntax_priority") == "high" and "syntax" not in ordered:
            ordered.append("syntax")
        if adaptive.get("template_priority") == "high" and "template" not in ordered:
            ordered.append("template")
        if adaptive.get("content_priority") != "low" and "content" not in ordered:
            ordered.append("content")
        # table/code-heavy sections often need both syntax and template even if the router undershoots.
        if (block_counts.get("markdown_table", 0) + block_counts.get("pseudo_table", 0) + block_counts.get("code_block", 0)) >= 2:
            for fam in ("syntax", "template"):
                if fam not in ordered:
                    ordered.append(fam)
        return tuple(ordered)

    def _capture_local_build_profile(self, contexts: list[tuple[SimpleDocument, object]], graph: KnowledgeGraph) -> None:
        if self.llm_client is None:
            return
        section_kind_counts: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
        for node in graph.nodes.values():
            if node.kind in {"Manual", "Chapter", "Section", "Chunk"}:
                continue
            section_uids = node.properties.get("source_section_uid", [])
            if not isinstance(section_uids, list):
                section_uids = [section_uids] if section_uids not in (None, "") else []
            for section_uid in section_uids:
                section_kind_counts[str(section_uid)][node.kind] += 1
        pressured_sections = 0
        weak_sections = 0
        syntax_pressured = 0
        weak_syntax_sections = 0
        for _, context in contexts:
            profile = getattr(context, "section_profile", {}) or {}
            cue_counts = profile.get("cue_counts") or {}
            adaptive = profile.get("adaptive") or {}
            kind_counts = section_kind_counts.get(getattr(context, "section_uid", ""), {})
            rich_content = sum(kind_counts.get(k, 0) for k in ("Problem", "Solution", "Recommendation", "WorkflowStep", "UseCase", "Warning", "Program", "Module", "EnvironmentVariable", "FileType"))
            rich_syntax = sum(kind_counts.get(k, 0) for k in ("SyntaxCommand", "SyntaxBlock", "SyntaxOption", "SyntaxParameter", "SyntaxPattern"))
            content_pressure = (cue_counts.get("content", 0) + cue_counts.get("workflow", 0) >= 2) or adaptive.get("content_priority") == "high"
            syntax_pressure = cue_counts.get("syntax", 0) >= 2 or adaptive.get("syntax_priority") == "high"
            if content_pressure:
                pressured_sections += 1
                if rich_content < 2:
                    weak_sections += 1
            if syntax_pressure:
                syntax_pressured += 1
                if rich_syntax < 2:
                    weak_syntax_sections += 1
        coverage_pressure = (weak_sections / pressured_sections) if pressured_sections else 0.0
        syntax_pressure_ratio = (weak_syntax_sections / syntax_pressured) if syntax_pressured else 0.0
        payload = {
            "coverage_pressure": coverage_pressure,
            "syntax_pressure": syntax_pressure_ratio,
            "pressured_sections": pressured_sections,
            "weak_sections": weak_sections,
            "syntax_pressured_sections": syntax_pressured,
            "weak_syntax_sections": weak_syntax_sections,
        }
        setattr(self.llm_client, "_last_local_build_profile", payload)

    def _compute_global_round_cap(self, initial_conflicts: int, initial_relation_candidates: int) -> int:
        configured = self.cfg.global_judge_max_rounds
        if configured and configured > 0:
            return configured
        total_batches = math.ceil(initial_conflicts / max(1, self.cfg.global_judge_batch_size))
        total_batches += math.ceil(initial_relation_candidates / max(1, self.cfg.global_relation_batch_size))
        dynamic = 2 + math.ceil(math.log2(total_batches + 1)) * 2
        return max(self.cfg.global_judge_min_rounds, min(self.cfg.global_judge_hard_cap, dynamic))

    def _run_adaptive_global_judge(self, graph: KnowledgeGraph, suppressed_names: set[str]) -> None:
        prev_pending: int | None = None
        stall_rounds = 0
        round_index = 0
        round_cap: int | None = None
        trajectory: list[dict] = []
        best_snapshot: KnowledgeGraph | None = None
        best_snapshot_meta: dict | None = None
        best_screening_state: dict | None = None

        while True:
            display_round = round_index + 1
            round_stage_t0 = time.perf_counter()
            self._log_run_event("global_judge_round_start", {
                "round_index": display_round,
                "nodes": len(graph.nodes),
                "relations": len(graph.relations),
            })
            if self.cfg.show_progress:
                print(f"[GLOBAL JUDGE] round={display_round} conflict scan ...")
            conflict_t0 = time.perf_counter()
            conflicts = self.global_validator.collect_conflicts(graph, suppressed_names=suppressed_names)
            conflict_sec = time.perf_counter() - conflict_t0
            self._log_run_event("global_judge_conflict_scan_done", {
                "round_index": display_round,
                "conflicts": len(conflicts),
                "sec": conflict_sec,
            })
            if self.cfg.show_progress:
                print(f"[GLOBAL JUDGE] round={display_round} conflict scan done "
                      f"(conflicts={len(conflicts)}, sec={conflict_sec:.2f})", flush=True)
                print(f"[GLOBAL JUDGE] round={display_round} relation candidate screening ...")
            prune_t0 = time.perf_counter()
            self._prune_rejected_relation_pairs(graph)
            prune_sec = time.perf_counter() - prune_t0
            conflict_uids = {cand.uid for conflict in conflicts for cand in conflict.candidates}
            active_rejected_t0 = time.perf_counter()
            active_rejected = self._active_rejected_pair_keys(graph, conflict_uids=conflict_uids)
            active_rejected_sec = time.perf_counter() - active_rejected_t0
            screening_t0 = time.perf_counter()
            relation_candidates = self.global_validator.collect_relation_candidates(
                graph,
                rejected_pairs=active_rejected,
                conflict_uids=conflict_uids,
            )
            screening_sec = time.perf_counter() - screening_t0
            relation_candidates, previously_judged_filter_stats = self._filter_previously_judged_relation_candidates(
                relation_candidates,
                round_index=display_round,
            )
            relation_candidates, missing_retry_stats = self._apply_missing_judgement_retries(
                graph,
                relation_candidates,
                round_index=display_round,
                rejected_pairs=active_rejected,
            )
            relation_candidates, channel_allocator_stats = self._apply_adaptive_channel_allocator(
                relation_candidates,
                round_index=display_round,
            )
            screening_total_sec = time.perf_counter() - round_stage_t0
            self._log_run_event("global_judge_relation_screening_done", {
                "round_index": display_round,
                "candidates": len(relation_candidates),
                "previously_judged_filtered_out": previously_judged_filter_stats.get("previously_judged_filtered_out", 0),
                "missing_retry": missing_retry_stats,
                "adaptive_channel_allocator": channel_allocator_stats,
                "prune_sec": prune_sec,
                "active_rejected_sec": active_rejected_sec,
                "screening_sec": screening_sec,
                "total_stage_sec": screening_total_sec,
            })
            if self.cfg.show_progress:
                filtered_prev = previously_judged_filter_stats.get("previously_judged_filtered_out", 0)
                retried_missing = missing_retry_stats.get("retried_this_round", 0) if isinstance(missing_retry_stats, dict) else 0
                channel_after = channel_allocator_stats.get("after_counts", {}) if isinstance(channel_allocator_stats, dict) else {}
                print(f"[GLOBAL JUDGE] round={display_round} relation candidate screening done "
                      f"(candidates={len(relation_candidates)}, previously_judged_filtered_out={filtered_prev}, "
                      f"missing_retried={retried_missing}, channel_after={channel_after}, "
                      f"prune_sec={prune_sec:.2f}, active_rejected_sec={active_rejected_sec:.2f}, "
                      f"screening_sec={screening_sec:.2f}, total_stage_sec={screening_total_sec:.2f})", flush=True)
            pending = len(conflicts) + len(relation_candidates)

            if round_cap is None:
                round_cap = self._compute_global_round_cap(len(conflicts), len(relation_candidates))

            if pending == 0 and round_index >= self.cfg.global_judge_min_rounds:
                break

            if prev_pending is not None and prev_pending > 0:
                progress_ratio = max(0.0, (prev_pending - pending) / prev_pending)
                if progress_ratio < self.cfg.global_judge_min_progress_ratio:
                    stall_rounds += 1
                else:
                    stall_rounds = 0
            stop_requested = False
            if round_index >= self.cfg.global_judge_min_rounds and stall_rounds >= self.cfg.global_judge_stall_patience:
                stop_requested = True
            if round_index >= round_cap:
                stop_requested = True
            if stop_requested and pending > 0 and self.global_omission_audit.enabled():
                try:
                    audit = self.global_omission_audit.audit_round(graph, relation_candidates, round_index=round_index, phase="pre_stop", final=False)
                    extra = audit.get("additional_judgements") or []
                    if extra:
                        changed = self.global_fusion.apply_relation_judgements(graph, extra)
                        if changed:
                            self.global_fusion.finalize(graph)
                            repair_bidirectional_anchors(graph, None)
                    report = audit.get("report") or {}
                    stop_bucket = next((b for b in report.get("buckets", []) if b.get("bucket") == self.cfg.omission_gate_bucket), {})
                    snapshot_meta = {
                        "round_index": round_index,
                        "pending": pending,
                        "conflicts": len(conflicts),
                        "relation_candidates": len(relation_candidates),
                        "pass_stop_gate": audit.get("pass_stop_gate", True),
                        "gate_upper_bound": stop_bucket.get("wilson_upper_bound"),
                        "gate_material_rate": stop_bucket.get("estimated_material_missed_rate"),
                    }
                    if self.cfg.enable_best_round_restore:
                        if best_snapshot_meta is None or self._is_better_stop_snapshot(snapshot_meta, best_snapshot_meta):
                            best_snapshot = copy.deepcopy(graph)
                            best_snapshot_meta = snapshot_meta
                            best_screening_state = self._freeze_screening_state(graph, relation_candidates, round_index=round_index)
                    if not audit.get("pass_stop_gate", True) and round_index < self.cfg.global_judge_hard_cap:
                        stop_requested = False
                        stall_rounds = 0
                except Exception as exc:
                    self.last_errors.append(f"[GlobalOmissionAudit] {exc}")
            if stop_requested:
                break

            round_index += 1
            global_report = getattr(self.llm_client, "_last_global_candidate_report", None)
            diag = getattr(global_report, "diagnostics", {}) if global_report is not None else {}
            raw_prefiltered = diag.get("raw_prefiltered_pairs")
            pre_budget = diag.get("candidate_budget_used")
            final_budget = diag.get("final_pair_budget_used")
            channel_counts = diag.get("channel_pair_counts") if isinstance(diag, dict) else None
            channel_str = ""
            if isinstance(channel_counts, dict) and channel_counts:
                ordered = [f"{k}={v}" for k, v in sorted(channel_counts.items())]
                channel_str = " channel_pairs{" + ", ".join(ordered) + "}"
            self._log_run_event("global_judge_round_candidates", {
                "round_index": round_index,
                "conflicts": len(conflicts),
                "raw_prefiltered_candidates": raw_prefiltered,
                "prefilter_budget": pre_budget,
                "relation_candidates": len(relation_candidates),
                "final_pair_budget": final_budget,
                "previously_judged_filtered_out": previously_judged_filter_stats.get("previously_judged_filtered_out", 0),
                "channel_pair_counts": channel_counts or {},
                "conflict_batch_size": self.cfg.global_judge_batch_size,
                "relation_batch_size": self.cfg.global_relation_batch_size,
            })
            print(
                f"[GLOBAL JUDGE] round={round_index} conflicts={len(conflicts)} "
                f"raw_prefiltered_candidates={raw_prefiltered if raw_prefiltered is not None else 'n/a'} "
                f"prefilter_budget={pre_budget if pre_budget is not None else 'n/a'} "
                f"relation_candidates={len(relation_candidates)} final_pair_budget={final_budget if final_budget is not None else 'n/a'}"
                f"{channel_str} conflict_batch_size={self.cfg.global_judge_batch_size} relation_batch_size={self.cfg.global_relation_batch_size}"
            )
            rejudge_stats = self._summarize_rejudged_relation_pairs(relation_candidates, round_index=round_index)
            judge_t0 = time.perf_counter()
            new_suppressions, resolutions, relation_judgements, judge_errors, relation_output_stats = self.global_judge.resolve_round(
                graph,
                conflicts,
                relation_candidates,
                event_callback=self._make_judge_event_callback(round_index),
            )
            self._log_run_event("global_judge_llm_round_done", {
                "round_index": round_index,
                "sec": time.perf_counter() - judge_t0,
                "conflict_resolutions": len(resolutions),
                "relation_judgements": len(relation_judgements),
                "judge_errors": len(judge_errors),
            })
            self.last_errors.extend(judge_errors)
            round_yield = self._summarize_relation_judge_yield(relation_judgements)
            missing_state_stats = self._update_missing_judgement_state(
                graph,
                relation_candidates,
                relation_judgements,
                relation_output_stats if isinstance(relation_output_stats, dict) else {},
                round_index=round_index,
            )
            channel_allocator_update_stats = self._update_adaptive_channel_allocator(round_yield, round_index=round_index)
            changed = False
            relation_fusion_stats: dict = {}
            rejected_state_stats: dict = {}
            if resolutions:
                conflict_changed, extra_suppressions = self.global_fusion.apply_judge_resolutions(graph, resolutions)
                changed = changed or conflict_changed
                suppressed_names.update(extra_suppressions)
            if relation_judgements:
                rejected_state_stats = self._update_rejected_relation_pairs(
                    graph,
                    relation_judgements,
                    round_index=round_index,
                    conflict_uids=conflict_uids,
                )
                relation_changed, relation_fusion_stats = self.global_fusion.apply_relation_judgements_with_stats(graph, relation_judgements)
                changed = changed or relation_changed
                self._update_relation_judge_pair_history(
                    graph,
                    relation_judgements,
                    round_index=round_index,
                    fusion_stats=relation_fusion_stats,
                )
            suppressed_names.update(new_suppressions)
            if self.cfg.enable_global_fusion:
                self.global_fusion.consolidate(graph)
            repair_bidirectional_anchors(graph, None)
            if self.global_omission_audit.enabled() and self.cfg.global_omission_round_interval > 0 and (round_index % self.cfg.global_omission_round_interval == 0):
                try:
                    next_relation_candidates = self.global_validator.collect_relation_candidates(graph, rejected_pairs=self._active_rejected_pair_keys(graph), conflict_uids=set())
                    audit = self.global_omission_audit.audit_round(graph, next_relation_candidates, round_index=round_index, phase="round", final=False)
                    extra = audit.get("additional_judgements") or []
                    if extra:
                        changed2 = self.global_fusion.apply_relation_judgements(graph, extra)
                        changed = changed or changed2
                        if changed2:
                            self.global_fusion.finalize(graph)
                            repair_bidirectional_anchors(graph, None)
                except Exception as exc:
                    self.last_errors.append(f"[GlobalOmissionAudit] {exc}")

            round_record = {
                "round_index": round_index,
                "pending": pending,
                "conflicts": len(conflicts),
                "relation_candidates": len(relation_candidates),
                "changed": bool(changed),
                "new_suppressions": len(new_suppressions),
                "stall_rounds": stall_rounds,
                "relation_judge_yield": round_yield,
                "relation_judge_diagnostics": {
                    "yield": round_yield,
                    "llm_output": relation_output_stats if isinstance(relation_output_stats, dict) else {},
                    "rejudge": rejudge_stats,
                    "previously_judged_filter": previously_judged_filter_stats,
                    "missing_judgement_state": missing_state_stats,
                    "adaptive_channel_allocator": channel_allocator_stats,
                    "adaptive_channel_allocator_update": channel_allocator_update_stats,
                    "rejected_state": rejected_state_stats,
                    "fusion": relation_fusion_stats,
                },
                "candidate_diagnostics": diag if isinstance(diag, dict) else {},
            }
            trajectory.append(round_record)
            self._log_run_event("global_judge_round_summary", round_record)
            if not changed and not new_suppressions and round_index >= self.cfg.global_judge_min_rounds:
                stall_rounds += 1
            prev_pending = pending

        if self.cfg.enable_best_round_restore and best_snapshot is not None and best_snapshot_meta is not None:
            graph.nodes = best_snapshot.nodes
            graph.relations = best_snapshot.relations
            graph.graph_namespace = best_snapshot.graph_namespace
            graph.graph_build_id = best_snapshot.graph_build_id
            self._frozen_best_screening_state = copy.deepcopy(best_screening_state) if best_screening_state is not None else None
            if best_screening_state is not None:
                self._rejected_relation_pairs = copy.deepcopy(best_screening_state.get('rejected_relation_pairs') or {})
                self._relation_judge_pair_history = copy.deepcopy(best_screening_state.get('relation_judge_pair_history') or {})
                self._relation_missing_judgement_pairs = copy.deepcopy(best_screening_state.get('relation_missing_judgement_pairs') or {})
                self._channel_allocator_weights = copy.deepcopy(best_screening_state.get('channel_allocator_weights') or {})
                self._channel_yield_history = copy.deepcopy(best_screening_state.get('channel_yield_history') or [])
            print(f"[GLOBAL JUDGE] restored best pre-stop snapshot from round {best_snapshot_meta['round_index']} (upper_bound={best_snapshot_meta.get('gate_upper_bound')})")
            self._write_global_judge_trajectory(trajectory, best_snapshot_meta)
        else:
            self._frozen_best_screening_state = None
            self._write_global_judge_trajectory(trajectory, None)


    def _freeze_screening_state(self, graph: KnowledgeGraph, relation_candidates: list[PairRelationCandidate], round_index: int) -> dict | None:
        if self.llm_client is None:
            return None
        report = getattr(self.llm_client, "_last_global_candidate_report", None)
        debug = getattr(self.llm_client, "_last_global_candidate_debug", None)
        refreshed_candidates = self._refresh_relation_candidates_for_graph(graph, relation_candidates)
        refreshed_debug = self._refresh_candidate_debug_for_graph(graph, debug or {})
        refreshed_report = copy.deepcopy(report)
        if refreshed_report is not None:
            try:
                refreshed_report.selected_candidate_pairs = len(refreshed_candidates)
                if isinstance(refreshed_report.diagnostics, dict):
                    refreshed_report.diagnostics["raw_selected_candidates"] = len(refreshed_candidates)
                    refreshed_report.diagnostics["final_pair_count"] = len(refreshed_candidates)
            except Exception:
                pass
        return {
            "round_index": round_index,
            "relation_candidates": refreshed_candidates,
            "candidate_report": refreshed_report,
            "candidate_debug": refreshed_debug,
            "rejected_relation_pairs": copy.deepcopy(self._rejected_relation_pairs),
            "relation_judge_pair_history": copy.deepcopy(self._relation_judge_pair_history),
            "relation_missing_judgement_pairs": copy.deepcopy(self._relation_missing_judgement_pairs),
            "channel_allocator_weights": copy.deepcopy(self._channel_allocator_weights),
            "channel_yield_history": copy.deepcopy(self._channel_yield_history),
            "similarity_static_cache": copy.deepcopy(getattr(self.llm_client, "_global_similarity_static_cache", None)),
            "similarity_frontier_cache": copy.deepcopy(getattr(self.llm_client, "_global_similarity_frontier_cache", None)),
        }

    def _restore_frozen_screening_state(self, graph: KnowledgeGraph, state: dict | None) -> list[PairRelationCandidate] | None:
        if self.llm_client is None or not state:
            return None
        candidates = self._refresh_relation_candidates_for_graph(graph, state.get("relation_candidates") or [], rejected_pairs=self._active_rejected_pair_keys(graph))
        debug = self._refresh_candidate_debug_for_graph(graph, state.get("candidate_debug") or {}, rejected_pairs=self._active_rejected_pair_keys(graph))
        report = copy.deepcopy(state.get("candidate_report"))
        if report is not None:
            try:
                report.selected_candidate_pairs = len(candidates)
                if isinstance(report.diagnostics, dict):
                    report.diagnostics["raw_selected_candidates"] = len(candidates)
                    report.diagnostics["final_pair_count"] = len(candidates)
                    report.diagnostics["screening_state_reused_for_final_audit"] = True
            except Exception:
                pass
        setattr(self.llm_client, "_last_global_candidate_report", report)
        setattr(self.llm_client, "_last_global_candidate_debug", debug)
        if "relation_judge_pair_history" in state:
            self._relation_judge_pair_history = copy.deepcopy(state.get("relation_judge_pair_history") or {})
        if "relation_missing_judgement_pairs" in state:
            self._relation_missing_judgement_pairs = copy.deepcopy(state.get("relation_missing_judgement_pairs") or {})
        if "channel_allocator_weights" in state:
            self._channel_allocator_weights = copy.deepcopy(state.get("channel_allocator_weights") or {})
        if "channel_yield_history" in state:
            self._channel_yield_history = copy.deepcopy(state.get("channel_yield_history") or [])
        if "similarity_static_cache" in state:
            setattr(self.llm_client, "_global_similarity_static_cache", copy.deepcopy(state.get("similarity_static_cache")))
        if "similarity_frontier_cache" in state:
            setattr(self.llm_client, "_global_similarity_frontier_cache", copy.deepcopy(state.get("similarity_frontier_cache")))
        return candidates

    def _refresh_relation_candidates_for_graph(
        self,
        graph: KnowledgeGraph,
        relation_candidates: list[PairRelationCandidate],
        rejected_pairs: set[tuple[str, str]] | None = None,
    ) -> list[PairRelationCandidate]:
        refreshed: list[PairRelationCandidate] = []
        if not relation_candidates:
            return refreshed
        # Build once instead of scanning graph.relations for every candidate.
        relation_pair_map = _build_non_anchor_relation_pair_map(graph)
        neighbor_summary_map = _build_non_anchor_neighbor_summary_map(graph)
        summary_cache: dict[str, dict] = {}
        neighbor_cache: dict[str, list[str]] = {}
        for cand in relation_candidates:
            a_uid = str((cand.node_a or {}).get("uid", ""))
            b_uid = str((cand.node_b or {}).get("uid", ""))
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes:
                continue
            pair_key = self._pair_key(a_uid, b_uid)
            if rejected_pairs and pair_key in rejected_pairs:
                continue
            current_existing = relation_pair_map.get(pair_key, [])
            if current_existing:
                continue
            refreshed.append(PairRelationCandidate(
                pair_id=f"{a_uid}||{b_uid}",
                similarity=float(cand.similarity),
                node_a=summarize_node(graph, graph.nodes[a_uid], summary_cache=summary_cache, neighbor_cache=neighbor_cache, neighbor_summary_map=neighbor_summary_map),
                node_b=summarize_node(graph, graph.nodes[b_uid], summary_cache=summary_cache, neighbor_cache=neighbor_cache, neighbor_summary_map=neighbor_summary_map),
                existing_relations=current_existing,
            ))
        return refreshed

    def _refresh_candidate_debug_for_graph(
        self,
        graph: KnowledgeGraph,
        debug: dict | None,
        rejected_pairs: set[tuple[str, str]] | None = None,
    ) -> dict:
        payload = copy.deepcopy(debug or {})
        for key in ("budget_residual_prefilter_pairs", "threshold_residual_pairs", "scheduler_delayed_residual_pairs", "topk_residual_pairs", "budget_residual_after_scoring_pairs"):
            items = payload.get(key)
            if isinstance(items, list):
                payload[key] = self._refresh_residual_payloads_for_graph(graph, items, rejected_pairs=rejected_pairs)
        return payload

    def _refresh_residual_payloads_for_graph(
        self,
        graph: KnowledgeGraph,
        items: list[dict],
        rejected_pairs: set[tuple[str, str]] | None = None,
    ) -> list[dict]:
        refreshed: list[dict] = []
        if not items:
            return refreshed
        relation_pair_map = _build_non_anchor_relation_pair_map(graph)
        neighbor_summary_map = _build_non_anchor_neighbor_summary_map(graph)
        summary_cache: dict[str, dict] = {}
        neighbor_cache: dict[str, list[str]] = {}
        for item in items:
            node_a = item.get("node_a") or {}
            node_b = item.get("node_b") or {}
            a_uid = str(node_a.get("uid", ""))
            b_uid = str(node_b.get("uid", ""))
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes:
                continue
            pair_key = self._pair_key(a_uid, b_uid)
            if rejected_pairs and pair_key in rejected_pairs:
                continue
            current_existing = relation_pair_map.get(pair_key, [])
            if current_existing:
                continue
            row = copy.deepcopy(item)
            row["pair_id"] = f"{a_uid}||{b_uid}"
            row["node_a"] = summarize_node(graph, graph.nodes[a_uid], summary_cache=summary_cache, neighbor_cache=neighbor_cache, neighbor_summary_map=neighbor_summary_map)
            row["node_b"] = summarize_node(graph, graph.nodes[b_uid], summary_cache=summary_cache, neighbor_cache=neighbor_cache, neighbor_summary_map=neighbor_summary_map)
            row["existing_relations"] = current_existing
            refreshed.append(row)
        return refreshed

    @staticmethod
    def _split_pair_id(pair_id: str) -> tuple[str, str] | None:
        parts = [p.strip() for p in str(pair_id or "").split("||") if p.strip()]
        if len(parts) != 2:
            return None
        return parts[0], parts[1]

    @staticmethod
    def _pair_key(a_uid: str, b_uid: str) -> tuple[str, str]:
        return tuple(sorted((str(a_uid or "").strip(), str(b_uid or "").strip())))

    def _pair_key_from_pair_id(self, pair_id: str) -> tuple[str, str] | None:
        parsed = self._split_pair_id(pair_id)
        if parsed is None:
            return None
        return self._pair_key(parsed[0], parsed[1])

    def _canonicalize_uid(self, graph: KnowledgeGraph, uid: str) -> str:
        canonicalizer = getattr(self.global_fusion, "canonicalize_uid", None)
        if callable(canonicalizer):
            return str(canonicalizer(graph, uid) or "").strip()
        return str(uid or "").strip()

    def _canonical_pair_key_from_pair_id(self, graph: KnowledgeGraph, pair_id: str) -> tuple[str, str] | None:
        parsed = self._split_pair_id(pair_id)
        if parsed is None:
            return None
        a_uid = self._canonicalize_uid(graph, parsed[0])
        b_uid = self._canonicalize_uid(graph, parsed[1])
        if not a_uid or not b_uid:
            return None
        return self._pair_key(a_uid, b_uid)

    @staticmethod
    def _node_signature(graph: KnowledgeGraph, uid: str) -> tuple:
        node = graph.nodes[uid]
        props = node.properties or {}
        return (
            uid,
            node.kind,
            str(node.name),
            tuple(sorted(str(x) for x in props.get("source_section_uid", []) if x)) if isinstance(props.get("source_section_uid"), list) else (str(props.get("source_section_uid", "")),),
        )

    def _prune_rejected_relation_pairs(self, graph: KnowledgeGraph) -> None:
        if not self._rejected_relation_pairs:
            return
        pruned: dict[tuple[str, str], dict] = {}
        for key, row in self._rejected_relation_pairs.items():
            a_uid, b_uid = key
            a_uid = self._canonicalize_uid(graph, a_uid)
            b_uid = self._canonicalize_uid(graph, b_uid)
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes or a_uid == b_uid:
                continue
            new_key = self._pair_key(a_uid, b_uid)
            a_sig = self._node_signature(graph, new_key[0])
            b_sig = self._node_signature(graph, new_key[1])
            # If the endpoint UID was canonicalized, keep the rejection under the
            # surviving UID with fresh signatures. Otherwise require signatures
            # to match so materially changed nodes can be reconsidered.
            if new_key == key and (row.get("a_sig") != a_sig or row.get("b_sig") != b_sig):
                continue
            new_row = dict(row)
            new_row.update({
                "pair_id": f"{new_key[0]}||{new_key[1]}",
                "a_uid": new_key[0],
                "b_uid": new_key[1],
                "a_sig": a_sig,
                "b_sig": b_sig,
            })
            pruned[new_key] = new_row
        self._rejected_relation_pairs = pruned

    def _active_rejected_pair_keys(self, graph: KnowledgeGraph, conflict_uids: set[str] | None = None) -> set[tuple[str, str]]:
        self._prune_rejected_relation_pairs(graph)
        conflict_uids = conflict_uids or set()
        out: set[tuple[str, str]] = set()
        for key, row in self._rejected_relation_pairs.items():
            if row.get("a_uid") in conflict_uids or row.get("b_uid") in conflict_uids:
                continue
            out.add(key)
        return out

    def _summarize_relation_judge_yield(self, relation_judgements: list[dict]) -> dict:
        debug = getattr(self.llm_client, "_last_global_candidate_debug", None) if self.llm_client is not None else None
        pair_channels = (debug or {}).get("pair_channels", {}) if isinstance(debug, dict) else {}
        accept_decisions = {"a_to_b", "b_to_a", "bidirectional"}
        by_channel: dict[str, dict[str, int]] = {}
        by_decision: dict[str, int] = {}
        total = 0
        accepted_total = 0
        none_total = 0
        directional_without_reltype = 0
        invalid_or_unknown = 0
        for item in relation_judgements or []:
            total += 1
            decision = str(item.get("decision") or "unknown")
            by_decision[decision] = by_decision.get(decision, 0) + 1
            is_accepted = decision in accept_decisions
            if is_accepted:
                accepted_total += 1
                if decision == "a_to_b" and not item.get("a_to_b_rel_type"):
                    directional_without_reltype += 1
                elif decision == "b_to_a" and not item.get("b_to_a_rel_type"):
                    directional_without_reltype += 1
                elif decision == "bidirectional" and not (item.get("a_to_b_rel_type") or item.get("b_to_a_rel_type")):
                    directional_without_reltype += 1
            elif decision == "none":
                none_total += 1
            else:
                invalid_or_unknown += 1
            key = self._pair_key_from_pair_id(str(item.get("pair_id") or ""))
            if key is not None:
                channels = pair_channels.get("||".join(key)) or ["unknown"]
            else:
                channels = ["unknown"]
            for channel in channels:
                row = by_channel.setdefault(str(channel), {"judged": 0, "accepted": 0, "none": 0, "uncertain": 0, "merge": 0})
                row["judged"] += 1
                if is_accepted:
                    row["accepted"] += 1
                elif decision == "none":
                    row["none"] += 1
                elif decision == "merge":
                    row["merge"] += 1
                else:
                    row["uncertain"] += 1
        for row in by_channel.values():
            judged = max(1, row.get("judged", 0))
            row["yield_pct_x1000"] = int(round(1000 * row.get("accepted", 0) / judged))
        accepted_rate_x1000 = int(round(1000 * accepted_total / max(1, total)))
        return {
            "total": total,
            "accepted_decisions": accepted_total,
            "none": none_total,
            "directional_without_reltype": directional_without_reltype,
            "invalid_or_unknown": invalid_or_unknown,
            "accepted_rate_x1000": accepted_rate_x1000,
            "by_channel": by_channel,
            "by_decision": by_decision,
        }

    def _filter_previously_judged_relation_candidates(self, relation_candidates: list[PairRelationCandidate], round_index: int) -> tuple[list[PairRelationCandidate], dict]:
        filtered: list[PairRelationCandidate] = []
        last_decision_counts: dict[str, int] = {}
        samples: list[dict] = []
        input_pairs = 0
        unique_pairs: set[tuple[str, str]] = set()
        filtered_out = 0
        for cand in relation_candidates or []:
            node_a = cand.node_a or {}
            node_b = cand.node_b or {}
            key = self._pair_key(str(node_a.get("uid", "")), str(node_b.get("uid", "")))
            if not key[0] or not key[1]:
                filtered.append(cand)
                continue
            input_pairs += 1
            unique_pairs.add(key)
            hist = self._relation_judge_pair_history.get(key)
            if hist:
                filtered_out += 1
                decision = str(hist.get("last_decision") or "unknown")
                last_decision_counts[decision] = last_decision_counts.get(decision, 0) + 1
                if len(samples) < 10:
                    samples.append({
                        "pair_id": f"{key[0]}||{key[1]}",
                        "times_judged": hist.get("times_judged"),
                        "first_round": hist.get("first_round"),
                        "last_round": hist.get("last_round"),
                        "last_decision": decision,
                    })
                continue
            filtered.append(cand)
        stats = {
            "round_index": round_index,
            "input_pairs": input_pairs,
            "input_unique_pairs": len(unique_pairs),
            "previously_judged_filtered_out": filtered_out,
            "filtered_last_decision_counts": last_decision_counts,
            "previously_judged_filtered_sample": samples,
            "remaining_candidates": len(filtered),
        }
        return filtered, stats

    def _summarize_rejudged_relation_pairs(self, relation_candidates: list[PairRelationCandidate], round_index: int) -> dict:
        input_pairs = [self._pair_key(str((c.node_a or {}).get("uid", "")), str((c.node_b or {}).get("uid", ""))) for c in relation_candidates or []]
        input_pairs = [p for p in input_pairs if p[0] and p[1]]
        unique_pairs = set(input_pairs)
        rejudged = [p for p in unique_pairs if p in self._relation_judge_pair_history]
        last_decision_counts: dict[str, int] = {}
        samples = []
        for a_uid, b_uid in rejudged[:10]:
            row = self._relation_judge_pair_history.get((a_uid, b_uid), {})
            decision = str(row.get("last_decision") or "unknown")
            last_decision_counts[decision] = last_decision_counts.get(decision, 0) + 1
            samples.append({
                "pair_id": f"{a_uid}||{b_uid}",
                "times_judged": row.get("times_judged"),
                "first_round": row.get("first_round"),
                "last_round": row.get("last_round"),
                "last_decision": decision,
            })
        for a_uid, b_uid in rejudged[10:]:
            row = self._relation_judge_pair_history.get((a_uid, b_uid), {})
            decision = str(row.get("last_decision") or "unknown")
            last_decision_counts[decision] = last_decision_counts.get(decision, 0) + 1
        return {
            "round_index": round_index,
            "input_pairs": len(input_pairs),
            "input_unique_pairs": len(unique_pairs),
            "rejudged_pair_count": len(rejudged),
            "rejudged_last_decision_counts": last_decision_counts,
            "rejudged_pair_sample": samples,
        }

    def _update_relation_judge_pair_history(self, graph: KnowledgeGraph, relation_judgements: list[dict], round_index: int, fusion_stats: dict | None = None) -> None:
        for item in relation_judgements or []:
            key = self._canonical_pair_key_from_pair_id(graph, str(item.get("pair_id") or ""))
            if key is None or not key[0] or not key[1] or key[0] == key[1]:
                continue
            row = self._relation_judge_pair_history.setdefault(
                key,
                {
                    "pair_id": f"{key[0]}||{key[1]}",
                    "first_round": round_index,
                    "times_judged": 0,
                },
            )
            row["times_judged"] = int(row.get("times_judged", 0)) + 1
            row["last_round"] = round_index
            row["last_decision"] = str(item.get("decision") or "unknown")
            row["last_a_to_b_rel_type"] = item.get("a_to_b_rel_type")
            row["last_b_to_a_rel_type"] = item.get("b_to_a_rel_type")

    def _update_rejected_relation_pairs(self, graph: KnowledgeGraph, relation_judgements: list[dict], round_index: int, conflict_uids: set[str] | None = None) -> dict:
        conflict_uids = conflict_uids or set()
        stats = {
            "input_judgements": len(relation_judgements or []),
            "none_judgements": 0,
            "added_to_rejected": 0,
            "invalid_pair_id": 0,
            "missing_nodes": 0,
            "canonicalized_endpoints": 0,
            "self_after_canonicalization": 0,
            "skipped_conflict_endpoint": 0,
            "rejected_pair_state_size": 0,
        }
        for item in relation_judgements or []:
            if str(item.get("decision") or "") != "none":
                continue
            stats["none_judgements"] += 1
            parsed = self._split_pair_id(str(item.get("pair_id") or ""))
            if parsed is None:
                stats["invalid_pair_id"] += 1
                continue
            raw_a_uid, raw_b_uid = parsed
            a_uid = self._canonicalize_uid(graph, raw_a_uid)
            b_uid = self._canonicalize_uid(graph, raw_b_uid)
            if a_uid != raw_a_uid:
                stats["canonicalized_endpoints"] += 1
            if b_uid != raw_b_uid:
                stats["canonicalized_endpoints"] += 1
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes:
                if raw_a_uid in conflict_uids or raw_b_uid in conflict_uids:
                    stats["skipped_conflict_endpoint"] += 1
                else:
                    stats["missing_nodes"] += 1
                continue
            if a_uid == b_uid:
                stats["self_after_canonicalization"] += 1
                continue
            key = self._pair_key(a_uid, b_uid)
            self._rejected_relation_pairs[key] = {
                "pair_id": f"{key[0]}||{key[1]}",
                "a_uid": key[0],
                "b_uid": key[1],
                "a_sig": self._node_signature(graph, key[0]),
                "b_sig": self._node_signature(graph, key[1]),
                "round_index": int(round_index),
            }
            stats["added_to_rejected"] += 1
        stats["rejected_pair_state_size"] = len(self._rejected_relation_pairs)
        return stats


    def _candidate_pair_key(self, cand: PairRelationCandidate) -> tuple[str, str]:
        node_a = cand.node_a or {}
        node_b = cand.node_b or {}
        return self._pair_key(str(node_a.get("uid", "")), str(node_b.get("uid", "")))

    def _candidate_channels(self, cand: PairRelationCandidate) -> list[str]:
        key = self._candidate_pair_key(cand)
        if not key[0] or not key[1]:
            return ["unknown"]
        debug = getattr(self.llm_client, "_last_global_candidate_debug", None) if self.llm_client is not None else None
        pair_channels = (debug or {}).get("pair_channels", {}) if isinstance(debug, dict) else {}
        channels = pair_channels.get("||".join(key))
        if not channels:
            row = self._relation_missing_judgement_pairs.get(key) or {}
            channels = row.get("last_channels")
        if not channels:
            return ["unknown"]
        if isinstance(channels, str):
            return [channels]
        return [str(c) for c in channels if c]

    @staticmethod
    def _main_channel_from_channels(channels: list[str] | tuple[str, ...] | set[str]) -> str:
        normalized = {str(c) for c in (channels or [])}
        # Treat bridge/near evidence as stronger than sparse fallback when a pair
        # appears in multiple channels.
        for channel in ("bridge", "near", "sparse_global"):
            if channel in normalized:
                return channel
        return sorted(normalized)[0] if normalized else "unknown"

    def _apply_missing_judgement_retries(
        self,
        graph: KnowledgeGraph,
        relation_candidates: list[PairRelationCandidate],
        *,
        round_index: int,
        rejected_pairs: set[tuple[str, str]] | None = None,
    ) -> tuple[list[PairRelationCandidate], dict]:
        stats = {
            "enabled": True,
            "round_index": round_index,
            "state_size_before": len(self._relation_missing_judgement_pairs),
            "retryable_missing": 0,
            "retried_this_round": 0,
            "deferred_retryable": 0,
            "exhausted_filtered_out": 0,
            "stale_removed": 0,
            "already_present_promoted": 0,
            "injected_from_state": 0,
            "remaining_candidates": len(relation_candidates or []),
            "state_size_after": len(self._relation_missing_judgement_pairs),
            "base_candidate_count": len(relation_candidates or []),
            "tail_retry_mode": False,
            "retry_cap": 0,
        }
        if not self._relation_missing_judgement_pairs:
            return relation_candidates, stats

        max_retries = max(0, int(getattr(self.cfg, "relation_missing_judgement_max_retries", 1)))
        retry_fraction = max(0.0, min(1.0, float(getattr(self.cfg, "relation_missing_judgement_retry_budget_fraction", 0.05))))
        candidate_by_key: dict[tuple[str, str], PairRelationCandidate] = {}
        original_order: list[tuple[str, str]] = []
        for cand in relation_candidates or []:
            key = self._candidate_pair_key(cand)
            if not key[0] or not key[1]:
                continue
            if key not in candidate_by_key:
                candidate_by_key[key] = cand
                original_order.append(key)

        base_candidate_count = len(relation_candidates or [])
        tail_retry_max = max(0, int(getattr(self.cfg, "relation_missing_tail_retry_max_pairs", 96)))
        tail_retry_mode = base_candidate_count == 0 and tail_retry_max > 0
        if tail_retry_mode:
            retry_cap = tail_retry_max
        elif retry_fraction > 0:
            retry_cap = max(1, int(round(max(1, base_candidate_count) * retry_fraction)))
        else:
            retry_cap = 0
        stats["base_candidate_count"] = base_candidate_count
        stats["tail_retry_mode"] = tail_retry_mode
        stats["retry_cap"] = retry_cap
        retry_candidates_raw: list[PairRelationCandidate] = []
        retry_keys: set[tuple[str, str]] = set()
        exhausted_keys: set[tuple[str, str]] = set()
        stale_keys: list[tuple[str, str]] = []

        for key, row in list(self._relation_missing_judgement_pairs.items()):
            a_uid, b_uid = key
            a_uid = self._canonicalize_uid(graph, a_uid)
            b_uid = self._canonicalize_uid(graph, b_uid)
            if not a_uid or not b_uid or a_uid not in graph.nodes or b_uid not in graph.nodes or a_uid == b_uid:
                stale_keys.append(key)
                continue
            canon_key = self._pair_key(a_uid, b_uid)
            if canon_key != key:
                row = copy.deepcopy(row)
                row["pair_id"] = f"{canon_key[0]}||{canon_key[1]}"
                self._relation_missing_judgement_pairs[canon_key] = row
                stale_keys.append(key)
                key = canon_key
            if rejected_pairs and key in rejected_pairs:
                stale_keys.append(key)
                continue
            if key in self._relation_judge_pair_history:
                stale_keys.append(key)
                continue
            missing_count = int(row.get("missing_count", 0))
            if missing_count > max_retries:
                exhausted_keys.add(key)
                continue
            stats["retryable_missing"] += 1
            if retry_cap and len(retry_candidates_raw) < retry_cap:
                cand = candidate_by_key.get(key)
                if cand is not None:
                    stats["already_present_promoted"] += 1
                    retry_candidates_raw.append(cand)
                    retry_keys.add(key)
                else:
                    stored = row.get("candidate")
                    if isinstance(stored, PairRelationCandidate):
                        retry_candidates_raw.append(stored)
                        retry_keys.add(key)
                        stats["injected_from_state"] += 1
                    elif isinstance(stored, dict):
                        try:
                            retry_candidates_raw.append(PairRelationCandidate(**stored))
                            retry_keys.add(key)
                            stats["injected_from_state"] += 1
                        except Exception:
                            stale_keys.append(key)
            else:
                stats["deferred_retryable"] += 1

        for key in stale_keys:
            self._relation_missing_judgement_pairs.pop(key, None)
        stats["stale_removed"] = len(set(stale_keys))

        refreshed_retries = self._refresh_relation_candidates_for_graph(
            graph,
            retry_candidates_raw,
            rejected_pairs=rejected_pairs,
        )
        retry_keys = {self._candidate_pair_key(c) for c in refreshed_retries if self._candidate_pair_key(c)[0] and self._candidate_pair_key(c)[1]}
        for key in retry_keys:
            if key in self._relation_missing_judgement_pairs:
                self._relation_missing_judgement_pairs[key]["scheduled_retry_round"] = round_index

        filtered_base: list[PairRelationCandidate] = []
        for cand in relation_candidates or []:
            key = self._candidate_pair_key(cand)
            if key in retry_keys:
                continue
            if key in exhausted_keys:
                stats["exhausted_filtered_out"] += 1
                continue
            filtered_base.append(cand)

        out = refreshed_retries + filtered_base
        stats["retried_this_round"] = len(refreshed_retries)
        stats["remaining_candidates"] = len(out)
        stats["state_size_after"] = len(self._relation_missing_judgement_pairs)
        return out, stats

    def _update_missing_judgement_state(
        self,
        graph: KnowledgeGraph,
        relation_candidates: list[PairRelationCandidate],
        relation_judgements: list[dict],
        relation_output_stats: dict,
        *,
        round_index: int,
    ) -> dict:
        stats = {
            "round_index": round_index,
            "new_missing": 0,
            "resolved_missing": 0,
            "retryable_missing": 0,
            "exhausted_missing": 0,
            "state_size_before": len(self._relation_missing_judgement_pairs),
            "state_size_after": len(self._relation_missing_judgement_pairs),
            "invalid_missing_pair_id": 0,
            "missing_pair_ids_recorded": 0,
        }
        candidate_by_key: dict[tuple[str, str], PairRelationCandidate] = {}
        for cand in relation_candidates or []:
            key = self._candidate_pair_key(cand)
            if key[0] and key[1]:
                candidate_by_key[key] = cand

        judged_keys: set[tuple[str, str]] = set()
        for item in relation_judgements or []:
            key = self._canonical_pair_key_from_pair_id(graph, str(item.get("pair_id") or ""))
            if key is not None and key[0] and key[1]:
                judged_keys.add(key)

        for key in list(self._relation_missing_judgement_pairs.keys()):
            if key in judged_keys or key in self._relation_judge_pair_history:
                self._relation_missing_judgement_pairs.pop(key, None)
                stats["resolved_missing"] += 1

        missing_pair_ids = relation_output_stats.get("missing_pair_ids") if isinstance(relation_output_stats, dict) else []
        if not isinstance(missing_pair_ids, list):
            missing_pair_ids = []
        max_retries = max(0, int(getattr(self.cfg, "relation_missing_judgement_max_retries", 1)))
        for pair_id in missing_pair_ids:
            key = self._canonical_pair_key_from_pair_id(graph, str(pair_id))
            if key is None or not key[0] or not key[1] or key[0] == key[1]:
                stats["invalid_missing_pair_id"] += 1
                continue
            if key in judged_keys or key in self._relation_judge_pair_history:
                continue
            cand = candidate_by_key.get(key)
            channels = self._candidate_channels(cand) if cand is not None else ["unknown"]
            row = self._relation_missing_judgement_pairs.setdefault(
                key,
                {
                    "pair_id": f"{key[0]}||{key[1]}",
                    "first_missing_round": round_index,
                    "missing_count": 0,
                },
            )
            row["last_missing_round"] = round_index
            row["missing_count"] = int(row.get("missing_count", 0)) + 1
            row["last_pair_id"] = str(pair_id)
            row["last_channels"] = channels
            if cand is not None:
                row["candidate"] = copy.deepcopy(cand)
            stats["new_missing"] += 1
            stats["missing_pair_ids_recorded"] += 1

        for row in self._relation_missing_judgement_pairs.values():
            if int(row.get("missing_count", 0)) > max_retries:
                stats["exhausted_missing"] += 1
            else:
                stats["retryable_missing"] += 1
        stats["state_size_after"] = len(self._relation_missing_judgement_pairs)
        return stats

    def _apply_adaptive_channel_allocator(
        self,
        relation_candidates: list[PairRelationCandidate],
        *,
        round_index: int,
    ) -> tuple[list[PairRelationCandidate], dict]:
        stats = {
            "enabled": bool(getattr(self.cfg, "enable_adaptive_channel_allocator", True)),
            "round_index": round_index,
            "applied": False,
            "reason": "",
            "input_count": len(relation_candidates or []),
            "output_count": len(relation_candidates or []),
            "before_counts": {},
            "after_counts": {},
            "weights": dict(self._channel_allocator_weights),
            "budget_fraction": {},
            "quota": {},
            "delayed_by_channel": {},
            "unfilled_budget": 0,
        }
        if not stats["enabled"]:
            stats["reason"] = "disabled"
            return relation_candidates, stats
        apply_from = max(1, int(getattr(self.cfg, "channel_allocator_apply_from_round", 2)))
        if round_index < apply_from or not self._channel_allocator_weights:
            stats["reason"] = "no_prior_channel_yield"
            return relation_candidates, stats

        groups: dict[str, list[PairRelationCandidate]] = defaultdict(list)
        protected: list[PairRelationCandidate] = []
        protected_keys = {
            key for key, row in self._relation_missing_judgement_pairs.items()
            if int(row.get("scheduled_retry_round", 0)) == round_index
        }
        for cand in relation_candidates or []:
            key = self._candidate_pair_key(cand)
            if key in protected_keys:
                protected.append(cand)
                continue
            channel = self._main_channel_from_channels(self._candidate_channels(cand))
            groups[channel].append(cand)

        channels = sorted(set(groups) | set(self._channel_allocator_weights))
        if not channels:
            stats["reason"] = "no_channels"
            return relation_candidates, stats
        for ch, items in groups.items():
            stats["before_counts"][ch] = len(items)
        stats["before_counts"]["__protected_missing_retry__"] = len(protected)

        weights = {ch: max(1e-6, float(self._channel_allocator_weights.get(ch, 1.0))) for ch in channels}
        total_weight = sum(weights.values()) or 1.0
        remaining_budget = max(0, len(relation_candidates or []) - len(protected))
        fractions = {ch: weights[ch] / total_weight for ch in channels}
        raw_quotas = {ch: fractions[ch] * remaining_budget for ch in channels}
        quotas = {ch: int(math.floor(raw_quotas[ch])) for ch in channels}
        remainder = remaining_budget - sum(quotas.values())
        for ch in sorted(channels, key=lambda c: (raw_quotas[c] - quotas[c]), reverse=True)[:remainder]:
            quotas[ch] += 1

        selected: list[PairRelationCandidate] = list(protected)
        delayed_by_channel: dict[str, int] = {}
        for ch in channels:
            items = groups.get(ch, [])
            take = min(len(items), quotas.get(ch, 0))
            selected.extend(items[:take])
            if len(items) > take:
                delayed_by_channel[ch] = len(items) - take
        stats["after_counts"] = {ch: 0 for ch in channels}
        stats["after_counts"]["__protected_missing_retry__"] = len(protected)
        for cand in selected[len(protected):]:
            ch = self._main_channel_from_channels(self._candidate_channels(cand))
            stats["after_counts"][ch] = stats["after_counts"].get(ch, 0) + 1
        stats["weights"] = weights
        stats["budget_fraction"] = fractions
        stats["quota"] = quotas
        stats["delayed_by_channel"] = delayed_by_channel
        stats["unfilled_budget"] = max(0, len(relation_candidates or []) - len(selected))
        stats["output_count"] = len(selected)
        stats["applied"] = True
        return selected, stats

    def _update_adaptive_channel_allocator(self, round_yield: dict, *, round_index: int) -> dict:
        stats = {
            "enabled": bool(getattr(self.cfg, "enable_adaptive_channel_allocator", True)),
            "round_index": round_index,
            "updated": False,
            "channel_rewards": {},
            "global_reward": 0.0,
            "weights_before": dict(self._channel_allocator_weights),
            "weights_after": dict(self._channel_allocator_weights),
            "eta": 0.0,
            "total_judged": 0,
            "min_update_judgements": int(getattr(self.cfg, "channel_allocator_min_update_judgements", 100)),
            "skipped_reason": "",
        }
        if not stats["enabled"] or not isinstance(round_yield, dict):
            return stats
        by_channel = round_yield.get("by_channel") or {}
        if not isinstance(by_channel, dict) or not by_channel:
            return stats
        alpha = max(0.0, float(getattr(self.cfg, "channel_allocator_reward_smoothing", 1.0)))
        total_judged = 0.0
        total_accepted = 0.0
        rewards: dict[str, float] = {}
        for ch, row in by_channel.items():
            if not isinstance(row, dict):
                continue
            judged = float(row.get("judged", 0) or 0)
            accepted = float(row.get("accepted", 0) or 0)
            if judged <= 0:
                continue
            total_judged += judged
            total_accepted += accepted
            rewards[str(ch)] = (accepted + alpha) / max(1e-9, judged + 2 * alpha)
        if not rewards or total_judged <= 0:
            return stats
        stats["total_judged"] = int(total_judged)
        min_update = max(0, int(getattr(self.cfg, "channel_allocator_min_update_judgements", 100)))
        stats["min_update_judgements"] = min_update
        if min_update and total_judged < min_update:
            stats["skipped_reason"] = "too_few_judgements"
            stats["channel_rewards"] = rewards
            return stats
        global_reward = (total_accepted + alpha) / max(1e-9, total_judged + 2 * alpha)
        eta = float(getattr(self.cfg, "channel_allocator_learning_rate", 0.0) or 0.0)
        if eta <= 0:
            eta = 1.0 / math.sqrt(max(1.0, float(round_index)))
        before = {ch: max(1e-6, float(self._channel_allocator_weights.get(ch, 1.0))) for ch in rewards}
        after = dict(self._channel_allocator_weights)
        for ch, reward in rewards.items():
            rel_gain = (reward - global_reward) / max(global_reward, 1e-9)
            after[ch] = max(1e-6, min(1e6, float(before.get(ch, 1.0)) * math.exp(eta * rel_gain)))
        self._channel_allocator_weights = after
        history_row = {
            "round_index": round_index,
            "rewards": rewards,
            "global_reward": global_reward,
            "weights_before": before,
            "weights_after": after,
            "eta": eta,
        }
        self._channel_yield_history.append(history_row)
        stats.update({
            "updated": True,
            "channel_rewards": rewards,
            "global_reward": global_reward,
            "weights_before": before,
            "weights_after": after,
            "eta": eta,
        })
        return stats

    def _is_better_stop_snapshot(self, new_meta: dict, old_meta: dict) -> bool:
        new_pass = bool(new_meta.get("pass_stop_gate"))
        old_pass = bool(old_meta.get("pass_stop_gate"))
        if new_pass != old_pass:
            return new_pass and not old_pass
        new_upper = new_meta.get("gate_upper_bound")
        old_upper = old_meta.get("gate_upper_bound")
        if new_upper is None:
            new_upper = 1.0
        if old_upper is None:
            old_upper = 1.0
        if abs(new_upper - old_upper) > 1e-9:
            return new_upper < old_upper
        return int(new_meta.get("relation_candidates", 10**9)) < int(old_meta.get("relation_candidates", 10**9))

    def _write_global_judge_trajectory(self, trajectory: list[dict], best_snapshot_meta: dict | None) -> None:
        run_dir = _make_run_dir(Path(self.cfg.output_dir))
        out_dir = run_dir / "audit_reports"
        out_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "scope": "global_judge_trajectory",
            "rounds": trajectory,
            "best_snapshot": best_snapshot_meta,
        }
        (out_dir / "global_judge_trajectory.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def _make_section_stage_logger(self, context: object, agent_name: str):
        if not (self.cfg.show_progress and self.cfg.section_segment_log_progress):
            return None
        section_name = str(getattr(context, "section_name", "unknown") or "unknown")
        if len(section_name) > 90:
            section_name = section_name[:87] + "..."

        def _log(event: str, payload: dict) -> None:
            seg_i = payload.get("segment_index")
            seg_n = payload.get("segment_count")
            if event == "segment_plan":
                if int(payload.get("segment_count", 1)) > 1:
                    print(f"[SECTION][{agent_name}] {section_name} -> split into {payload.get('segment_count')} segments (chars={payload.get('text_length')})", flush=True)
            elif event == "section_parallel_start":
                print(f"[SECTION][{agent_name}] {section_name} -> segment parallel start ({payload.get('segment_count')} segments, workers={payload.get('workers')})", flush=True)
            elif event == "segment_start":
                print(f"[SECTION][{agent_name}] {section_name} -> segment {seg_i}/{seg_n} start", flush=True)
            elif event == "segment_done":
                print(f"[SECTION][{agent_name}] {section_name} -> segment {seg_i}/{seg_n} done (nodes={payload.get('nodes', 0)}, rels={payload.get('relations', 0)})", flush=True)
            elif event == "segment_error":
                print(f"[SECTION][{agent_name}] {section_name} -> segment {seg_i}/{seg_n} error: {payload.get('error')}", flush=True)
            elif event == "segment_merge_start":
                print(f"[SECTION][{agent_name}] {section_name} -> segment reconcile start", flush=True)
            elif event == "segment_merge_done":
                print(f"[SECTION][{agent_name}] {section_name} -> segment reconcile done (nodes={payload.get('nodes', 0)}, rels={payload.get('relations', 0)}, failed_segments={payload.get('failed_segments', 0)})", flush=True)

        return _log

    def _build_parallel(self, contexts: list[tuple[SimpleDocument, object]], graph: KnowledgeGraph) -> None:
        max_workers = min(self.cfg.max_workers, len(contexts))
        print(f"[BUILD] Parallel extraction enabled, max_workers={max_workers}")
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [executor.submit(self._extract_or_load_context, doc, context) for doc, context in contexts]
            with create_progress(len(futures), desc="KG Extract", enabled=self.cfg.show_progress) as progress:
                for future in as_completed(futures):
                    try:
                        result = future.result()
                        graph.merge_graph(result.subgraph)
                        self.last_errors.extend(result.errors)
                    except Exception as exc:
                        self.last_errors.append(f"[ParallelWorker] {exc}")
                    finally:
                        progress.update(1)

    def _build_sequential(self, contexts: list[tuple[SimpleDocument, object]], graph: KnowledgeGraph) -> None:
        print("[BUILD] Sequential extraction mode")
        with create_progress(len(contexts), desc="KG Extract", enabled=self.cfg.show_progress) as progress:
            for doc, context in contexts:
                try:
                    result = self._extract_or_load_context(doc, context)
                    graph.merge_graph(result.subgraph)
                    self.last_errors.extend(result.errors)
                except Exception as exc:
                    self.last_errors.append(f"[SequentialWorker] {exc}")
                finally:
                    progress.update(1)

    @staticmethod
    def _is_empty_graph(graph: KnowledgeGraph) -> bool:
        return not graph.nodes and not graph.relations

    def _new_subgraph(self) -> KnowledgeGraph:
        return KnowledgeGraph(graph_namespace=self.cfg.graph_namespace, graph_build_id=self.cfg.graph_build_id)

    def _content_graph_is_weak(self, graph: KnowledgeGraph) -> bool:
        rich_kinds = {"Problem", "Solution", "Recommendation", "WorkflowStep", "UseCase", "Warning", "Program", "Module", "EnvironmentVariable", "FileType"}
        present = {n.kind for n in graph.nodes.values()}
        non_structure = [n for n in graph.nodes.values() if n.kind not in {"Manual", "Chapter", "Section", "Chunk"}]
        return len(rich_kinds & present) < 2 or len(non_structure) < 4

    def _should_run_content_rescue(self, errors: list[str], graph: KnowledgeGraph, selected_agents: tuple[str, ...], context: object | None = None) -> bool:
        if "content" not in selected_agents or not self.cfg.enable_rule_fallback or self.cfg.llm_only:
            return False
        profile = getattr(context, "section_profile", {}) if context is not None else {}
        cue_counts = (profile or {}).get("cue_counts") or {}
        adaptive = (profile or {}).get("adaptive") or {}
        if self._content_graph_is_weak(graph) and (cue_counts.get("content", 0) + cue_counts.get("workflow", 0) >= 2 or adaptive.get("content_priority") == "high"):
            return True
        return any("local semantic relation density looks low" in e or "content recall may be low" in e for e in errors)

    def _extract_or_load_context(self, doc: SimpleDocument, context: object) -> ExtractionResult:
        section_label = str(getattr(context, "section_name", "unknown") or "unknown")
        section_uid = str(getattr(context, "section_uid", "") or "")
        t0 = time.perf_counter()
        cache_t0 = time.perf_counter()
        cached = self.cache.try_load_local(doc, context)
        cache_sec = time.perf_counter() - cache_t0
        if cached is not None:
            subgraph, errors = cached
            result = ExtractionResult(
                subgraph=subgraph,
                errors=list(errors),
                diagnostics={"cache_hit": True, "cache_lookup_sec": round(cache_sec, 4)},
            )
            self._log_run_event("local_section_done", {
                "section_uid": section_uid,
                "section_name": section_label,
                "cache_hit": True,
                "sec": round(time.perf_counter() - t0, 4),
                "cache_lookup_sec": round(cache_sec, 4),
                "nodes": len(subgraph.nodes),
                "relations": len(subgraph.relations),
                "errors": len(errors),
            })
            return result
        result = self._extract_single_context(doc, context)
        save_t0 = time.perf_counter()
        self.cache.save_local(doc, context, result.subgraph, result.errors)
        save_sec = time.perf_counter() - save_t0
        diag = dict(result.diagnostics or {})
        diag.update({"cache_hit": False, "cache_lookup_sec": round(cache_sec, 4), "cache_save_sec": round(save_sec, 4)})
        result.diagnostics = diag
        self._log_run_event("local_section_done", {
            "section_uid": section_uid,
            "section_name": section_label,
            "cache_hit": False,
            "sec": round(time.perf_counter() - t0, 4),
            "cache_lookup_sec": round(cache_sec, 4),
            "cache_save_sec": round(save_sec, 4),
            "nodes": len(result.subgraph.nodes),
            "relations": len(result.subgraph.relations),
            "errors": len(result.errors),
            "diagnostics": diag,
        })
        return result

    def _extract_single_context(self, doc: SimpleDocument, context: object) -> ExtractionResult:
        errors: list[str] = []
        diagnostics: dict = {"agents": {}}
        route_t0 = time.perf_counter()
        route_result = self.router.route(doc, context)
        diagnostics["route_sec"] = round(time.perf_counter() - route_t0, 4)
        selected_agents = self._augment_selected_agents(tuple(route_result.selected_agents) or ("content",), context)
        diagnostics["selected_agents"] = list(selected_agents)
        partial_graphs: list[KnowledgeGraph] = []

        for agent_name in selected_agents:
            agent_diag = diagnostics["agents"].setdefault(agent_name, {})
            llm_graph = self._new_subgraph()
            llm_failed = False

            if self.cfg.use_llm and agent_name in self.llm_agents:
                llm_t0 = time.perf_counter()
                try:
                    llm_graph = self.llm_agents[agent_name].extract_to_graph(
                        doc,
                        context,
                        progress_hook=self._make_section_stage_logger(context, agent_name),
                    )
                    agent_diag["llm_sec"] = round(time.perf_counter() - llm_t0, 4)
                    agent_diag["llm_nodes"] = len(llm_graph.nodes)
                    agent_diag["llm_relations"] = len(llm_graph.relations)
                    if not self._is_empty_graph(llm_graph):
                        partial_graphs.append(llm_graph)
                except Exception as exc:
                    agent_diag["llm_sec"] = round(time.perf_counter() - llm_t0, 4)
                    llm_failed = True
                    errors.append(f"[LLM:{agent_name}] section='{getattr(context, 'section_name', 'unknown')}' error={exc}")

            should_fallback = (
                agent_name in self.rule_fallback_extractors
                and self.cfg.enable_rule_fallback
                and not self.cfg.llm_only
                and (agent_name == "content" or not self.cfg.use_llm or llm_failed or self._is_empty_graph(llm_graph))
            )
            agent_diag["rule_fallback"] = bool(should_fallback)
            if should_fallback:
                fallback_graph = self._new_subgraph()
                rule_t0 = time.perf_counter()
                try:
                    self.rule_fallback_extractors[agent_name].extract(doc, context, fallback_graph)
                    agent_diag["rule_sec"] = round(time.perf_counter() - rule_t0, 4)
                    agent_diag["rule_nodes"] = len(fallback_graph.nodes)
                    agent_diag["rule_relations"] = len(fallback_graph.relations)
                    if not self._is_empty_graph(fallback_graph):
                        partial_graphs.append(fallback_graph)
                except Exception as exc:
                    agent_diag["rule_sec"] = round(time.perf_counter() - rule_t0, 4)
                    errors.append(f"[RULE:{agent_name}] section='{getattr(context, 'section_name', 'unknown')}' error={exc}")

        fusion_t0 = time.perf_counter()
        merged_subgraph = self.fusion.merge(partial_graphs, context=context)
        diagnostics["fusion_sec"] = round(time.perf_counter() - fusion_t0, 4)

        if self.cfg.enable_validator:
            if self.cfg.show_progress and self.cfg.section_segment_log_progress:
                print(f"[SECTION][validator] {getattr(context, 'section_name', 'unknown')} -> validate start", flush=True)
            validator_t0 = time.perf_counter()
            validation = self.validator.validate(doc, context, merged_subgraph, selected_agents)
            diagnostics["validator_sec"] = round(time.perf_counter() - validator_t0, 4)
            errors.extend(validation.warnings)
            if self.cfg.show_progress and self.cfg.section_segment_log_progress:
                print(f"[SECTION][validator] {getattr(context, 'section_name', 'unknown')} -> validate done (warnings={len(validation.warnings)})", flush=True)

        if self._should_run_content_rescue(errors, merged_subgraph, selected_agents, context=context):
            rescue_graph = self._new_subgraph()
            try:
                if self.cfg.show_progress and self.cfg.section_segment_log_progress:
                    print(f"[SECTION][content_rescue] {getattr(context, 'section_name', 'unknown')} -> rescue start", flush=True)
                rescue_rule_t0 = time.perf_counter()
                self.rule_fallback_extractors["content"].extract(doc, context, rescue_graph)
                diagnostics["content_rescue_rule_sec"] = round(time.perf_counter() - rescue_rule_t0, 4)
                rescue_fusion_t0 = time.perf_counter()
                merged_subgraph = self.fusion.merge([merged_subgraph, rescue_graph], context=context)
                diagnostics["content_rescue_fusion_sec"] = round(time.perf_counter() - rescue_fusion_t0, 4)
                if self.cfg.enable_validator:
                    validator_t0 = time.perf_counter()
                    validation = self.validator.validate(doc, context, merged_subgraph, selected_agents)
                    diagnostics["content_rescue_validator_sec"] = round(time.perf_counter() - validator_t0, 4)
                    errors.extend([w for w in validation.warnings if w not in errors])
                if self.cfg.show_progress and self.cfg.section_segment_log_progress:
                    print(f"[SECTION][content_rescue] {getattr(context, 'section_name', 'unknown')} -> rescue done", flush=True)
            except Exception as exc:
                errors.append(f"[RULE:content_rescue] section='{getattr(context, 'section_name', 'unknown')}' error={exc}")

        diagnostics["final_nodes"] = len(merged_subgraph.nodes)
        diagnostics["final_relations"] = len(merged_subgraph.relations)
        return ExtractionResult(subgraph=merged_subgraph, errors=errors, diagnostics=diagnostics)

    def _link_sections_by_shared_entities(self, graph: KnowledgeGraph) -> None:
        section_to_entities: dict[str, set[str]] = defaultdict(set)

        for rel in graph.relations.values():
            if rel.rel_type in {
                "MENTIONS_CONCEPT",
                "DOCUMENTS",
                "HAS_PATTERN",
                "HAS_EXAMPLE",
                "SUPPORTED_ON",
                "WARNS_ABOUT",
                "RECOMMENDS",
                "SOLVED_BY",
                "CAUSES",
                "DEPENDS_ON",
                "REQUIRES_ENV",
                "PART_OF_WORKFLOW",
            }:
                section_to_entities[rel.start_uid].add(rel.end_uid)

        section_ids = [uid for uid, node in graph.nodes.items() if node.kind == "Section"]

        for i, left in enumerate(section_ids):
            for right in section_ids[i + 1:]:
                a = section_to_entities.get(left, set())
                b = section_to_entities.get(right, set())
                if not a or not b:
                    continue

                overlap = a & b
                if len(overlap) < 2:
                    continue

                rel_type = self._section_overlap_relation(graph, left, right, overlap)

                graph.add_relation(
                    GraphRelation(
                        start_uid=left,
                        end_uid=right,
                        rel_type=rel_type,
                        properties={"shared_entity_count": len(overlap)},
                    )
                )

    def _section_overlap_relation(
        self,
        graph: KnowledgeGraph,
        left_uid: str,
        right_uid: str,
        overlap: set[str],
    ) -> str:
        kinds = {graph.nodes[uid].kind for uid in overlap if uid in graph.nodes}

        if kinds & {"Problem", "Solution", "Warning"}:
            return "SHARES_TROUBLESHOOTING_CONTEXT"
        if kinds & {"SyntaxCommand", "SyntaxBlock", "SyntaxOption", "SyntaxParameter", "SyntaxPattern"}:
            return "SHARES_SYNTAX_CONTEXT"
        if kinds & {"ExampleTemplate", "TemplateVariable", "UseCase"}:
            return "SHARES_TEMPLATE_CONTEXT"
        if kinds & {"Platform", "EnvironmentVariable", "FileType", "Program"}:
            return "SHARES_RUNTIME_CONTEXT"
        return "SHARES_TOPIC"

    def _link_examples_to_sections(self, graph: KnowledgeGraph) -> None:
        example_to_commands: dict[str, set[str]] = defaultdict(set)
        section_to_commands: dict[str, set[str]] = defaultdict(set)
        for rel in graph.relations.values():
            if rel.rel_type == "USES_COMMAND":
                example_to_commands[rel.start_uid].add(rel.end_uid)
            elif rel.rel_type == "DOCUMENTS":
                if graph.nodes.get(rel.start_uid) and graph.nodes[rel.start_uid].kind == "Section":
                    section_to_commands[rel.start_uid].add(rel.end_uid)

        example_ids = [uid for uid, node in graph.nodes.items() if node.kind == "ExampleTemplate"]
        section_ids = [uid for uid, node in graph.nodes.items() if node.kind == "Section"]

        for example_uid in example_ids:
            commands = example_to_commands.get(example_uid, set())
            if not commands:
                continue
            for section_uid in section_ids:
                if commands & section_to_commands.get(section_uid, set()):
                    graph.add_relation(
                        GraphRelation(
                            start_uid=example_uid,
                            end_uid=section_uid,
                            rel_type="ILLUSTRATES",
                        )
                    )
