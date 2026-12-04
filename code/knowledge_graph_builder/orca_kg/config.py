from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path


# ----------------------------------------------------------------------------
# Small parsing helpers
# ----------------------------------------------------------------------------

def _as_bool(value: str | None, default: bool = False) -> bool:
    """Parse env-style booleans.

    Accepted truthy values:
    1 / true / yes / y / on
    """
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _split_csv(value: str | None) -> tuple[str, ...]:
    """Parse a comma-separated env var into a tuple of non-empty tokens."""
    if not value:
        return ()
    return tuple(item.strip() for item in value.split(",") if item.strip())


@dataclass
class DemoConfig:
    # ---------------------------------------------------------------------
    # I/O and graph identity
    # ---------------------------------------------------------------------
    # Root directory containing the parsed ORCA markdown sections.
    root_directory: str = "../data/knowledge_graph/manual_sections.zip"
    # Output directory for snapshots, logs, reports, and analysis artifacts.
    output_dir: str = "outputs"

    # Neo4j connection parameters.
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "neo4j"
    neo4j_database: str = "chemcompute"
    enable_neo4j: bool = False

    # Limit how many section documents are loaded. 0 means no limit.
    limit_docs: int = 0

    # Graph identity used to keep this KG separate from other graphs.
    graph_namespace: str = "orca_manual"
    graph_build_id: str = ""

    # ---------------------------------------------------------------------
    # LLM extraction settings
    # ---------------------------------------------------------------------
    # Master switch for LLM-based extraction.
    use_llm: bool = False
    # If True, skip rule-based fallback and rely only on LLM extraction.
    llm_only: bool = False
    llm_provider: str = "openai"
    llm_model: str = "gpt-5.4-mini"
    openai_api_key: str = ""
    # Maximum characters from a section passed into the prompt context.
    llm_max_chars: int = 8000

    # ---------------------------------------------------------------------
    # Parallel build / runtime UX
    # ---------------------------------------------------------------------
    enable_parallel: bool = True
    max_workers: int = 8
    show_progress: bool = True

    # ---------------------------------------------------------------------
    # Long-section local extraction controls
    # ---------------------------------------------------------------------
    # Allow one long section to be split into multiple overlapping segments and extracted in parallel.
    enable_section_segment_parallel: bool = True
    # Only enable intra-section parallelism when the section is split into at least this many segments.
    section_segment_parallel_min_segments: int = 2
    # Max inner workers used inside one long section.
    section_segment_max_workers: int = 2
    # Preferred segment size used by local LLM extractors before overlap.
    section_segment_target_chars: int = 6800
    # Character overlap between neighboring long-section segments.
    section_segment_overlap_chars: int = 800
    # Print fine-grained per-section progress for segmented extraction.
    section_segment_log_progress: bool = True

    # ---------------------------------------------------------------------
    # Section profiling / block-aware extraction
    # ---------------------------------------------------------------------
    enable_block_aware_profile: bool = True
    enable_profile_guided_global_budget: bool = True

    # ---------------------------------------------------------------------
    # Cache / resume controls
    # ---------------------------------------------------------------------
    enable_cache_resume: bool = True
    cache_dir: str = ""
    cache_tag: str = "default"
    # fresh | resume | resume_strict
    cache_mode: str = "resume"
    reuse_pre_global_snapshot: bool = True
    save_pre_global_snapshot: bool = True
    rerun_sections: tuple[str, ...] = field(default_factory=tuple)

    # ---------------------------------------------------------------------
    # Local extraction pipeline switches
    # ---------------------------------------------------------------------
    # Router decides which specialist agents should process a section.
    enable_router: bool = True
    # Enable local/global validator passes.
    enable_validator: bool = True
    # Allow rule-based extractors to fill gaps when LLM output is empty/weak.
    enable_rule_fallback: bool = True
    # Force a fixed subset of agents, e.g. ("content", "syntax"). Empty = auto.
    force_agents: tuple[str, ...] = field(default_factory=tuple)
    # Directory containing all prompt markdown files.
    prompt_dir: str = ""
    # Prompt profile used to apply software-specific overrides on top of generic prompts.
    prompt_profile: str = "orca"
    # Human-readable software name included in prompt payload and prompt context.
    software_name: str = "ORCA"


    # ---------------------------------------------------------------------
    # Incremental run monitor logs
    # ---------------------------------------------------------------------
    # Write JSONL events during long global judge runs so progress can be
    # inspected before a full round finishes. Logs are written under
    # _make_run_dir(output_dir), e.g. outputs/run_logs/<timestamp>/.
    enable_run_monitor_log: bool = True
    run_monitor_log_filename: str = "global_judge_monitor.jsonl"
    run_monitor_latest_filename: str = "global_judge_monitor.latest.json"
    # If True, write one JSONL event for each completed LLM judge batch.
    run_monitor_batch_events: bool = True

    # ---------------------------------------------------------------------
    # Global graph processing switches
    # ---------------------------------------------------------------------
    enable_global_processing: bool = True
    enable_global_fusion: bool = True
    enable_global_validator: bool = True
    enable_global_judge: bool = True
    # The graph is already anchor-repaired after local/pre-global build and after
    # global fusion mutations. Re-running anchor repair at every global screening
    # entry is expensive on large graphs, so keep it off by default.
    enable_global_screening_anchor_repair: bool = False
    # Print fine-grained timings for the preparation work between loading the
    # pre-global snapshot and entering the first global judge round.
    enable_global_prep_timing: bool = True
    # Pre-global snapshots are saved after anchor repair; rerunning the same
    # full-graph repair before global judge is usually redundant and can be slow.
    enable_post_cache_anchor_repair: bool = False
    # Global fusion can call anchor repair after deterministic merges. Keep this
    # optional because the repair is a full-graph pass and most cached snapshots
    # already contain bidirectional anchors.
    enable_global_fusion_anchor_repair: bool = False

    # ---------------------------------------------------------------------
    # Global judge scheduling
    # ---------------------------------------------------------------------
    # Conflict batch size: how many conflict items are sent to the judge in one LLM call.
    global_judge_batch_size: int = 10
    # If > 0, force an exact maximum number of global judge rounds.
    # If == 0, use adaptive stopping logic instead.
    global_judge_max_rounds: int = 0
    # Optional cap on how many conflict batches are processed per round. 0 = unlimited.
    global_judge_max_batches_per_round: int = 0
    # Even with adaptive stopping, run at least this many rounds before stopping.
    global_judge_min_rounds: int = 2
    # Stop after this many rounds with too little progress.
    global_judge_stall_patience: int = 2
    # "Too little progress" threshold: if pending work shrinks by less than this ratio,
    # the round counts as a stall.
    global_judge_min_progress_ratio: float = 0.03
    # Hard safety cap for adaptive judge mode.
    global_judge_hard_cap: int = 12

    # ---------------------------------------------------------------------
    # Embedding / similarity candidate generation
    # ---------------------------------------------------------------------
    embedding_model: str = "text-embedding-3-large"
    # 0 means let the provider use the model default dimension.
    embedding_dimensions: int = 0
    # Current strategy for threshold calibration.
    embedding_calibration_mode: str = "proxy_sweep"
    # Calibration budgets. 0 means "choose automatically from graph size".
    embedding_calibration_max_positive_pairs: int = 0
    embedding_calibration_max_negative_pairs: int = 0
    save_calibration_reports: bool = True
    # Local candidate calibration reports are numerous (one per section). Keep
    # global reports by default, but skip local report files unless explicitly needed.
    save_local_calibration_reports: bool = False
    # Compact JSON payloads reduce local LLM request size and serialization overhead.
    compact_llm_json_payload: bool = True
    # Embedding runtime diagnostics / batching. These do not change semantics;
    # they only make global embedding warmup easier to profile and steadier.
    embedding_batch_size: int = 128
    embedding_batch_max_chars: int = 0
    embedding_diagnostics_max_batches: int = 12
    # Persistent embedding cache. Safe for global warmup reuse because the key includes
    # model, dimensions, and the exact embedding text hash.
    enable_embedding_disk_cache: bool = True
    embedding_disk_cache_path: str = ""
    embedding_disk_cache_flush_every: int = 256

    # ---------------------------------------------------------------------
    # Local relation judge controls
    # ---------------------------------------------------------------------
    # Number of pair candidates judged together in one local LLM request.
    local_relation_batch_size: int = 8
    # Final hard cap of local relation candidates kept for a section.
    # This directly affects recall of local cross-node relations.
    # Final hard cap of local relation candidates kept for a section.
    # If <= 0, use adaptive budgeting derived from section size and lexical candidate volume.
    local_relation_max_pairs: int = 0
    # Per-node top-k after similarity ranking in local candidate selection.
    # 0 means do not enforce per-node top-k.
    # Per-node top-k after similarity ranking in local candidate selection.
    # 0 means do not enforce per-node top-k.
    local_relation_topk_per_node: int = 2
    # Budget before expensive embedding scoring. This is lexical-prefilter budget,
    # not final judged pair count.
    # Lexical-prefilter budget before expensive embedding scoring.
    # If <= 0, derive adaptively from section size and lexical candidate volume.
    local_relation_candidate_budget: int = 0

    # ---------------------------------------------------------------------
    # Global relation judge controls
    # ---------------------------------------------------------------------
    global_relation_batch_size: int = 12
    # Per-node top-k after similarity ranking in global candidate selection.
    # Per-node top-k after similarity ranking in global candidate selection.
    # 0 means do not enforce per-node top-k.
    global_relation_topk_per_node: int = 3
    # Final hard cap of global relation candidates sent into one judge round.
    # This is why logs often show relation_candidates=300 when the raw pool is larger.
    # Final hard cap of global relation candidates sent into one judge round.
    # If <= 0, derive adaptively from graph size and lexical candidate volume.
    global_relation_max_pairs_per_round: int = 0
    # Lexical-prefilter budget before embedding scoring in the global phase.
    # Lexical-prefilter budget before embedding scoring in the global phase.
    # If <= 0, derive adaptively from graph size and lexical candidate volume.
    global_relation_candidate_budget: int = 0
    # Multiplier used when deriving a prefilter budget from final pair budget.
    relation_prefilter_multiplier: int = 4

    # Multi-channel global candidate compression.
    # If True, global candidate generation uses local/near/bridge/sparse-global channels
    # instead of a single large global lexical pool.
    enable_channelized_global_candidates: bool = True
    # Max section-distance (within the same chapter) used by the near channel.
    global_near_section_window: int = 2
    # Per-channel per-node shortlist sizes.
    # local=0 keeps same-section work in the local judge only.
    global_channel_local_topk: int = 0
    global_channel_near_topk: int = 4
    global_channel_bridge_topk: int = 2
    global_channel_sparse_topk: int = 1
    # Expansion factor before mutual filtering / dedup.
    global_channel_expansion_factor: int = 3
    # Mutual-neighbor requirements by channel.
    global_channel_near_require_mutual: bool = True
    global_channel_local_require_mutual: bool = True
    global_sparse_require_topic_overlap: bool = True
    # Conservative adaptive shortlist compression for larger manuals.
    enable_adaptive_global_shortlist: bool = True
    global_bridge_max_token_df_ratio: float = 0.08
    global_bridge_max_token_df_count: int = 400
    global_sparse_source_percentile: float = 0.65
    global_near_topk_extra_cap: int = 1
    global_bridge_topk_extra_cap: int = 2
    global_sparse_topk_extra_cap: int = 2
    # Conservative shortlist and similarity retrieval controls.
    global_near_max_sections: int = 6
    global_bridge_tokens_per_node: int = 8
    enable_blockwise_global_similarity: bool = True
    enable_global_similarity_static_cache: bool = True
    global_similarity_block_cols: int = 1024
    global_similarity_retrieval_keep_factor: int = 3
    global_similarity_min_keep: int = 8

    # ---------------------------------------------------------------------
    # Global candidate scheduler / frontier controls
    # ---------------------------------------------------------------------
    # legacy_topk keeps the older hard per-node cap as a fallback.
    # adaptive_frontier removes the hard top-k main path and schedules from a
    # cached frontier using label-agnostic evidence/local/coverage signals.
    global_candidate_scheduler: str = "adaptive_frontier"
    enable_similarity_frontier_cache: bool = True
    enable_frozen_frontier_mode: bool = True
    frozen_frontier_min_round: int = 3
    frozen_frontier_candidate_threshold: int = 1000
    frozen_frontier_scan_ratio_threshold: float = 50.0
    global_scheduler_use_local_scaling: bool = True
    global_scheduler_use_soft_degree: bool = True
    global_scheduler_use_mmr: bool = True
    global_scheduler_active_pool_factor: int = 5
    global_scheduler_active_pool_max: int = 8000
    # Missing relation-judge output handling. Missing pairs are not treated as
    # none; they can be retried a limited number of times before being held out
    # of normal judge scheduling.
    relation_missing_judgement_max_retries: int = 1
    relation_missing_judgement_retry_budget_fraction: float = 0.05
    # When the normal candidate frontier is empty, drain missing retries in batches
    # instead of retrying exactly one pair per global round. 0 disables tail-drain.
    relation_missing_tail_retry_max_pairs: int = 96
    # Agent-level adaptive channel allocation. This does not change shortlist
    # construction; it only reshapes the final LLM judge batch according to
    # observed channel yield from previous rounds.
    enable_adaptive_channel_allocator: bool = True
    channel_allocator_apply_from_round: int = 2
    # 0 means use an automatic 1/sqrt(round) learning rate.
    channel_allocator_learning_rate: float = 0.0
    channel_allocator_reward_smoothing: float = 1.0
    # Do not update channel weights from tiny tail-retry rounds.
    channel_allocator_min_update_judgements: int = 100
    # Enable head+tail rollover composition under the global prefilter budget (10000-level main candidate budget).
    enable_global_tail_rollover: bool = True
    # Enable head+tail rollover composition under the residual pool cap (1000-level omission/debug pool).
    enable_global_residual_tail_rollover: bool = True

    # Master switches for local/global pairwise relation judgement.
    enable_local_relation_judge: bool = True
    enable_global_relation_judge: bool = True
    # Max parallel judge requests for relation batches.
    relation_judge_parallel_workers: int = 8

    # ---------------------------------------------------------------------
    # Omission audit controls
    # ---------------------------------------------------------------------
    enable_global_omission_audit: bool = True
    enable_source_omission_audit: bool = True
    # Lightweight round-level audit runs every N judge rounds. 0 disables round audits.
    global_omission_round_interval: int = 3
    # Sample sizes used for round and pre-stop screening audits.
    global_omission_audit_sample_per_bucket: int = 16
    omission_pre_stop_screen_sample: int = 24
    omission_pre_stop_confirm_sample: int = 48
    # Final audit can be larger because it runs once.
    global_omission_audit_final_sample_per_bucket: int = 48
    # Only material missing links count against the stop gate.
    omission_target_material_missed_rate: float = 0.15
    # One-sided-ish lighter screening and heavier confirmatory confidence factors.
    omission_screen_confidence_z: float = 1.2816
    omission_confirm_confidence_z: float = 1.6449
    # Which residual bucket is allowed to veto stop. In practice this should be stop_residual.
    omission_gate_bucket: str = "stop_residual"
    # Cap of stored residual candidates per bucket for audit.
    omission_audit_residual_pool_cap: int = 1000
    # Keep the best pre-stop snapshot and restore it at the end if later rounds drift.
    enable_best_round_restore: bool = True
    # Source-grounded audit samples a fraction of sections plus hotspot sections.
    source_audit_section_sample_ratio: float = 0.25
    source_audit_hotspot_top_k: int = 12
    # 0 = adaptive based on section count.
    source_audit_max_sections: int = 0

    @classmethod
    def from_env(cls) -> "DemoConfig":
        """Construct config from environment variables.

        Conventions:
        - numeric 0 often means "no limit" or "auto"
        - booleans use _as_bool()
        - max()/guards prevent invalid negative runtime values
        """
        limit_docs = int(os.getenv("LIMIT_DOCS", "0") or "0")
        llm_max_chars = int(os.getenv("LLM_MAX_CHARS", "8000") or "8000")
        max_workers = int(os.getenv("MAX_WORKERS", "16") or "16")
        default_prompt_dir = str(Path(__file__).resolve().parent / "prompts")
        return cls(
            # root_directory=os.getenv("ORCA_ROOT_DIRECTORY", "doc/orca_manual_markdown"),
            root_directory=os.getenv("ORCA_ROOT_DIRECTORY", "../data/knowledge_graph/manual_sections.zip"),
            output_dir=os.getenv("OUTPUT_DIR", "outputs"),
            neo4j_uri=os.getenv("NEO4J_URI", "bolt://localhost:7687"),
            neo4j_user=os.getenv("NEO4J_USER", "neo4j"),
            neo4j_password=os.getenv("NEO4J_PASSWORD", "password"),
            neo4j_database=os.getenv("NEO4J_DATABASE", "chemcompute"),
            # enable_neo4j=_as_bool(os.getenv("ENABLE_NEO4J"), default=True),
            enable_neo4j=_as_bool(os.getenv("ENABLE_NEO4J"), default=False),
            limit_docs=limit_docs,
            graph_namespace=os.getenv("GRAPH_NAMESPACE", "orca_manual"),
            graph_build_id=os.getenv("GRAPH_BUILD_ID", ""),
            enable_run_monitor_log=_as_bool(os.getenv("ENABLE_RUN_MONITOR_LOG"), default=True),
            run_monitor_log_filename=os.getenv("RUN_MONITOR_LOG_FILENAME", "global_judge_monitor.jsonl"),
            run_monitor_latest_filename=os.getenv("RUN_MONITOR_LATEST_FILENAME", "global_judge_monitor.latest.json"),
            run_monitor_batch_events=_as_bool(os.getenv("RUN_MONITOR_BATCH_EVENTS"), default=True),
            use_llm=_as_bool(os.getenv("USE_LLM"), default=True),
            llm_only=_as_bool(os.getenv("LLM_ONLY"), default=False),
            llm_provider=os.getenv("LLM_PROVIDER", "openai"),
            llm_model=os.getenv("LLM_MODEL", "gpt-5.4-mini"),
            openai_api_key=os.getenv("OPENAI_API_KEY", ""),
            llm_max_chars=llm_max_chars,
            enable_parallel=_as_bool(os.getenv("ENABLE_PARALLEL"), default=True),
            max_workers=max(1, max_workers),
            show_progress=_as_bool(os.getenv("SHOW_PROGRESS"), default=True),
            enable_cache_resume=_as_bool(os.getenv("ENABLE_CACHE_RESUME"), default=True),
            cache_dir=os.getenv("CACHE_DIR", ""),
            cache_tag=os.getenv("CACHE_TAG", "default"),
            # cache_mode=os.getenv("CACHE_MODE", "resume"),
            cache_mode=os.getenv("CACHE_MODE", "fresh"),
            reuse_pre_global_snapshot=_as_bool(os.getenv("REUSE_PRE_GLOBAL_SNAPSHOT"), default=True),
            save_pre_global_snapshot=_as_bool(os.getenv("SAVE_PRE_GLOBAL_SNAPSHOT"), default=True),
            rerun_sections=_split_csv(os.getenv("RERUN_SECTIONS")),
            enable_router=_as_bool(os.getenv("ENABLE_ROUTER"), default=True),
            enable_validator=_as_bool(os.getenv("ENABLE_VALIDATOR"), default=True),
            enable_rule_fallback=_as_bool(os.getenv("ENABLE_RULE_FALLBACK"), default=True),
            force_agents=_split_csv(os.getenv("FORCE_AGENTS")),
            prompt_dir=os.getenv("PROMPT_DIR", default_prompt_dir),
            prompt_profile=os.getenv("PROMPT_PROFILE", "orca"),
            software_name=os.getenv("SOFTWARE_NAME", "ORCA"),
            enable_global_processing=_as_bool(os.getenv("ENABLE_GLOBAL_PROCESSING"), default=True),
            enable_global_fusion=_as_bool(os.getenv("ENABLE_GLOBAL_FUSION"), default=True),
            enable_global_validator=_as_bool(os.getenv("ENABLE_GLOBAL_VALIDATOR"), default=True),
            enable_global_judge=_as_bool(os.getenv("ENABLE_GLOBAL_JUDGE"), default=True),
            enable_global_screening_anchor_repair=_as_bool(os.getenv("ENABLE_GLOBAL_SCREENING_ANCHOR_REPAIR"), default=False),
            enable_global_prep_timing=_as_bool(os.getenv("ENABLE_GLOBAL_PREP_TIMING"), default=True),
            enable_post_cache_anchor_repair=_as_bool(os.getenv("ENABLE_POST_CACHE_ANCHOR_REPAIR"), default=False),
            enable_global_fusion_anchor_repair=_as_bool(os.getenv("ENABLE_GLOBAL_FUSION_ANCHOR_REPAIR"), default=False),
            global_judge_batch_size=max(1, int(os.getenv("GLOBAL_JUDGE_BATCH_SIZE", "12") or "12")),
            global_judge_max_rounds=max(0, int(os.getenv("GLOBAL_JUDGE_MAX_ROUNDS", "0") or "0")),
            global_judge_max_batches_per_round=max(0, int(os.getenv("GLOBAL_JUDGE_MAX_BATCHES_PER_ROUND", "0") or "0")),  # 0 = unlimited
            global_judge_min_rounds=max(1, int(os.getenv("GLOBAL_JUDGE_MIN_ROUNDS", "2") or "2")),
            global_judge_stall_patience=max(1, int(os.getenv("GLOBAL_JUDGE_STALL_PATIENCE", "2") or "2")),
            global_judge_min_progress_ratio=max(0.0, float(os.getenv("GLOBAL_JUDGE_MIN_PROGRESS_RATIO", "0.03") or "0.03")),
            global_judge_hard_cap=max(2, int(os.getenv("GLOBAL_JUDGE_HARD_CAP", "12") or "12")),
            embedding_model=os.getenv("EMBEDDING_MODEL", "text-embedding-3-large"),
            embedding_dimensions=max(0, int(os.getenv("EMBEDDING_DIMENSIONS", "0") or "0")),
            embedding_calibration_mode=os.getenv("EMBEDDING_CALIBRATION_MODE", "proxy_sweep"),
            embedding_calibration_max_positive_pairs=max(0, int(os.getenv("EMBEDDING_CALIBRATION_MAX_POSITIVE_PAIRS", "0") or "0")),
            embedding_calibration_max_negative_pairs=max(0, int(os.getenv("EMBEDDING_CALIBRATION_MAX_NEGATIVE_PAIRS", "0") or "0")),
            save_calibration_reports=_as_bool(os.getenv("SAVE_CALIBRATION_REPORTS"), default=True),
            save_local_calibration_reports=_as_bool(os.getenv("SAVE_LOCAL_CALIBRATION_REPORTS"), default=False),
            compact_llm_json_payload=_as_bool(os.getenv("COMPACT_LLM_JSON_PAYLOAD"), default=True),
            embedding_batch_size=max(1, int(os.getenv("EMBEDDING_BATCH_SIZE", "128") or "128")),
            embedding_batch_max_chars=max(0, int(os.getenv("EMBEDDING_BATCH_MAX_CHARS", "0") or "0")),
            embedding_diagnostics_max_batches=max(0, int(os.getenv("EMBEDDING_DIAGNOSTICS_MAX_BATCHES", "12") or "12")),
            enable_embedding_disk_cache=_as_bool(os.getenv("ENABLE_EMBEDDING_DISK_CACHE"), default=True),
            embedding_disk_cache_path=os.getenv("EMBEDDING_DISK_CACHE_PATH", ""),
            embedding_disk_cache_flush_every=max(1, int(os.getenv("EMBEDDING_DISK_CACHE_FLUSH_EVERY", "256") or "256")) ,
            local_relation_batch_size=max(1, int(os.getenv("LOCAL_RELATION_BATCH_SIZE", "8") or "8")),
            local_relation_max_pairs=max(0, int(os.getenv("LOCAL_RELATION_MAX_PAIRS", "0") or "0")),
            local_relation_topk_per_node=max(0, int(os.getenv("LOCAL_RELATION_TOPK_PER_NODE", "2") or "2")),
            local_relation_candidate_budget=max(0, int(os.getenv("LOCAL_RELATION_CANDIDATE_BUDGET", "0") or "0")),
            global_relation_batch_size=max(1, int(os.getenv("GLOBAL_RELATION_BATCH_SIZE", "24") or "24")),
            global_relation_topk_per_node=max(0, int(os.getenv("GLOBAL_RELATION_TOPK_PER_NODE", "3") or "3")),
            global_relation_max_pairs_per_round=max(0, int(os.getenv("GLOBAL_RELATION_MAX_PAIRS_PER_ROUND", "0") or "0")),
            global_relation_candidate_budget=max(0, int(os.getenv("GLOBAL_RELATION_CANDIDATE_BUDGET", "0") or "0")),
            relation_prefilter_multiplier=max(1, int(os.getenv("RELATION_PREFILTER_MULTIPLIER", "4") or "4")),
            global_candidate_scheduler=os.getenv("GLOBAL_CANDIDATE_SCHEDULER", "adaptive_frontier"),
            enable_similarity_frontier_cache=_as_bool(os.getenv("ENABLE_SIMILARITY_FRONTIER_CACHE"), default=True),
            enable_frozen_frontier_mode=_as_bool(os.getenv("ENABLE_FROZEN_FRONTIER_MODE"), default=True),
            frozen_frontier_min_round=max(1, int(os.getenv("FROZEN_FRONTIER_MIN_ROUND", "3") or "3")),
            frozen_frontier_candidate_threshold=max(1, int(os.getenv("FROZEN_FRONTIER_CANDIDATE_THRESHOLD", "1000") or "1000")),
            frozen_frontier_scan_ratio_threshold=max(1.0, float(os.getenv("FROZEN_FRONTIER_SCAN_RATIO_THRESHOLD", "50.0") or "50.0")),
            global_scheduler_use_local_scaling=_as_bool(os.getenv("GLOBAL_SCHEDULER_USE_LOCAL_SCALING"), default=True),
            global_scheduler_use_soft_degree=_as_bool(os.getenv("GLOBAL_SCHEDULER_USE_SOFT_DEGREE"), default=True),
            global_scheduler_use_mmr=_as_bool(os.getenv("GLOBAL_SCHEDULER_USE_MMR"), default=True),
            global_scheduler_active_pool_factor=max(1, int(os.getenv("GLOBAL_SCHEDULER_ACTIVE_POOL_FACTOR", "5") or "5")),
            global_scheduler_active_pool_max=max(100, int(os.getenv("GLOBAL_SCHEDULER_ACTIVE_POOL_MAX", "8000") or "8000")),
            relation_missing_judgement_max_retries=max(0, int(os.getenv("RELATION_MISSING_JUDGEMENT_MAX_RETRIES", "1") or "1")),
            relation_missing_judgement_retry_budget_fraction=max(0.0, min(1.0, float(os.getenv("RELATION_MISSING_JUDGEMENT_RETRY_BUDGET_FRACTION", "0.05") or "0.05"))),
            relation_missing_tail_retry_max_pairs=max(0, int(os.getenv("RELATION_MISSING_TAIL_RETRY_MAX_PAIRS", "96") or "96")),
            enable_adaptive_channel_allocator=_as_bool(os.getenv("ENABLE_ADAPTIVE_CHANNEL_ALLOCATOR"), default=True),
            channel_allocator_apply_from_round=max(1, int(os.getenv("CHANNEL_ALLOCATOR_APPLY_FROM_ROUND", "2") or "2")),
            channel_allocator_learning_rate=max(0.0, float(os.getenv("CHANNEL_ALLOCATOR_LEARNING_RATE", "0.0") or "0.0")),
            channel_allocator_reward_smoothing=max(0.0, float(os.getenv("CHANNEL_ALLOCATOR_REWARD_SMOOTHING", "1.0") or "1.0")),
            channel_allocator_min_update_judgements=max(0, int(os.getenv("CHANNEL_ALLOCATOR_MIN_UPDATE_JUDGEMENTS", "100") or "100")),
            enable_channelized_global_candidates=_as_bool(os.getenv("ENABLE_CHANNELIZED_GLOBAL_CANDIDATES"), default=True),
            global_near_section_window=max(0, int(os.getenv("GLOBAL_NEAR_SECTION_WINDOW", "2") or "2")),
            global_channel_local_topk=max(0, int(os.getenv("GLOBAL_CHANNEL_LOCAL_TOPK", "0") or "0")),
            global_channel_near_topk=max(0, int(os.getenv("GLOBAL_CHANNEL_NEAR_TOPK", "4") or "4")),
            global_channel_bridge_topk=max(0, int(os.getenv("GLOBAL_CHANNEL_BRIDGE_TOPK", "2") or "2")),
            global_channel_sparse_topk=max(0, int(os.getenv("GLOBAL_CHANNEL_SPARSE_TOPK", "1") or "1")),
            global_channel_expansion_factor=max(1, int(os.getenv("GLOBAL_CHANNEL_EXPANSION_FACTOR", "3") or "3")),
            global_channel_near_require_mutual=_as_bool(os.getenv("GLOBAL_CHANNEL_NEAR_REQUIRE_MUTUAL"), default=True),
            global_channel_local_require_mutual=_as_bool(os.getenv("GLOBAL_CHANNEL_LOCAL_REQUIRE_MUTUAL"), default=True),
            global_sparse_require_topic_overlap=_as_bool(os.getenv("GLOBAL_SPARSE_REQUIRE_TOPIC_OVERLAP"), default=True),
            enable_adaptive_global_shortlist=_as_bool(os.getenv("ENABLE_ADAPTIVE_GLOBAL_SHORTLIST"), default=True),
            global_bridge_max_token_df_ratio=max(0.0, min(1.0, float(os.getenv("GLOBAL_BRIDGE_MAX_TOKEN_DF_RATIO", "0.08") or "0.08"))),
            global_bridge_max_token_df_count=max(10, int(os.getenv("GLOBAL_BRIDGE_MAX_TOKEN_DF_COUNT", "400") or "400")),
            global_sparse_source_percentile=max(0.0, min(1.0, float(os.getenv("GLOBAL_SPARSE_SOURCE_PERCENTILE", "0.65") or "0.65"))),
            global_near_topk_extra_cap=max(0, int(os.getenv("GLOBAL_NEAR_TOPK_EXTRA_CAP", "1") or "1")),
            global_bridge_topk_extra_cap=max(0, int(os.getenv("GLOBAL_BRIDGE_TOPK_EXTRA_CAP", "2") or "2")),
            global_sparse_topk_extra_cap=max(0, int(os.getenv("GLOBAL_SPARSE_TOPK_EXTRA_CAP", "2") or "2")),
            enable_local_relation_judge=_as_bool(os.getenv("ENABLE_LOCAL_RELATION_JUDGE"), default=True),
            enable_global_relation_judge=_as_bool(os.getenv("ENABLE_GLOBAL_RELATION_JUDGE"), default=True),
            relation_judge_parallel_workers=max(1, int(os.getenv("RELATION_JUDGE_PARALLEL_WORKERS", str(max_workers)) or str(max_workers))),
            enable_global_omission_audit=_as_bool(os.getenv("ENABLE_GLOBAL_OMISSION_AUDIT"), default=True),
            enable_source_omission_audit=_as_bool(os.getenv("ENABLE_SOURCE_OMISSION_AUDIT"), default=True),
            global_omission_round_interval=max(0, int(os.getenv("GLOBAL_OMISSION_ROUND_INTERVAL", "3") or "3")),
            global_omission_audit_sample_per_bucket=max(1, int(os.getenv("GLOBAL_OMISSION_AUDIT_SAMPLE_PER_BUCKET", "16") or "16")),
            omission_pre_stop_screen_sample=max(1, int(os.getenv("OMISSION_PRE_STOP_SCREEN_SAMPLE", "24") or "24")),
            omission_pre_stop_confirm_sample=max(1, int(os.getenv("OMISSION_PRE_STOP_CONFIRM_SAMPLE", "48") or "48")),
            global_omission_audit_final_sample_per_bucket=max(1, int(os.getenv("GLOBAL_OMISSION_AUDIT_FINAL_SAMPLE_PER_BUCKET", "48") or "48")),
            omission_target_material_missed_rate=max(0.0, min(1.0, float(os.getenv("OMISSION_TARGET_MATERIAL_MISSED_RATE", "0.15") or "0.15"))),
            omission_screen_confidence_z=max(0.5, float(os.getenv("OMISSION_SCREEN_CONFIDENCE_Z", "1.2816") or "1.2816")),
            omission_confirm_confidence_z=max(0.5, float(os.getenv("OMISSION_CONFIRM_CONFIDENCE_Z", "1.6449") or "1.6449")),
            omission_gate_bucket=os.getenv("OMISSION_GATE_BUCKET", "stop_residual"),
            omission_audit_residual_pool_cap=max(50, int(os.getenv("OMISSION_AUDIT_RESIDUAL_POOL_CAP", "1000") or "1000")),
            enable_global_tail_rollover=_as_bool(os.getenv("ENABLE_GLOBAL_TAIL_ROLLOVER"), default=True),
            enable_global_residual_tail_rollover=_as_bool(os.getenv("ENABLE_GLOBAL_RESIDUAL_TAIL_ROLLOVER"), default=True),
            enable_best_round_restore=_as_bool(os.getenv("ENABLE_BEST_ROUND_RESTORE"), default=True),
            source_audit_section_sample_ratio=max(0.0, min(1.0, float(os.getenv("SOURCE_AUDIT_SECTION_SAMPLE_RATIO", "0.25") or "0.25"))),
            source_audit_hotspot_top_k=max(0, int(os.getenv("SOURCE_AUDIT_HOTSPOT_TOP_K", "12") or "12")),
            source_audit_max_sections=max(0, int(os.getenv("SOURCE_AUDIT_MAX_SECTIONS", "0") or "0")),
        )
