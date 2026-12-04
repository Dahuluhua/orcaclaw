from __future__ import annotations

import copy
import heapq
import hashlib
import json
from collections import defaultdict
import math
import random
import re
import time

import numpy as np
from dataclasses import asdict, dataclass, field
from pathlib import Path
from statistics import mean
from typing import Iterable

from orca_kg.config import DemoConfig
from orca_kg.extractors.type_rules import STRUCTURE_KINDS, normalize_lower
from orca_kg.llm_client import OpenAILLMClient
from orca_kg.progress import create_progress
from orca_kg.schemas import GraphNode, KnowledgeGraph
from orca_kg.utils import _make_run_dir

ANCHOR_REL_TYPES = {
    "HAS_CHAPTER", "HAS_SECTION", "HAS_CHUNK", "PART_OF",
    "HAS_ENTITY", "DOCUMENTED_IN", "SUPPORTS_ENTITY", "SUPPORTED_BY_TEXT",
}
TOKEN_RE = re.compile(r"[A-Za-z0-9_!%*./+-]+")
WEAK_NODE_NAMES = {"true", "false", "end", "none", "null"}

METHOD_SOURCES = {
    "distance_metric": {
        "source": "OpenAI Embeddings Guide",
        "url": "https://developers.openai.com/api/docs/guides/embeddings",
        "summary": "OpenAI recommends cosine similarity for comparing embeddings and notes v3 embeddings are normalized.",
    },
    "threshold_selection": {
        "source": "OpenAI Cookbook: Customizing embeddings",
        "url": "https://developers.openai.com/cookbook/examples/customizing_embeddings",
        "summary": "Thresholds should be selected by sweeping over a labeled similarity set rather than fixed arbitrarily.",
    },
    "why_not_fixed_cutoff": {
        "source": "Relevance Filtering for Embedding-based Retrieval (CIKM 2024)",
        "url": "https://arxiv.org/abs/2408.04887",
        "summary": "Raw cosine cutoffs are often hard to interpret; filtering should be calibrated from data.",
    },
}


@dataclass
class PairRelationCandidate:
    pair_id: str
    similarity: float
    node_a: dict
    node_b: dict
    existing_relations: list[str]

    def as_payload(self) -> dict:
        return asdict(self)


@dataclass
class ResidualPair:
    pair_id: str
    stage: str
    lexical_score: float | None
    similarity: float | None
    risk_score: float
    node_a: dict
    node_b: dict
    existing_relations: list[str]

    def as_payload(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class ResidualStub:
    a_uid: str
    b_uid: str
    stage: str
    lexical_score: float | None = None
    similarity: float | None = None
    risk_score: float | None = None


@dataclass
class FrontierEntry:
    pair_key: tuple[str, str]
    a_uid: str
    b_uid: str
    similarity: float | None
    channels: tuple[str, ...] = field(default_factory=tuple)
    section_scope: str | None = None
    evidence_score: float | None = None
    local_score: float | None = None
    adjusted_score: float | None = None
    status: str = "unjudged"
    decision: str | None = None
    judged_round: int | None = None


@dataclass(frozen=True)
class NodeMeta:
    uid: str
    tokens: frozenset[str]
    topics: frozenset[str]
    section_uids: tuple[str, ...]
    chunk_uids: tuple[str, ...]
    chapters: frozenset[str]
    header2: frozenset[str]
    doc_indices: frozenset[int]
    bridge_tokens: tuple[str, ...] = field(default_factory=tuple)
    bridgeiness: float = 0.0


@dataclass
class ProxyPair:
    a_uid: str
    b_uid: str
    label: str
    reason: str
    similarity: float | None = None


@dataclass
class DistributionSummary:
    count: int
    min: float | None
    p05: float | None
    p25: float | None
    p50: float | None
    p75: float | None
    p95: float | None
    max: float | None
    mean: float | None


@dataclass
class ThresholdMetrics:
    threshold: float | None
    balanced_accuracy: float | None
    precision: float | None
    recall: float | None
    specificity: float | None
    f1: float | None
    positives_above_threshold: int
    negatives_above_threshold: int


@dataclass
class CalibrationReport:
    scope: str
    label: str
    embedding_model: str
    embedding_dimensions: int | None
    distance_metric: str
    calibration_mode: str
    sources: dict[str, dict]
    positive_proxy_definition: list[str]
    negative_proxy_definition: list[str]
    positive_proxy_pairs: int
    negative_proxy_pairs: int
    selected_threshold: float | None
    selected_metric: str
    positive_distribution: DistributionSummary
    negative_distribution: DistributionSummary
    metrics: ThresholdMetrics
    notes: list[str] = field(default_factory=list)
    selected_candidate_pairs: int = 0
    diagnostics: dict[str, object] = field(default_factory=dict)


def is_eligible(node: GraphNode) -> bool:
    if node.kind in STRUCTURE_KINDS:
        return False
    props = node.properties or {}
    if props.get("is_stub") or props.get("auto_anchor"):
        return False
    name = normalize_lower(node.name)
    if not name or name in WEAK_NODE_NAMES:
        return False
    if name.isdigit() or len(name) <= 1:
        return False
    if not props.get("source_section_uid") or not props.get("source_chunk_uid"):
        return False
    return True


def build_node_text(node: GraphNode) -> str:
    props = node.properties or {}
    bits = [
        f"kind: {node.kind}",
        f"name: {node.name}",
        f"description: {props.get('description', '')}",
        f"evidence: {props.get('evidence', '')}",
        f"aliases: {props.get('aliases', '')}",
        f"section: {props.get('source_section', '')}",
        f"chapter: {props.get('chapter', '')}",
        f"families: {', '.join(sorted(node.families))}",
    ]
    return " | ".join(x for x in bits if x and not x.endswith(": "))


def summarize_node(
    graph: KnowledgeGraph,
    node: GraphNode,
    summary_cache: dict[str, dict] | None = None,
    neighbor_cache: dict[str, list[str]] | None = None,
    neighbor_summary_map: dict[str, list[str]] | None = None,
) -> dict:
    """Compact node payload for LLM/residual materialization.

    neighbor_summary_map is an optional precomputed non-anchor adjacency summary
    built once per global screening round. Passing it avoids repeatedly scanning
    graph.relations for every node payload.
    """
    if summary_cache is not None and node.uid in summary_cache:
        return summary_cache[node.uid]
    props = node.properties or {}
    payload = {
        "uid": node.uid,
        "kind": node.kind,
        "name": node.name,
        "families": sorted(node.families),
        "source_section": str(props.get("source_section", "")),
        "source_section_uid": str(props.get("source_section_uid", "")),
        "source_chunk_uid": str(props.get("source_chunk_uid", "")),
        "description": str(props.get("description", ""))[:240],
        "evidence": str(props.get("evidence", ""))[:280],
        "neighbors": neighbor_summary(
            graph,
            node.uid,
            cache=neighbor_cache,
            neighbor_summary_map=neighbor_summary_map,
        ),
    }
    if summary_cache is not None:
        summary_cache[node.uid] = payload
    return payload

def neighbor_summary(
    graph: KnowledgeGraph,
    uid: str,
    limit: int = 8,
    cache: dict[str, list[str]] | None = None,
    neighbor_summary_map: dict[str, list[str]] | None = None,
) -> list[str]:
    """Return a small semantic-neighbor summary without repeated full-graph scans.

    If neighbor_summary_map is supplied it should already contain the first
    `limit` non-anchor neighbor strings for each node. This is the fast path for
    global candidate/residual materialization.
    """
    if cache is not None and uid in cache:
        return cache[uid]
    if neighbor_summary_map is not None:
        lines = list(neighbor_summary_map.get(uid, [])[:limit])
        if cache is not None:
            cache[uid] = lines
        return lines
    lines: list[str] = []
    for rel in graph.relations.values():
        if rel.rel_type in ANCHOR_REL_TYPES:
            continue
        if rel.start_uid == uid and rel.end_uid in graph.nodes:
            nbr = graph.nodes[rel.end_uid]
            lines.append(f"{rel.rel_type} -> {nbr.kind}:{nbr.name}")
        elif rel.end_uid == uid and rel.start_uid in graph.nodes:
            nbr = graph.nodes[rel.start_uid]
            lines.append(f"{nbr.kind}:{nbr.name} -> {rel.rel_type}")
        if len(lines) >= limit:
            break
    if cache is not None:
        cache[uid] = lines
    return lines

def _pair_stub(
    a_uid: str,
    b_uid: str,
    *,
    stage: str,
    lexical_score: float | None = None,
    similarity: float | None = None,
    risk_score: float | None = None,
) -> ResidualStub:
    if risk_score is None:
        risk_score = similarity if similarity is not None else (lexical_score or 0.0)
    return ResidualStub(
        a_uid=a_uid,
        b_uid=b_uid,
        stage=stage,
        lexical_score=lexical_score,
        similarity=similarity,
        risk_score=risk_score,
    )


def _pair_payload(
    graph: KnowledgeGraph,
    uid_to_node: dict[str, GraphNode],
    a_uid: str,
    b_uid: str,
    lexical_score: float | None = None,
    similarity: float | None = None,
    stage: str = "",
    risk_score: float | None = None,
    *,
    summary_cache: dict[str, dict] | None = None,
    neighbor_cache: dict[str, list[str]] | None = None,
    existing_rel_cache: dict[tuple[str, str], list[str]] | None = None,
    non_anchor_pair_map: dict[tuple[str, str], list[str]] | None = None,
    neighbor_summary_map: dict[str, list[str]] | None = None,
) -> ResidualPair:
    a = uid_to_node[a_uid]
    b = uid_to_node[b_uid]
    rel_key = tuple(sorted((a_uid, b_uid)))
    if non_anchor_pair_map is not None:
        existing = non_anchor_pair_map.get(rel_key, [])
    elif existing_rel_cache is not None and rel_key in existing_rel_cache:
        existing = existing_rel_cache[rel_key]
    else:
        existing = existing_non_anchor_relations(graph, a_uid, b_uid)
        if existing_rel_cache is not None:
            existing_rel_cache[rel_key] = existing
    if risk_score is None:
        risk_score = similarity if similarity is not None else (lexical_score or 0.0)
    return ResidualPair(
        pair_id=f"{a_uid}||{b_uid}",
        stage=stage,
        lexical_score=lexical_score,
        similarity=similarity,
        risk_score=risk_score,
        node_a=summarize_node(
            graph,
            a,
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            neighbor_summary_map=neighbor_summary_map,
        ),
        node_b=summarize_node(
            graph,
            b,
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            neighbor_summary_map=neighbor_summary_map,
        ),
        existing_relations=existing,
    )

def _cap_residual_payloads(
    items: list[ResidualPair | ResidualStub],
    cap: int,
    *,
    graph: KnowledgeGraph | None = None,
    uid_to_node: dict[str, GraphNode] | None = None,
    enabled_progress: bool = False,
    progress_desc: str = "Residual materialize",
    summary_cache: dict[str, dict] | None = None,
    neighbor_cache: dict[str, list[str]] | None = None,
    existing_rel_cache: dict[tuple[str, str], list[str]] | None = None,
    cfg: DemoConfig | None = None,
    llm_client: OpenAILLMClient | None = None,
    bucket_label: str | None = None,
    section_info: dict[str, dict[str, object]] | None = None,
    node_topics: dict[str, set[str]] | None = None,
    pair_channels: dict[str, list[str]] | None = None,
    non_anchor_pair_map: dict[tuple[str, str], list[str]] | None = None,
    neighbor_summary_map: dict[str, list[str]] | None = None,
) -> list[dict]:
    if cap > 0 and items:
        if graph is not None and uid_to_node is not None and cfg is not None and llm_client is not None and bucket_label:
            section_info = section_info or _build_section_info(graph)
            node_topics = node_topics or {uid: _node_topics(node) for uid, node in uid_to_node.items()}
            items, _residual_rollover_stats = _compose_residual_pool_with_tail_rollover(
                items,
                cap,
                uid_to_node=uid_to_node,
                cfg=cfg,
                llm_client=llm_client,
                section_info=section_info,
                node_topics=node_topics,
                bucket_label=bucket_label,
                pair_channels=pair_channels,
            )
        else:
            items = items[:cap]
    if not items:
        return []
    first = items[0]
    if isinstance(first, ResidualStub):
        if graph is None or uid_to_node is None:
            raise ValueError("graph and uid_to_node are required to materialize ResidualStub items")
        payloads: list[dict] = []
        with create_progress(len(items), desc=progress_desc, enabled=enabled_progress, unit="pair") as progress:
            for stub in items:
                assert isinstance(stub, ResidualStub)
                payloads.append(
                    _pair_payload(
                        graph,
                        uid_to_node,
                        stub.a_uid,
                        stub.b_uid,
                        lexical_score=stub.lexical_score,
                        similarity=stub.similarity,
                        stage=stub.stage,
                        risk_score=stub.risk_score,
                        summary_cache=summary_cache,
                        neighbor_cache=neighbor_cache,
                        existing_rel_cache=existing_rel_cache,
                        non_anchor_pair_map=non_anchor_pair_map,
                        neighbor_summary_map=neighbor_summary_map,
                    ).as_payload()
                )
                progress.update(1)
        return payloads
    return [item.as_payload() for item in items]


def normalized_tokens(text: str) -> set[str]:
    norm = normalize_lower(text)
    tokens = {tok for tok in TOKEN_RE.findall(norm) if len(tok) >= 2}
    if norm:
        tokens.add(norm)
    if norm.startswith(("!", "%", "*")):
        tokens.add(norm.lstrip("!%*"))
    return tokens


def cosine(a: list[float], b: list[float]) -> float:
    num = sum(x * y for x, y in zip(a, b))
    da = math.sqrt(sum(x * x for x in a))
    db = math.sqrt(sum(y * y for y in b))
    if da == 0 or db == 0:
        return 0.0
    return num / (da * db)


def existing_non_anchor_relations(graph: KnowledgeGraph, a_uid: str, b_uid: str) -> list[str]:
    rels: list[str] = []
    for rel in graph.relations.values():
        if rel.rel_type in ANCHOR_REL_TYPES:
            continue
        if rel.start_uid == a_uid and rel.end_uid == b_uid:
            rels.append(rel.rel_type)
        elif rel.start_uid == b_uid and rel.end_uid == a_uid:
            rels.append(rel.rel_type)
    return sorted(set(rels))


def _quantile(values: list[float], q: float) -> float | None:
    if not values:
        return None
    vals = sorted(values)
    idx = (len(vals) - 1) * q
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    if lo == hi:
        return vals[lo]
    frac = idx - lo
    return vals[lo] * (1 - frac) + vals[hi] * frac


def _distribution(values: list[float]) -> DistributionSummary:
    if not values:
        return DistributionSummary(0, None, None, None, None, None, None, None, None)
    vals = sorted(values)
    return DistributionSummary(
        count=len(vals),
        min=vals[0],
        p05=_quantile(vals, 0.05),
        p25=_quantile(vals, 0.25),
        p50=_quantile(vals, 0.50),
        p75=_quantile(vals, 0.75),
        p95=_quantile(vals, 0.95),
        max=vals[-1],
        mean=mean(vals),
    )


def _evaluate_threshold(pos_scores: list[float], neg_scores: list[float], threshold: float) -> ThresholdMetrics:
    tp = sum(s >= threshold for s in pos_scores)
    fn = len(pos_scores) - tp
    fp = sum(s >= threshold for s in neg_scores)
    tn = len(neg_scores) - fp
    recall = tp / len(pos_scores) if pos_scores else None
    specificity = tn / len(neg_scores) if neg_scores else None
    precision = tp / (tp + fp) if (tp + fp) else None
    if precision is not None and recall is not None and precision + recall > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = None
    balanced_accuracy = None
    if recall is not None and specificity is not None:
        balanced_accuracy = (recall + specificity) / 2
    return ThresholdMetrics(
        threshold=threshold,
        balanced_accuracy=balanced_accuracy,
        precision=precision,
        recall=recall,
        specificity=specificity,
        f1=f1,
        positives_above_threshold=tp,
        negatives_above_threshold=fp,
    )


def _select_best_threshold(pos_scores: list[float], neg_scores: list[float]) -> ThresholdMetrics:
    candidates = sorted(set(pos_scores + neg_scores))
    if not candidates:
        return ThresholdMetrics(None, None, None, None, None, None, 0, 0)
    best = None
    for threshold in candidates:
        m = _evaluate_threshold(pos_scores, neg_scores, threshold)
        score_tuple = (
            -1.0 if m.balanced_accuracy is None else m.balanced_accuracy,
            -1.0 if m.f1 is None else m.f1,
            -1.0 if m.precision is None else m.precision,
            -1.0 if m.recall is None else m.recall,
        )
        if best is None or score_tuple > best[0]:
            best = (score_tuple, m)
    return best[1] if best else ThresholdMetrics(None, None, None, None, None, None, 0, 0)


def _write_report(cfg: DemoConfig, report: CalibrationReport) -> None:
    if not cfg.save_calibration_reports:
        return
    if report.scope == "local" and not bool(getattr(cfg, "save_local_calibration_reports", False)):
        return
    run_dir = _make_run_dir(cfg.output_dir)
    out_dir = run_dir / "calibration_reports"
    out_dir.mkdir(parents=True, exist_ok=True)
    safe_label = re.sub(r"[^A-Za-z0-9_.-]+", "_", report.label)[:120] or report.scope
    path = out_dir / f"{report.scope}_{safe_label}.json"
    path.write_text(json.dumps(asdict(report), ensure_ascii=False, indent=2), encoding="utf-8")




def _adaptive_prefilter_budget(scope: str, cfg: DemoConfig, eligible_nodes: int, raw_prefiltered_pairs: int, final_pair_hint: int, llm_client: OpenAILLMClient | None = None, bridge_pressure: float = 0.0) -> tuple[int, str]:
    if scope == "local":
        fixed = cfg.local_relation_candidate_budget
        if fixed > 0:
            return fixed, "fixed_from_config"
        ratio_keep = 0.70
        per_node = 4
        floor = 48
        ceiling = 256
    else:
        fixed = cfg.global_relation_candidate_budget
        if fixed > 0:
            return fixed, "fixed_from_config"
        coverage = _coverage_pressure(llm_client) if getattr(cfg, "enable_profile_guided_global_budget", True) else 0.0
        ratio_keep = min(0.85, 0.55 + 0.20 * coverage + 0.10 * max(0.0, min(1.0, bridge_pressure)))
        per_node = 10 + int(round(4 * coverage))
        floor = max(800, eligible_nodes * 2)
        dynamic_ceiling = max(10000, eligible_nodes * 12, int(raw_prefiltered_pairs * max(0.18, ratio_keep)))
        ceiling = min(max(raw_prefiltered_pairs, 0), dynamic_ceiling) if raw_prefiltered_pairs > 0 else dynamic_ceiling
    proposed = max(
        floor,
        int(raw_prefiltered_pairs * ratio_keep) if raw_prefiltered_pairs > 0 else 0,
        eligible_nodes * per_node,
        final_pair_hint * max(1, cfg.relation_prefilter_multiplier),
    )
    proposed = min(proposed, raw_prefiltered_pairs if raw_prefiltered_pairs > 0 else proposed)
    proposed = min(ceiling, proposed)
    return max(0, proposed), f"adaptive(raw_prefiltered*{ratio_keep:.2f}, eligible_nodes*{per_node}, floor={floor}, ceiling={ceiling})"


def _adaptive_final_pair_budget(scope: str, cfg: DemoConfig, eligible_nodes: int, prefiltered_count: int) -> tuple[int, str]:
    if scope == "local":
        fixed = cfg.local_relation_max_pairs
        if fixed > 0:
            return fixed, "fixed_from_config"
        ratio_keep = 0.45
        per_node = 1
        floor = 12
        ceiling = 64
    else:
        fixed = cfg.global_relation_max_pairs_per_round
        if fixed > 0:
            return fixed, "fixed_from_config"
        ratio_keep = 0.25
        per_node = 2
        floor = 200
        ceiling = 2000
    proposed = max(
        floor,
        int(prefiltered_count * ratio_keep) if prefiltered_count > 0 else 0,
        eligible_nodes * per_node,
    )
    proposed = min(proposed, prefiltered_count if prefiltered_count > 0 else proposed)
    proposed = min(ceiling, proposed)
    return max(0, proposed), f"adaptive(prefiltered*{ratio_keep:.2f}, eligible_nodes*{per_node}, floor={floor}, ceiling={ceiling})"


def _get_last_source_coverage_deficit(llm_client: OpenAILLMClient | None) -> float | None:
    if llm_client is None:
        return None
    report = getattr(llm_client, "_last_source_omission_report", None)
    if not isinstance(report, dict):
        return None
    summary = report.get("summary") or {}
    vals = []
    for key in ("avg_entity_unit_recall", "avg_template_unit_recall", "avg_intra_section_relation_grounding"):
        try:
            vals.append(float(summary.get(key, 0.0) or 0.0))
        except Exception:
            continue
    if not vals:
        return None
    return max(0.0, min(1.0, 1.0 - (sum(vals) / len(vals))))


def _get_last_local_coverage_pressure(llm_client: OpenAILLMClient | None) -> float | None:
    if llm_client is None:
        return None
    payload = getattr(llm_client, "_last_local_build_profile", None)
    if not isinstance(payload, dict):
        return None
    try:
        return max(0.0, min(1.0, float(payload.get("coverage_pressure", 0.0) or 0.0)))
    except Exception:
        return None


def _coverage_pressure(llm_client: OpenAILLMClient | None) -> float:
    sourced = _get_last_source_coverage_deficit(llm_client)
    if sourced is not None:
        return sourced
    local = _get_last_local_coverage_pressure(llm_client)
    return local if local is not None else 0.0

def _wilson_bound(k: int, n: int, z: float, upper: bool = True) -> float | None:
    if n <= 0:
        return None
    phat = k / n
    denom = 1.0 + (z * z) / n
    center = phat + (z * z) / (2.0 * n)
    margin = z * math.sqrt((phat * (1.0 - phat) / n) + ((z * z) / (4.0 * n * n)))
    val = (center + margin) / denom if upper else (center - margin) / denom
    return max(0.0, min(1.0, val))


def _calibration_proxy_positive_share_upper(report: CalibrationReport, cfg: DemoConfig) -> tuple[float | None, str]:
    n = int(report.positive_proxy_pairs or 0) + int(report.negative_proxy_pairs or 0)
    if n <= 0:
        return None, 'unavailable'
    k = int(report.positive_proxy_pairs or 0)
    z = float(cfg.omission_confirm_confidence_z)
    bound = _wilson_bound(k, n, z, upper=True)
    if bound is None:
        return None, 'unavailable'
    return bound, f'ceil(WilsonUpper(proxy_positive_share; z={z:.4g}) * prefiltered_count)'


def _adaptive_global_final_pair_budget_from_calibration(
    cfg: DemoConfig,
    calibration: CalibrationReport,
    prefiltered_count: int,
    llm_client: OpenAILLMClient | None = None,
) -> tuple[int, str]:
    fixed = cfg.global_relation_max_pairs_per_round
    if fixed > 0:
        return min(max(0, fixed), max(0, prefiltered_count)), 'fixed_from_config'
    share_upper, policy = _calibration_proxy_positive_share_upper(calibration, cfg)
    if share_upper is None:
        return _adaptive_final_pair_budget('global', cfg, 0, prefiltered_count)
    coverage = _coverage_pressure(llm_client) if getattr(cfg, "enable_profile_guided_global_budget", True) else 0.0
    share_upper = min(1.0, share_upper + 0.15 * coverage)
    proposed = int(math.ceil(share_upper * max(0, prefiltered_count)))
    proposed = min(max(0, proposed), max(0, prefiltered_count))
    return proposed, policy + (f" + coverage({coverage:.3f})" if coverage > 0 else '')


def _lexical_overlap(a: GraphNode, b: GraphNode) -> float:
    ta = normalized_tokens(a.name)
    tb = normalized_tokens(b.name)
    if not ta or not tb:
        return 0.0
    inter = len(ta & tb)
    union = len(ta | tb)
    return inter / union if union else 0.0


def _strong_positive_proxies(graph: KnowledgeGraph, nodes: list[GraphNode]) -> list[ProxyPair]:
    """
    Build high-precision proxy positives for calibration.

    Notes:
    - We only use two sources of positives:
      1) exact normalized-name matches across distinct eligible nodes
      2) existing non-anchor relations already present in the graph
    - Be defensive about malformed groups; never assume unpackable tuples.
    """
    uid_to_node = {n.uid: n for n in nodes}
    pairs: dict[tuple[str, str], ProxyPair] = {}

    by_name: dict[str, list[GraphNode]] = {}
    for node in nodes:
        norm_name = normalize_lower(node.name)
        if not norm_name:
            continue
        by_name.setdefault(norm_name, []).append(node)

    for norm_name, group in by_name.items():
        if len(group) < 2:
            continue
        clean_group = [n for n in group if isinstance(n, GraphNode) and n.uid in uid_to_node]
        if len(clean_group) < 2:
            continue
        for i in range(len(clean_group)):
            a = clean_group[i]
            for j in range(i + 1, len(clean_group)):
                b = clean_group[j]
                if a.uid == b.uid:
                    continue
                key = tuple(sorted((a.uid, b.uid)))
                pairs.setdefault(key, ProxyPair(a.uid, b.uid, "positive", "exact_normalized_name_match"))

    for rel in graph.relations.values():
        if rel.rel_type in ANCHOR_REL_TYPES:
            continue
        if rel.start_uid not in uid_to_node or rel.end_uid not in uid_to_node:
            continue
        if rel.start_uid == rel.end_uid:
            continue
        key = tuple(sorted((rel.start_uid, rel.end_uid)))
        pairs.setdefault(
            key,
            ProxyPair(rel.start_uid, rel.end_uid, "positive", f"existing_relation:{rel.rel_type}"),
        )

    return list(pairs.values())


def _random_negative_proxies(graph: KnowledgeGraph, nodes: list[GraphNode], limit: int) -> list[ProxyPair]:
    if len(nodes) < 2 or limit <= 0:
        return []
    rng = random.Random(42)
    # Avoid repeated full-graph relation scans inside the negative sampling loop.
    existing_pair_keys = _non_anchor_relation_pair_keys(graph)
    by_section: dict[str, list[GraphNode]] = {}
    for node in nodes:
        sid = str((node.properties or {}).get("source_section_uid", ""))
        if sid:
            by_section.setdefault(sid, []).append(node)
    sections = [sid for sid, group in by_section.items() if group]
    if len(sections) < 2:
        return []
    negatives: dict[tuple[str, str], ProxyPair] = {}
    attempts = 0
    max_attempts = max(limit * 40, 200)
    while len(negatives) < limit and attempts < max_attempts:
        attempts += 1
        sa, sb = rng.sample(sections, 2)
        a = rng.choice(by_section[sa])
        b = rng.choice(by_section[sb])
        if a.uid == b.uid:
            continue
        if not normalized_tokens(a.name).isdisjoint(normalized_tokens(b.name)):
            continue
        if _pair_key(a.uid, b.uid) in existing_pair_keys:
            continue
        key = tuple(sorted((a.uid, b.uid)))
        negatives[key] = ProxyPair(a.uid, b.uid, "negative", "cross_section_token_disjoint_no_existing_relation")
    return list(negatives.values())


def _embed_needed_nodes(
    nodes: list[GraphNode],
    llm_client: OpenAILLMClient,
    cfg: DemoConfig,
    progress_desc: str | None = None,
    show_progress: bool = False,
) -> dict[str, list[float]]:
    texts = [build_node_text(n) for n in nodes]
    vectors = llm_client.embed_texts(
        texts,
        model=cfg.embedding_model,
        dimensions=cfg.embedding_dimensions or None,
        progress_desc=progress_desc,
        show_progress=show_progress,
    )
    return {node.uid: vec for node, vec in zip(nodes, vectors)}

def _calibrate_global_threshold(graph: KnowledgeGraph, nodes: list[GraphNode], llm_client: OpenAILLMClient, cfg: DemoConfig, label: str = "global") -> CalibrationReport:
    cache_attr = "_global_similarity_calibration"
    existing = getattr(llm_client, cache_attr, None)
    if existing is not None:
        return existing
    vectors = _embed_needed_nodes(nodes, llm_client, cfg, progress_desc=f"Global embedding warmup for calibration/similarity [{label}]", show_progress=cfg.show_progress)
    embedding_diag = copy.deepcopy(getattr(llm_client, "_last_embedding_diagnostics", None) or {})
    positive_limit = cfg.embedding_calibration_max_positive_pairs or min(400, max(50, len(nodes) // 2))
    negative_limit = cfg.embedding_calibration_max_negative_pairs or max(positive_limit * 4, 400)
    positives = _strong_positive_proxies(graph, nodes)
    if len(positives) > positive_limit:
        rng = random.Random(42)
        positives = rng.sample(positives, positive_limit)
    negatives = _random_negative_proxies(graph, nodes, negative_limit)

    pos_scores: list[float] = []
    neg_scores: list[float] = []
    for pair in positives:
        if pair.a_uid in vectors and pair.b_uid in vectors:
            score = cosine(vectors[pair.a_uid], vectors[pair.b_uid])
            pair.similarity = score
            pos_scores.append(score)
    for pair in negatives:
        if pair.a_uid in vectors and pair.b_uid in vectors:
            score = cosine(vectors[pair.a_uid], vectors[pair.b_uid])
            pair.similarity = score
            neg_scores.append(score)

    notes: list[str] = []
    if not pos_scores:
        notes.append("No positive proxy pairs were available; no hard similarity threshold was selected.")
    if not neg_scores:
        notes.append("No negative proxy pairs were available; no hard similarity threshold was selected.")

    if pos_scores and neg_scores:
        metrics = _select_best_threshold(pos_scores, neg_scores)
        threshold = metrics.threshold
    else:
        metrics = ThresholdMetrics(None, None, None, None, None, None, 0, 0)
        threshold = None

    report = CalibrationReport(
        scope="global",
        label=label,
        embedding_model=cfg.embedding_model,
        embedding_dimensions=(cfg.embedding_dimensions or None),
        distance_metric="cosine",
        calibration_mode="global_proxy_sweep_once",
        sources=METHOD_SOURCES,
        positive_proxy_definition=[
            "Exact normalized name match across distinct nodes.",
            "Existing non-anchor relation between the two nodes in the current graph.",
        ],
        negative_proxy_definition=[
            "Random cross-section pairs with disjoint normalized name tokens.",
            "No existing non-anchor relation between the two nodes.",
        ],
        positive_proxy_pairs=len(pos_scores),
        negative_proxy_pairs=len(neg_scores),
        selected_threshold=threshold,
        selected_metric="balanced_accuracy_with_f1_tiebreak",
        positive_distribution=_distribution(pos_scores),
        negative_distribution=_distribution(neg_scores),
        metrics=metrics,
        notes=notes,
        diagnostics={
            "embedding_warmup": embedding_diag,
            "embedding_warmup_nodes": len(nodes),
            "positive_proxy_candidates": len(positives),
            "negative_proxy_candidates": len(negatives),
        },
    )
    setattr(llm_client, cache_attr, report)
    _write_report(cfg, report)
    return report


def _apply_topk_and_budget(scored_pairs: list[tuple[float, str, str]], topk_per_node: int, max_pairs: int) -> tuple[list[tuple[float, str, str]], dict[str, int], list[tuple[float, str, str]], list[tuple[float, str, str]]]:
    if topk_per_node <= 0 and max_pairs <= 0:
        return scored_pairs, {
            "topk_filtered_out": 0,
            "budget_truncated_after_scoring": 0,
            "topk_per_node_limit": topk_per_node,
            "max_pairs_limit": max_pairs,
        }, [], []
    out: list[tuple[float, str, str]] = []
    counts: dict[str, int] = {}
    topk_filtered_out = 0
    budget_truncated_after_scoring = 0
    topk_rejected: list[tuple[float, str, str]] = []
    budget_rejected: list[tuple[float, str, str]] = []
    for idx, (sim, a_uid, b_uid) in enumerate(scored_pairs):
        if max_pairs > 0 and len(out) >= max_pairs:
            budget_truncated_after_scoring = len(scored_pairs) - idx
            budget_rejected.extend(scored_pairs[idx:])
            break
        if topk_per_node > 0 and (counts.get(a_uid, 0) >= topk_per_node or counts.get(b_uid, 0) >= topk_per_node):
            topk_filtered_out += 1
            topk_rejected.append((sim, a_uid, b_uid))
            continue
        out.append((sim, a_uid, b_uid))
        counts[a_uid] = counts.get(a_uid, 0) + 1
        counts[b_uid] = counts.get(b_uid, 0) + 1
    return out, {
        "topk_filtered_out": topk_filtered_out,
        "budget_truncated_after_scoring": budget_truncated_after_scoring,
        "topk_per_node_limit": topk_per_node,
        "max_pairs_limit": max_pairs,
    }, topk_rejected, budget_rejected




def _build_non_anchor_relation_pair_map(graph: KnowledgeGraph) -> dict[tuple[str, str], list[str]]:
    """Fast pair -> relation-types index for existing semantic relations."""
    out: dict[tuple[str, str], set[str]] = defaultdict(set)
    for rel in graph.relations.values():
        if rel.rel_type in ANCHOR_REL_TYPES:
            continue
        out[_pair_key(rel.start_uid, rel.end_uid)].add(rel.rel_type)
    return {key: sorted(vals) for key, vals in out.items()}


def _non_anchor_relation_pair_keys(graph: KnowledgeGraph) -> set[tuple[str, str]]:
    """Backward-compatible fast O(1) pair lookup for existing semantic relations."""
    return set(_build_non_anchor_relation_pair_map(graph).keys())


def _build_non_anchor_neighbor_summary_map(graph: KnowledgeGraph, limit: int = 8) -> dict[str, list[str]]:
    """Precompute compact non-anchor neighbor summaries for all nodes.

    This replaces repeated per-node scans over graph.relations during candidate
    and residual payload materialization. It is label-agnostic and preserves the
    original first-seen relation order up to `limit` neighbors per node.
    """
    out: dict[str, list[str]] = defaultdict(list)
    for rel in graph.relations.values():
        if rel.rel_type in ANCHOR_REL_TYPES:
            continue
        if rel.start_uid in graph.nodes and rel.end_uid in graph.nodes:
            if len(out[rel.start_uid]) < limit:
                nbr = graph.nodes[rel.end_uid]
                out[rel.start_uid].append(f"{rel.rel_type} -> {nbr.kind}:{nbr.name}")
            if len(out[rel.end_uid]) < limit:
                nbr = graph.nodes[rel.start_uid]
                out[rel.end_uid].append(f"{nbr.kind}:{nbr.name} -> {rel.rel_type}")
    return dict(out)

def _pair_key_str(pair_key: tuple[str, str]) -> str:
    return "||".join(_pair_key(pair_key[0], pair_key[1]))


def _mad(values: list[float], center: float) -> float:
    if not values:
        return 0.0
    deviations = sorted(abs(v - center) for v in values)
    return deviations[len(deviations) // 2]


def _entry_section_scope(a: GraphNode, b: GraphNode) -> str:
    a_sections = set(_node_section_uids(a))
    b_sections = set(_node_section_uids(b))
    if a_sections and b_sections and a_sections.isdisjoint(b_sections):
        return "cross_section_bridge"
    if a_sections and b_sections:
        return "intra_section"
    return "unanchored"


def _anchor_strength(node: GraphNode) -> float:
    props = node.properties or {}
    sections = _listify(props.get("source_section_uid"))
    chunks = _listify(props.get("source_chunk_uid"))
    score = 0.0
    if sections:
        score += 0.5
    if chunks:
        score += 0.5
    return min(1.0, score)


def _generic_evidence_score(
    sim: float,
    a: GraphNode,
    b: GraphNode,
    *,
    pair_channels: dict[str, list[str]] | None = None,
) -> float:
    """Label-agnostic evidence score.

    It deliberately avoids kind/label-specific bonuses. It only uses current
    pair evidence: embedding similarity, lexical overlap, provenance anchors,
    section scope, and how many generic candidate channels independently found
    the pair.
    """
    key = _pair_key_str(_pair_key(a.uid, b.uid))
    channels = (pair_channels or {}).get(key, [])
    lexical = _lexical_overlap(a, b)
    anchor = min(_anchor_strength(a), _anchor_strength(b))
    scope = _entry_section_scope(a, b)
    scope_signal = 0.0
    if scope == "intra_section":
        scope_signal = 0.03
    elif scope == "cross_section_bridge":
        scope_signal = 0.015
    channel_signal = min(0.06, 0.02 * len(set(channels)))
    return float(sim) + 0.08 * float(lexical) + 0.03 * float(anchor) + scope_signal + channel_signal


def _compute_local_scores(entries: list[FrontierEntry]) -> None:
    by_node: dict[str, list[float]] = defaultdict(list)
    for e in entries:
        if e.evidence_score is None:
            continue
        by_node[e.a_uid].append(float(e.evidence_score))
        by_node[e.b_uid].append(float(e.evidence_score))
    stats: dict[str, tuple[float, float]] = {}
    for uid, scores in by_node.items():
        vals = sorted(scores)
        center = vals[len(vals) // 2]
        spread = _mad(vals, center)
        if spread <= 1e-9:
            # Fallback to a distribution scale when all local scores are tight.
            q1 = vals[int((len(vals) - 1) * 0.25)]
            q3 = vals[int((len(vals) - 1) * 0.75)]
            spread = max(1e-6, (q3 - q1) / 1.349) if q3 > q1 else 1e-6
        stats[uid] = (center, spread)
    for e in entries:
        if e.evidence_score is None:
            e.local_score = 0.0
            continue
        ca, sa = stats.get(e.a_uid, (float(e.evidence_score), 1.0))
        cb, sb = stats.get(e.b_uid, (float(e.evidence_score), 1.0))
        za = (float(e.evidence_score) - ca) / max(sa, 1e-6)
        zb = (float(e.evidence_score) - cb) / max(sb, 1e-6)
        e.local_score = min(za, zb)


def _effective_candidate_degrees(entries: list[FrontierEntry]) -> dict[str, float]:
    by_node: dict[str, list[float]] = defaultdict(list)
    for e in entries:
        if e.evidence_score is None:
            continue
        by_node[e.a_uid].append(float(e.evidence_score))
        by_node[e.b_uid].append(float(e.evidence_score))
    out: dict[str, float] = {}
    for uid, scores in by_node.items():
        if not scores:
            out[uid] = 1.0
            continue
        m = max(scores)
        exps = [math.exp(max(-50.0, s - m)) for s in scores]
        total = sum(exps) or 1.0
        probs = [x / total for x in exps]
        entropy = -sum(p * math.log(max(p, 1e-12)) for p in probs)
        out[uid] = max(1.0, math.exp(entropy))
    return out


def _schedule_frontier_entries(
    entries: list[FrontierEntry],
    max_pairs: int,
    cfg: DemoConfig,
) -> tuple[list[FrontierEntry], list[FrontierEntry], dict[str, int | float | str]]:
    """Select a judge batch without hard top-k or label-specific rules."""
    if not entries:
        return [], [], {
            "scheduler_mode": getattr(cfg, "global_candidate_scheduler", "adaptive_frontier"),
            "scheduler_input_entries": 0,
            "scheduler_selected": 0,
            "scheduler_delayed": 0,
        }
    mode = str(getattr(cfg, "global_candidate_scheduler", "adaptive_frontier") or "adaptive_frontier")
    if mode == "legacy_topk":
        # This path should only be used as a rollback/debug option. It is not
        # called by the new main prescored-frontier path.
        ranked = sorted(entries, key=lambda e: float(e.evidence_score or e.similarity or 0.0), reverse=True)
        selected = ranked[:max_pairs] if max_pairs > 0 else ranked
        delayed = ranked[len(selected):]
        return selected, delayed, {
            "scheduler_mode": "legacy_topk_compat",
            "scheduler_input_entries": len(entries),
            "scheduler_selected": len(selected),
            "scheduler_delayed": len(delayed),
        }

    _compute_local_scores(entries)
    eff_degree = _effective_candidate_degrees(entries)
    scores = [float(e.evidence_score or e.similarity or 0.0) for e in entries]
    if scores:
        q1 = float(np.quantile(scores, 0.25))
        q3 = float(np.quantile(scores, 0.75))
        iqr = max(1e-6, q3 - q1)
    else:
        iqr = 1.0
    local_scale = 0.04 * iqr if bool(getattr(cfg, "global_scheduler_use_local_scaling", True)) else 0.0
    degree_scale = 0.25 * iqr if bool(getattr(cfg, "global_scheduler_use_soft_degree", True)) else 0.0
    mmr_enabled = bool(getattr(cfg, "global_scheduler_use_mmr", True))

    base_ranked = sorted(
        entries,
        key=lambda e: (float(e.evidence_score or e.similarity or 0.0) + local_scale * float(e.local_score or 0.0)),
        reverse=True,
    )
    if max_pairs <= 0:
        active_limit = len(base_ranked)
        target = len(base_ranked)
    else:
        target = max_pairs
        active_limit = min(
            len(base_ranked),
            max(max_pairs, max_pairs * int(getattr(cfg, "global_scheduler_active_pool_factor", 5))),
            max(max_pairs, int(getattr(cfg, "global_scheduler_active_pool_max", 8000))),
        )
    active = base_ranked[:active_limit]

    selected: list[FrontierEntry] = []
    selected_nodes: set[str] = set()
    selected_channels: set[str] = set()
    selected_scopes: set[str] = set()
    node_counts: dict[str, int] = defaultdict(int)
    adjusted_rows: list[tuple[float, FrontierEntry]] = []
    for e in active:
        base = float(e.evidence_score or e.similarity or 0.0) + local_scale * float(e.local_score or 0.0)
        degree_penalty = 0.0
        if degree_scale > 0.0:
            degree_penalty = degree_scale * (
                math.log1p(node_counts.get(e.a_uid, 0) / max(1.0, eff_degree.get(e.a_uid, 1.0)))
                + math.log1p(node_counts.get(e.b_uid, 0) / max(1.0, eff_degree.get(e.b_uid, 1.0)))
            )
        redundancy_penalty = 0.0
        coverage_gain = 0.0
        if mmr_enabled:
            if e.a_uid in selected_nodes or e.b_uid in selected_nodes:
                redundancy_penalty += 0.20 * iqr
            chs = set(e.channels or ())
            if chs and chs.issubset(selected_channels):
                redundancy_penalty += 0.08 * iqr
            if e.section_scope and e.section_scope in selected_scopes:
                redundancy_penalty += 0.05 * iqr
            if chs and not chs.issubset(selected_channels):
                coverage_gain += 0.10 * iqr
            if e.section_scope and e.section_scope not in selected_scopes:
                coverage_gain += 0.06 * iqr
        adjusted = base - degree_penalty - redundancy_penalty + coverage_gain
        e.adjusted_score = adjusted
        adjusted_rows.append((adjusted, e))
        # Greedy state update on a provisional ranking. This keeps the selector
        # O(active_pool log active_pool) rather than O(batch * active_pool).
        if len(selected) < target:
            selected.append(e)
            selected_nodes.update([e.a_uid, e.b_uid])
            selected_channels.update(e.channels or ())
            if e.section_scope:
                selected_scopes.add(e.section_scope)
            node_counts[e.a_uid] += 1
            node_counts[e.b_uid] += 1

    # Re-rank the active pool by adjusted score after the provisional pass.
    adjusted_rows.sort(key=lambda row: row[0], reverse=True)
    selected = [e for _, e in adjusted_rows[:target]]
    selected_keys = {e.pair_key for e in selected}
    delayed = [e for _, e in adjusted_rows[target:]] + [e for e in base_ranked[active_limit:] if e.pair_key not in selected_keys]
    for e in selected:
        e.status = "queued"
    for e in delayed:
        if e.status in {"unjudged", "scheduler_delayed"}:
            e.status = "scheduler_delayed"
    return selected, delayed, {
        "scheduler_mode": mode,
        "scheduler_input_entries": len(entries),
        "scheduler_active_pool_size": len(active),
        "scheduler_selected": len(selected),
        "scheduler_delayed": len(delayed),
        "scheduler_iqr": iqr,
        "scheduler_local_scale": local_scale,
        "scheduler_degree_scale": degree_scale,
    }


def _get_global_similarity_frontier_cache(llm_client: OpenAILLMClient | None) -> dict | None:
    if llm_client is None:
        return None
    cache = getattr(llm_client, "_global_similarity_frontier_cache", None)
    return cache if isinstance(cache, dict) else None


def _set_global_similarity_frontier_cache(llm_client: OpenAILLMClient | None, payload: dict) -> None:
    if llm_client is None:
        return
    setattr(llm_client, "_global_similarity_frontier_cache", payload)

def _prefilter_pairs(
    nodes: list[GraphNode],
    budget: int,
    block_size_limit: int = 80,
    progress_desc: str | None = None,
    show_progress: bool = False,
) -> tuple[list[tuple[float, str, str]], dict[str, int]]:
    uid_to_node = {n.uid: n for n in nodes}
    by_token: dict[str, list[str]] = {}
    for node in nodes:
        for token in normalized_tokens(node.name):
            by_token.setdefault(token, []).append(node.uid)
    scored: dict[tuple[str, str], float] = {}
    oversize_blocks = 0
    used_blocks = 0
    items = list(by_token.items())
    with create_progress(len(items), desc=(progress_desc or "Pair prefilter"), enabled=show_progress, unit="block") as progress:
        for token, uids in items:
            if len(uids) < 2:
                progress.update(1)
                continue
            if len(uids) > block_size_limit:
                oversize_blocks += 1
                progress.update(1)
                continue
            used_blocks += 1
            for i, a_uid in enumerate(uids):
                a = uid_to_node[a_uid]
                for b_uid in uids[i + 1:]:
                    b = uid_to_node[b_uid]
                    if a_uid == b_uid:
                        continue
                    score = _lexical_overlap(a, b)
                    if score <= 0:
                        continue
                    if a.kind == b.kind:
                        score += 0.05
                    if (a.properties or {}).get("source_section_uid") == (b.properties or {}).get("source_section_uid"):
                        score += 0.03
                    key = tuple(sorted((a_uid, b_uid)))
                    if score > scored.get(key, -1.0):
                        scored[key] = score
            progress.update(1)
    ranked = sorted(((score, a_uid, b_uid) for (a_uid, b_uid), score in scored.items()), reverse=True)
    raw_count = len(ranked)
    sliced = ranked[:budget] if budget > 0 else ranked
    stats = {
        "raw_prefiltered_pairs": raw_count,
        "prefilter_budget_used": budget if budget > 0 else raw_count,
        "budgeted_out_before_embedding": max(0, raw_count - len(sliced)),
        "token_blocks_used": used_blocks,
        "token_blocks_skipped_oversize": oversize_blocks,
        "block_size_limit": block_size_limit,
    }
    return sliced, stats

def _make_capped_pair_heap(cap: int) -> list[tuple[float, str, str]]:
    return [] if cap > 0 else []


def _push_pair_heap(heap: list[tuple[float, str, str]], cap: int, item: tuple[float, str, str]) -> None:
    if cap <= 0:
        return
    if len(heap) < cap:
        heapq.heappush(heap, item)
        return
    if item[0] > heap[0][0]:
        heapq.heapreplace(heap, item)


def _heap_to_desc_list(heap: list[tuple[float, str, str]]) -> list[tuple[float, str, str]]:
    return sorted(heap, reverse=True)


def _format_stage_desc(progress_desc: str | None, suffix: str) -> str:
    base = progress_desc or "Embedding score"
    if "similarity" in base.lower():
        parts = base.rsplit(" ", 1)
        if len(parts) == 2 and parts[1].startswith("[") and parts[1].endswith("]"):
            return f"{suffix} {parts[1]}"
    return suffix


def _build_candidates_from_scored_pairwise(
    graph: KnowledgeGraph,
    uid_to_node: dict[str, GraphNode],
    scored_pairs: list[tuple[float, str, str]],
    vectors: dict[str, list[float]],
    threshold: float | None,
    topk_per_node: int,
    max_pairs: int,
    residual_cap: int = 0,
    progress_desc: str | None = None,
    show_progress: bool = False,
    cfg: DemoConfig | None = None,
    llm_client: OpenAILLMClient | None = None,
    pair_channels: dict[str, list[str]] | None = None,
) -> tuple[list[PairRelationCandidate], dict[str, int | float | None], dict[str, list[dict]]]:
    embed_scored: list[tuple[float, str, str]] = []
    threshold_rejected: list[tuple[float, str, str]] = []
    existing_pair_keys = _non_anchor_relation_pair_keys(graph)
    existing_relation_skipped = 0
    missing_vector_skipped = 0
    threshold_filtered_out = 0
    with create_progress(len(scored_pairs), desc=(progress_desc or "Embedding score"), enabled=show_progress, unit="pair") as progress:
        for lexical_score, a_uid, b_uid in scored_pairs:
            if _pair_key(a_uid, b_uid) in existing_pair_keys:
                existing_relation_skipped += 1
                progress.update(1)
                continue
            if a_uid not in vectors or b_uid not in vectors:
                missing_vector_skipped += 1
                progress.update(1)
                continue
            sim = cosine(vectors[a_uid], vectors[b_uid])
            if threshold is not None and sim < threshold:
                threshold_filtered_out += 1
                threshold_rejected.append((sim, a_uid, b_uid))
                progress.update(1)
                continue
            embed_scored.append((sim, a_uid, b_uid))
            progress.update(1)
    embed_scored.sort(reverse=True)
    pre_topk_count = len(embed_scored)
    embed_scored, filter_stats, topk_rejected, budget_rejected = _apply_topk_and_budget(embed_scored, topk_per_node, max_pairs)
    summary_cache: dict[str, dict] = {}
    neighbor_cache: dict[str, list[str]] = {}
    existing_rel_cache: dict[tuple[str, str], list[str]] = {}
    section_info = _build_section_info(graph)
    node_topics_local = {uid: _node_topics(node) for uid, node in uid_to_node.items()}
    out: list[PairRelationCandidate] = []
    for sim, a_uid, b_uid in embed_scored:
        a = uid_to_node[a_uid]
        b = uid_to_node[b_uid]
        out.append(PairRelationCandidate(
            pair_id=f"{a_uid}||{b_uid}",
            similarity=sim,
            node_a=summarize_node(graph, a, summary_cache=summary_cache, neighbor_cache=neighbor_cache),
            node_b=summarize_node(graph, b, summary_cache=summary_cache, neighbor_cache=neighbor_cache),
            existing_relations=[],
        ))
    threshold_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="threshold_residual", risk_score=(threshold - sim) if threshold is not None else sim)
        for sim, a_uid, b_uid in sorted(threshold_rejected, reverse=True)
    ]
    topk_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="topk_residual", risk_score=sim)
        for sim, a_uid, b_uid in topk_rejected
    ]
    budget_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="budget_residual_after_scoring", risk_score=sim)
        for sim, a_uid, b_uid in budget_rejected
    ]
    residuals = {
        "threshold_residual_pairs": _cap_residual_payloads(
            threshold_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [threshold_residual]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
            cfg=cfg,
            llm_client=llm_client,
            bucket_label="threshold_residual",
            section_info=section_info,
            node_topics=node_topics_local,
            pair_channels=pair_channels,
        ),
        "topk_residual_pairs": _cap_residual_payloads(
            topk_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [topk_residual]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
            cfg=cfg,
            llm_client=llm_client,
            bucket_label="topk_residual",
            section_info=section_info,
            node_topics=node_topics_local,
            pair_channels=pair_channels,
        ),
        "budget_residual_after_scoring_pairs": _cap_residual_payloads(
            budget_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [budget_residual_after_scoring]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
            cfg=cfg,
            llm_client=llm_client,
            bucket_label="budget_residual_after_scoring",
            section_info=section_info,
            node_topics=node_topics_local,
            pair_channels=pair_channels,
        ),
    }
    stats: dict[str, int | float | None] = {
        "existing_relation_skipped": existing_relation_skipped,
        "missing_vector_skipped": missing_vector_skipped,
        "threshold_filtered_out": threshold_filtered_out,
        "embedding_scored_pairs": pre_topk_count,
        **filter_stats,
        "final_pair_count": len(out),
        "threshold_used": threshold,
        "similarity_mode": "pairwise",
    }
    return out, stats, residuals


def _keep_edge_for_node(
    node_uid: str,
    edge_key: tuple[str, str],
    sim: float,
    keep_limit: int,
    node_heaps: dict[str, list[tuple[float, tuple[str, str]]]],
    node_members: dict[str, set[tuple[str, str]]],
    edge_refcount: dict[tuple[str, str], int],
    edge_store: dict[tuple[str, str], tuple[float, str, str]],
    rejected_heap: list[tuple[float, str, str]],
    residual_cap: int,
) -> bool:
    members = node_members[node_uid]
    if edge_key in members:
        return False
    heap = node_heaps[node_uid]
    if keep_limit <= 0:
        return False
    if len(heap) < keep_limit:
        heapq.heappush(heap, (sim, edge_key))
        members.add(edge_key)
        edge_refcount[edge_key] = edge_refcount.get(edge_key, 0) + 1
        return True
    min_sim, min_key = heap[0]
    if sim <= min_sim:
        _push_pair_heap(rejected_heap, residual_cap, (sim, edge_key[0], edge_key[1]))
        return False
    heapq.heapreplace(heap, (sim, edge_key))
    members.add(edge_key)
    edge_refcount[edge_key] = edge_refcount.get(edge_key, 0) + 1
    members.discard(min_key)
    prev = edge_refcount.get(min_key, 0) - 1
    if prev <= 0:
        edge_refcount.pop(min_key, None)
        old = edge_store.pop(min_key, None)
        if old is not None:
            _push_pair_heap(rejected_heap, residual_cap, old)
    else:
        edge_refcount[min_key] = prev
    return True


def _build_candidates_from_scored(
    graph: KnowledgeGraph,
    uid_to_node: dict[str, GraphNode],
    scored_pairs: list[tuple[float, str, str]],
    vectors: dict[str, list[float]],
    threshold: float | None,
    topk_per_node: int,
    max_pairs: int,
    residual_cap: int = 0,
    progress_desc: str | None = None,
    show_progress: bool = False,
    use_blockwise: bool = False,
    cfg: DemoConfig | None = None,
    llm_client: OpenAILLMClient | None = None,
    pair_channels: dict[str, list[str]] | None = None,
) -> tuple[list[PairRelationCandidate], dict[str, int | float | None], dict[str, list[dict]]]:
    if not use_blockwise:
        return _build_candidates_from_scored_pairwise(
            graph, uid_to_node, scored_pairs, vectors, threshold, topk_per_node, max_pairs, residual_cap, progress_desc, show_progress, cfg, llm_client, pair_channels
        )

    vecs_np: dict[str, np.ndarray] = {uid: np.asarray(vec, dtype=np.float32) for uid, vec in vectors.items()}
    existing_pair_keys = _non_anchor_relation_pair_keys(graph)
    existing_relation_skipped = 0
    missing_vector_skipped = 0
    threshold_filtered_out = 0
    threshold_heap: list[tuple[float, str, str]] = []
    retrieval_rejected_heap: list[tuple[float, str, str]] = []
    grouped: dict[str, list[str]] = defaultdict(list)
    with create_progress(len(scored_pairs), desc=_format_stage_desc(progress_desc, "Global similarity prepare"), enabled=show_progress, unit="pair") as prep_progress:
        for _lex, a_uid, b_uid in scored_pairs:
            grouped[a_uid].append(b_uid)
            prep_progress.update(1)
    raw_grouped_pairs = sum(len(v) for v in grouped.values())
    retrieval_keep = max(
        (cfg.global_similarity_min_keep if cfg is not None else 8),
        max(1, topk_per_node) * max(1, (cfg.global_similarity_retrieval_keep_factor if cfg is not None else 3)),
        max(1, topk_per_node) * 2,
    )
    block_cols = max(64, int((cfg.global_similarity_block_cols if cfg is not None else 1024)))
    node_heaps: dict[str, list[tuple[float, tuple[str, str]]]] = defaultdict(list)
    node_members: dict[str, set[tuple[str, str]]] = defaultdict(set)
    edge_refcount: dict[tuple[str, str], int] = {}
    edge_store: dict[tuple[str, str], tuple[float, str, str]] = {}
    prepared_groups: list[tuple[str, np.ndarray, list[str]]] = []
    filtered_directional_pairs = 0
    progress_total = len(grouped)
    with create_progress(progress_total, desc=_format_stage_desc(progress_desc, "Global similarity filter"), enabled=show_progress, unit="node") as filter_progress:
        for a_uid, b_uids in grouped.items():
            if a_uid not in vecs_np:
                missing_vector_skipped += len(b_uids)
                filter_progress.update(1)
                continue
            src_vec = vecs_np[a_uid]
            filtered_b: list[str] = []
            for b_uid in b_uids:
                if _pair_key(a_uid, b_uid) in existing_pair_keys:
                    existing_relation_skipped += 1
                    continue
                if b_uid not in vecs_np:
                    missing_vector_skipped += 1
                    continue
                filtered_b.append(b_uid)
            filtered_directional_pairs += len(filtered_b)
            if filtered_b:
                prepared_groups.append((a_uid, src_vec, filtered_b))
            if hasattr(filter_progress, "set_postfix_str"):
                filter_progress.set_postfix_str(f"keep={filtered_directional_pairs}")
            filter_progress.update(1)

    progress_total = len(prepared_groups)
    with create_progress(progress_total, desc=(progress_desc or "Embedding score"), enabled=show_progress, unit="node") as progress:
        for a_uid, src_vec, filtered_b in prepared_groups:
            for offset in range(0, len(filtered_b), block_cols):
                block_uids = filtered_b[offset: offset + block_cols]
                block_mat = np.stack([vecs_np[uid] for uid in block_uids], axis=0)
                sims = block_mat @ src_vec
                for sim, b_uid in zip(sims.tolist(), block_uids):
                    edge_key = tuple(sorted((a_uid, b_uid)))
                    if threshold is not None and sim < threshold:
                        threshold_filtered_out += 1
                        _push_pair_heap(threshold_heap, residual_cap, (sim, edge_key[0], edge_key[1]))
                        continue
                    edge_store[edge_key] = (sim, edge_key[0], edge_key[1])
                    _keep_edge_for_node(a_uid, edge_key, sim, retrieval_keep, node_heaps, node_members, edge_refcount, edge_store, retrieval_rejected_heap, residual_cap)
                    _keep_edge_for_node(b_uid, edge_key, sim, retrieval_keep, node_heaps, node_members, edge_refcount, edge_store, retrieval_rejected_heap, residual_cap)
            if hasattr(progress, "set_postfix_str"):
                progress.set_postfix_str(f"cand={len(filtered_b)} kept={len(edge_store)}")
            progress.update(1)

    retrieval_edges = sorted(edge_store.values(), reverse=True)
    pre_topk_count = len(retrieval_edges)
    retrieval_edges, filter_stats, topk_rejected, budget_rejected = _apply_topk_and_budget(retrieval_edges, topk_per_node, max_pairs)
    summary_cache: dict[str, dict] = {}
    neighbor_cache: dict[str, list[str]] = {}
    existing_rel_cache: dict[tuple[str, str], list[str]] = {}
    out: list[PairRelationCandidate] = []
    for sim, a_uid, b_uid in retrieval_edges:
        a = uid_to_node[a_uid]
        b = uid_to_node[b_uid]
        out.append(PairRelationCandidate(
            pair_id=f"{a_uid}||{b_uid}",
            similarity=sim,
            node_a=summarize_node(graph, a, summary_cache=summary_cache, neighbor_cache=neighbor_cache),
            node_b=summarize_node(graph, b, summary_cache=summary_cache, neighbor_cache=neighbor_cache),
            existing_relations=[],
        ))
    threshold_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="threshold_residual", risk_score=(threshold - sim) if threshold is not None else sim)
        for sim, a_uid, b_uid in _heap_to_desc_list(threshold_heap)
    ]
    topk_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="topk_residual", risk_score=sim)
        for sim, a_uid, b_uid in _heap_to_desc_list(retrieval_rejected_heap) + topk_rejected
    ]
    budget_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="budget_residual_after_scoring", risk_score=sim)
        for sim, a_uid, b_uid in budget_rejected
    ]
    residuals = {
        "threshold_residual_pairs": _cap_residual_payloads(
            threshold_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [threshold_residual]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
        ),
        "topk_residual_pairs": _cap_residual_payloads(
            topk_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [topk_residual]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
        ),
        "budget_residual_after_scoring_pairs": _cap_residual_payloads(
            budget_stubs,
            residual_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=show_progress,
            progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [budget_residual_after_scoring]"),
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
        ),
    }
    stats: dict[str, int | float | None] = {
        "grouped_source_nodes": len(grouped),
        "prepared_source_nodes": len(prepared_groups),
        "raw_grouped_pairs": raw_grouped_pairs,
        "filtered_directional_pairs": filtered_directional_pairs,
        "existing_relation_skipped": existing_relation_skipped,
        "missing_vector_skipped": missing_vector_skipped,
        "threshold_filtered_out": threshold_filtered_out,
        "embedding_scored_pairs": pre_topk_count,
        "retrieval_keep_per_node": retrieval_keep,
        **filter_stats,
        "final_pair_count": len(out),
        "threshold_used": threshold,
        "similarity_mode": "blockwise_retrieval",
    }
    return out, stats, residuals


def select_local_relation_candidates(graph: KnowledgeGraph, llm_client: OpenAILLMClient | None, cfg: DemoConfig, label: str = "local") -> list[PairRelationCandidate]:
    if llm_client is None or not cfg.enable_local_relation_judge:
        return []
    nodes = [n for n in graph.nodes.values() if is_eligible(n)]
    if len(nodes) < 2:
        return []
    uid_to_node = {n.uid: n for n in nodes}
    prefiltered_all, pre_stats = _prefilter_pairs(nodes, 0, progress_desc=f"Local prefilter [{label}]", show_progress=cfg.show_progress)
    raw_prefiltered = pre_stats["raw_prefiltered_pairs"]
    final_budget, final_budget_policy = _adaptive_final_pair_budget("local", cfg, len(nodes), raw_prefiltered)
    pre_budget, pre_budget_policy = _adaptive_prefilter_budget("local", cfg, len(nodes), raw_prefiltered, final_budget)
    prefiltered = prefiltered_all[:pre_budget] if pre_budget > 0 else prefiltered_all
    budget_residual_prefilter = prefiltered_all[len(prefiltered):]
    if not prefiltered:
        report = CalibrationReport(
            scope="local",
            label=label,
            embedding_model=cfg.embedding_model,
            embedding_dimensions=(cfg.embedding_dimensions or None),
            distance_metric="cosine",
            calibration_mode="reuse_global_or_rank_only",
            sources=METHOD_SOURCES,
            positive_proxy_definition=[],
            negative_proxy_definition=[],
            positive_proxy_pairs=0,
            negative_proxy_pairs=0,
            selected_threshold=getattr(getattr(llm_client, "_global_similarity_calibration", None), "selected_threshold", None),
            selected_metric="reuse_global_threshold_if_available",
            positive_distribution=_distribution([]),
            negative_distribution=_distribution([]),
            metrics=ThresholdMetrics(None, None, None, None, None, None, 0, 0),
            notes=["No lexical candidate pairs survived local prefiltering."],
            selected_candidate_pairs=0,
            diagnostics={
                "eligible_nodes": len(nodes),
                **pre_stats,
                "candidate_budget_policy": pre_budget_policy,
                "candidate_budget_used": pre_budget,
                "final_pair_budget_policy": final_budget_policy,
                "final_pair_budget_used": final_budget,
                "raw_selected_candidates": 0,
                "budgeted_out_before_embedding": raw_prefiltered,
            },
        )
        _write_report(cfg, report)
        setattr(llm_client, "_last_local_candidate_report", report)
        return []
    needed_nodes = [uid_to_node[uid] for uid in {uid for _, a_uid, b_uid in prefiltered for uid in (a_uid, b_uid)}]
    vectors = _embed_needed_nodes(needed_nodes, llm_client, cfg, progress_desc=f"Local candidate embed [{label}]", show_progress=cfg.show_progress)
    threshold = getattr(getattr(llm_client, "_global_similarity_calibration", None), "selected_threshold", None)
    selected, cand_stats, residuals = _build_candidates_from_scored(
        graph,
        uid_to_node,
        prefiltered,
        vectors,
        threshold,
        cfg.local_relation_topk_per_node,
        final_budget,
        cfg.omission_audit_residual_pool_cap,
        progress_desc=f"Local similarity scoring [{label}]",
        show_progress=cfg.show_progress,
    )
    report = CalibrationReport(
        scope="local",
        label=label,
        embedding_model=cfg.embedding_model,
        embedding_dimensions=(cfg.embedding_dimensions or None),
        distance_metric="cosine",
        calibration_mode="reuse_global_or_rank_only",
        sources=METHOD_SOURCES,
        positive_proxy_definition=[],
        negative_proxy_definition=[],
        positive_proxy_pairs=0,
        negative_proxy_pairs=0,
        selected_threshold=threshold,
        selected_metric="reuse_global_threshold_if_available",
        positive_distribution=_distribution([]),
        negative_distribution=_distribution([]),
        metrics=ThresholdMetrics(threshold, None, None, None, None, None, 0, 0),
        notes=["Local candidate selection does not calibrate a new threshold.", "Candidates are prefiltered lexically and ranked by embedding similarity."],
        selected_candidate_pairs=len(selected),
        diagnostics={
            "eligible_nodes": len(nodes),
            **pre_stats,
            "candidate_budget_policy": pre_budget_policy,
            "candidate_budget_used": pre_budget,
            "final_pair_budget_policy": final_budget_policy,
            "final_pair_budget_used": final_budget,
            "unique_embedded_nodes": len(needed_nodes),
            **cand_stats,
            "raw_selected_candidates": len(selected),
        },
    )
    _write_report(cfg, report)
    setattr(llm_client, "_last_local_candidate_report", report)
    # Do not materialize the entire local budget residual before capping.
    # Some sections can have a large lexical tail; build lightweight stubs and
    # let _cap_residual_payloads cap first, then summarize only retained pairs.
    summary_cache: dict[str, dict] = {}
    neighbor_cache: dict[str, list[str]] = {}
    existing_rel_cache: dict[tuple[str, str], list[str]] = {}
    budget_residual_stubs = [
        _pair_stub(a_uid, b_uid, lexical_score=score, stage="budget_residual_prefilter", risk_score=score)
        for score, a_uid, b_uid in budget_residual_prefilter
    ]
    setattr(llm_client, "_last_local_candidate_debug", {
        "budget_residual_prefilter_pairs": _cap_residual_payloads(
            budget_residual_stubs,
            cfg.omission_audit_residual_pool_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=cfg.show_progress,
            progress_desc=f"Local residual materialize [budget_residual_prefilter] [{label}]",
            summary_cache=summary_cache,
            neighbor_cache=neighbor_cache,
            existing_rel_cache=existing_rel_cache,
        ),
        **residuals,
    })
    return selected


# ---------------------------------------------------------------------------
# Channelized global candidate compression
# ---------------------------------------------------------------------------

TOPIC_BRIDGES: dict[str, set[str]] = {
    "execution": {"orca", "path", "orcadir", "executable", "startup", "run", "mpirun", "parallel", "serial", "shell"},
    "gbw_restart": {"gbw", "moinp", "moread", "autostart", "restart", "orbital", "orbitals", "orca_plot"},
    "geometry_opt": {"geometry", "optimization", "opt", "imaginary", "frequency", "frequencies", "goat", "constraint", "constraints", "copt", "convergence"},
    "input_syntax": {"input", "syntax", "block", "keyword", "quotes", "xyz", "xyzfile", "coords", "end", "symbols", "file"},
    "basis": {"basis", "aux", "autoaux", "rijk", "rijcosx", "rij", "auxc", "def2", "pople"},
    "memory_disk": {"memory", "maxcore", "disk", "sharing", "output", "tmp"},
    "troubleshoot": {"error", "errors", "warning", "warnings", "problem", "problems", "troubleshooting", "fail", "failure"},
}

BRIDGE_KIND_WHITELIST: set[tuple[str, str]] = {
    tuple(sorted(("ExampleTemplate", "Concept"))),
    tuple(sorted(("ExampleTemplate", "UseCase"))),
    tuple(sorted(("ExampleTemplate", "SyntaxCommand"))),
    tuple(sorted(("ExampleTemplate", "SyntaxOption"))),
    tuple(sorted(("ExampleTemplate", "SyntaxParameter"))),
    tuple(sorted(("TemplateVariable", "SyntaxParameter"))),
    tuple(sorted(("TemplateVariable", "FileType"))),
    tuple(sorted(("TemplateVariable", "EnvironmentVariable"))),
    tuple(sorted(("SyntaxCommand", "UseCase"))),
    tuple(sorted(("SyntaxOption", "UseCase"))),
    tuple(sorted(("SyntaxBlock", "TemplateVariable"))),
    tuple(sorted(("WorkflowStep", "SyntaxCommand"))),
    tuple(sorted(("WorkflowStep", "SyntaxOption"))),
    tuple(sorted(("WorkflowStep", "ExampleTemplate"))),
    tuple(sorted(("Problem", "Solution"))),
    tuple(sorted(("Problem", "Recommendation"))),
}

SPARSE_GLOBAL_KINDS: set[str] = {
    "EnvironmentVariable", "FileType", "SyntaxCommand", "SyntaxPattern",
    "Problem", "Solution", "ExampleTemplate", "TemplateVariable", "UseCase",
    "WorkflowStep", "Program",
}


def _build_near_section_neighbors(section_info: dict[str, dict[str, object]], cfg: DemoConfig) -> dict[str, set[str]]:
    by_chapter: dict[str, list[tuple[int | None, str]]] = defaultdict(list)
    by_header2: dict[str, set[str]] = defaultdict(set)
    for sid, meta in section_info.items():
        chapter = str(meta.get("chapter") or "")
        by_chapter[chapter].append((meta.get("doc_index") if isinstance(meta.get("doc_index"), int) else None, sid))
        h2 = str(meta.get("header_2") or "")
        if h2:
            by_header2[h2].add(sid)
    for chapter, items in by_chapter.items():
        items.sort(key=lambda x: (10**12 if x[0] is None else int(x[0]), x[1]))

    out: dict[str, set[str]] = {}
    max_sections = max(1, int(cfg.global_near_max_sections))
    window = max(0, int(cfg.global_near_section_window))
    for sid, meta in section_info.items():
        scored: dict[str, float] = {}
        chapter = str(meta.get("chapter") or "")
        doc_idx = meta.get("doc_index") if isinstance(meta.get("doc_index"), int) else None
        header2 = str(meta.get("header_2") or "")
        chapter_items = by_chapter.get(chapter, [])
        for other_idx, other_sid in chapter_items:
            if other_sid == sid:
                continue
            if doc_idx is not None and other_idx is not None:
                dist = abs(doc_idx - other_idx)
                if dist <= window:
                    scored[other_sid] = max(scored.get(other_sid, -1.0), 10.0 - float(dist))
        if header2:
            for other_sid in by_header2.get(header2, set()):
                if other_sid == sid:
                    continue
                scored[other_sid] = max(scored.get(other_sid, -1.0), 8.5)
        ranked = sorted(scored.items(), key=lambda kv: (kv[1], kv[0]), reverse=True)[:max_sections]
        out[sid] = {other_sid for other_sid, _ in ranked}
    return out


def _select_bridge_tokens_for_node(tokens: set[str], token_df: dict[str, int], max_tokens: int) -> list[str]:
    if max_tokens <= 0 or len(tokens) <= max_tokens:
        return sorted(tokens)
    ranked = sorted(tokens, key=lambda tok: (token_df.get(tok, 10**9), len(tok), tok))
    return ranked[:max_tokens]


def _stream_ranked_candidates(
    node: GraphNode,
    cand_uids: set[str],
    channel: str,
    cfg: DemoConfig,
    uid_to_node: dict[str, GraphNode],
    section_info: dict[str, dict[str, object]],
    node_topics: dict[str, set[str]],
    bridgeiness_value: float,
    expansion: int,
    residual_cap: int,
    node_meta: dict[str, NodeMeta] | None = None,
) -> tuple[list[tuple[float, str]], list[tuple[float, str]], int, int]:
    keep_heap: list[tuple[float, str]] = []
    residual_heap: list[tuple[float, str]] = []
    channel_raw = 0
    pool_seen = 0
    a_meta = node_meta.get(node.uid) if node_meta else None
    topics = set(a_meta.topics) if a_meta else node_topics.get(node.uid, set())
    node_tokens = set(a_meta.tokens) if a_meta else _candidate_tokens_for_node(node)
    for cand_uid in cand_uids:
        pool_seen += 1
        if cand_uid == node.uid:
            continue
        other = uid_to_node[cand_uid]
        b_meta = node_meta.get(cand_uid) if node_meta else None
        if a_meta and b_meta:
            if not _channel_allows_pair_meta(channel, node, other, a_meta, b_meta, cfg):
                continue
            other_tokens = set(b_meta.tokens)
            other_topics = set(b_meta.topics)
        else:
            if not _channel_allows_pair(channel, node, other, cfg, section_info):
                continue
            other_tokens = _candidate_tokens_for_node(other)
            other_topics = node_topics.get(cand_uid, set())
        if node_tokens or other_tokens:
            lex = len(node_tokens & other_tokens) / max(1, len(node_tokens | other_tokens))
        else:
            lex = 0.0
        if lex <= 0 and not (topics & other_topics):
            continue
        bonus = _channel_bonus_meta(channel, node, other, a_meta, b_meta) if a_meta and b_meta else _channel_bonus(channel, node, other, section_info)
        score = lex + bonus + 0.05 * min(1.0, bridgeiness_value)
        channel_raw += 1
        item = (score, cand_uid)
        if len(keep_heap) < expansion:
            heapq.heappush(keep_heap, item)
            continue
        if score > keep_heap[0][0]:
            popped = heapq.heapreplace(keep_heap, item)
            if residual_cap > 0:
                if len(residual_heap) < residual_cap:
                    heapq.heappush(residual_heap, popped)
                elif popped[0] > residual_heap[0][0]:
                    heapq.heapreplace(residual_heap, popped)
            continue
        if residual_cap > 0:
            if len(residual_heap) < residual_cap:
                heapq.heappush(residual_heap, item)
            elif score > residual_heap[0][0]:
                heapq.heapreplace(residual_heap, item)
    return sorted(keep_heap, reverse=True), sorted(residual_heap, reverse=True), channel_raw, pool_seen


def _build_active_candidate_pool(channel: str, node: GraphNode, cfg: DemoConfig, uid_to_node: dict[str, GraphNode], section_info: dict[str, dict[str, object]], section_nodes: dict[str, set[str]], chapter_nodes: dict[str, set[str]], token_index: dict[str, set[str]], topic_index: dict[str, set[str]], node_tokens: dict[str, set[str]], node_topics: dict[str, set[str]], sparse_sources: set[str], near_section_neighbors: dict[str, set[str]], node_bridge_tokens: dict[str, list[str]], node_meta: dict[str, NodeMeta] | None = None) -> set[str]:
    cand_uids: set[str] = set()
    meta = node_meta.get(node.uid) if node_meta else None
    node_sections = set(meta.section_uids) if meta else set(_node_section_uids(node))
    if channel == "local":
        for sid in node_sections:
            cand_uids.update(section_nodes.get(sid, set()))
        return cand_uids
    if channel == "near":
        for sid in node_sections:
            cand_uids.update(section_nodes.get(sid, set()))
            for nsid in near_section_neighbors.get(sid, set()):
                cand_uids.update(section_nodes.get(nsid, set()))
        for sid in node_sections:
            cand_uids.difference_update(section_nodes.get(sid, set()))
        return cand_uids
    if channel == "bridge":
        topics = meta.topics if meta else node_topics.get(node.uid, set())
        bridge_tokens = meta.bridge_tokens if meta else node_bridge_tokens.get(node.uid, [])
        for topic in topics:
            cand_uids.update(topic_index.get(topic, set()))
        for tok in bridge_tokens:
            cand_uids.update(token_index.get(tok, set()))
        return cand_uids
    if channel == "sparse_global":
        if node.uid not in sparse_sources:
            return set()
        topics = meta.topics if meta else node_topics.get(node.uid, set())
        bridge_tokens = meta.bridge_tokens if meta else node_bridge_tokens.get(node.uid, [])
        for topic in topics:
            cand_uids.update(topic_index.get(topic, set()))
        for tok in bridge_tokens:
            cand_uids.update(token_index.get(tok, set()))
        return cand_uids
    return cand_uids


def _build_channelized_global_pairs(
    graph: KnowledgeGraph,
    nodes: list[GraphNode],
    cfg: DemoConfig,
    *,
    llm_client: OpenAILLMClient | None = None,
    allow_reuse: bool = False,
) -> tuple[list[tuple[float, str, str]], dict[str, object], dict[str, list[dict]]]:
    uid_to_node = {n.uid: n for n in nodes}
    reuse_signature = _global_shortlist_frontier_signature(nodes, cfg)
    if allow_reuse:
        cache = _get_shortlist_frontier_cache(llm_client)
        if cache and cache.get('signature') == reuse_signature:
            diagnostics = copy.deepcopy(cache.get('diagnostics') or {})
            diagnostics['shortlist_frontier_reused'] = True
            diagnostics['shortlist_frontier_signature'] = reuse_signature
            return (
                copy.deepcopy(cache.get('merged_pairs') or []),
                diagnostics,
                copy.deepcopy(cache.get('debug_payload') or {}),
            )
    section_info = _build_section_info(graph)
    near_section_neighbors = _build_near_section_neighbors(section_info, cfg)
    section_nodes: dict[str, set[str]] = defaultdict(set)
    chapter_nodes: dict[str, set[str]] = defaultdict(set)
    raw_token_index: dict[str, set[str]] = defaultdict(set)
    token_index: dict[str, set[str]] = defaultdict(set)
    topic_index: dict[str, set[str]] = defaultdict(set)
    node_tokens: dict[str, set[str]] = {}
    node_topics: dict[str, set[str]] = {}

    for node in nodes:
        for sid in _node_section_uids(node):
            section_nodes[sid].add(node.uid)
        for chapter in _node_chapters(node, section_info):
            chapter_nodes[chapter].add(node.uid)
        toks = _candidate_tokens_for_node(node)
        node_tokens[node.uid] = toks
        for tok in toks:
            raw_token_index[tok].add(node.uid)
        topics = _node_topics(node)
        node_topics[node.uid] = topics
        for topic in topics:
            topic_index[topic].add(node.uid)

    total_nodes = max(1, len(nodes))
    token_df = {tok: len(members) for tok, members in raw_token_index.items()}
    max_df_count = min(cfg.global_bridge_max_token_df_count, max(10, int(total_nodes * cfg.global_bridge_max_token_df_ratio)))
    for tok, members in raw_token_index.items():
        if len(members) <= max_df_count:
            token_index[tok] = members

    node_bridge_tokens = {
        node.uid: _select_bridge_tokens_for_node(
            {tok for tok in node_tokens[node.uid] if tok in token_index},
            token_df,
            cfg.global_bridge_tokens_per_node,
        )
        for node in nodes
    }

    bridgeiness = {node.uid: _node_bridgeiness(node, section_info, node_topics, token_df, node_tokens, total_nodes) for node in nodes}
    sorted_bridge = sorted(bridgeiness.values())
    if sorted_bridge:
        idx = max(0, min(len(sorted_bridge)-1, int((len(sorted_bridge)-1) * cfg.global_sparse_source_percentile)))
        sparse_threshold = sorted_bridge[idx]
    else:
        sparse_threshold = 1.0
    sparse_sources = {uid for uid, value in bridgeiness.items() if value >= sparse_threshold and value > 0.0}
    node_meta = _build_node_meta_cache(nodes, section_info, node_tokens, node_topics, node_bridge_tokens, bridgeiness)

    merged_scores: dict[tuple[str, str], float] = {}
    merged_channels: dict[tuple[str, str], set[str]] = defaultdict(set)
    channel_stats: dict[str, dict[str, int | float | dict | list]] = {}
    residual_cap = max(0, int(cfg.omission_audit_residual_pool_cap))
    # Keep only the highest-risk residual stubs needed for omission/debug payloads.
    # This preserves audit semantics while avoiding a 10M+ pair residual list.
    budget_residual_heap: list[tuple[float, str, str]] = []
    residual_seen = 0
    specs = _iter_channel_specs(cfg)
    for spec in specs:
        channel_start = time.perf_counter()
        channel = str(spec["name"])
        base_topk = int(spec["topk"])
        mutual = bool(spec["mutual"])
        directional: dict[str, list[tuple[float, str]]] = {}
        channel_raw = 0
        channel_selected = 0
        adaptive_sum = 0
        pool_sizes: list[int] = []
        eligible_nodes = 0
        slowest_nodes: list[tuple[float, str, int, int]] = []
        with create_progress(len(nodes), desc=f"Global channel shortlist [{channel}]", enabled=cfg.show_progress, unit="node") as progress:
            for node in nodes:
                node_start = time.perf_counter()
                topk = _adaptive_channel_topk(channel, base_topk, node, bridgeiness.get(node.uid, 0.0), cfg)
                adaptive_sum += topk
                expansion = max(topk, topk * max(1, cfg.global_channel_expansion_factor))
                cand_uids = _build_active_candidate_pool(channel, node, cfg, uid_to_node, section_info, section_nodes, chapter_nodes, token_index, topic_index, node_tokens, node_topics, sparse_sources, near_section_neighbors, node_bridge_tokens, node_meta=node_meta)
                pool_sizes.append(len(cand_uids))
                if cand_uids:
                    eligible_nodes += 1
                ranked, residual_ranked, raw_count, pool_seen = _stream_ranked_candidates(
                    node=node,
                    cand_uids=cand_uids,
                    channel=channel,
                    cfg=cfg,
                    uid_to_node=uid_to_node,
                    section_info=section_info,
                    node_topics=node_topics,
                    bridgeiness_value=bridgeiness.get(node.uid, 0.0),
                    expansion=expansion,
                    residual_cap=residual_cap,
                    node_meta=node_meta,
                )
                channel_raw += raw_count
                directional[node.uid] = ranked
                residual_seen += len(residual_ranked)
                for score, cand_uid in residual_ranked:
                    item = (score, node.uid, cand_uid)
                    if residual_cap <= 0:
                        continue
                    if len(budget_residual_heap) < residual_cap:
                        heapq.heappush(budget_residual_heap, item)
                    elif score > budget_residual_heap[0][0]:
                        heapq.heapreplace(budget_residual_heap, item)
                elapsed_node = time.perf_counter() - node_start
                if len(slowest_nodes) < 8:
                    heapq.heappush(slowest_nodes, (elapsed_node, node.uid, len(cand_uids), raw_count))
                elif elapsed_node > slowest_nodes[0][0]:
                    heapq.heapreplace(slowest_nodes, (elapsed_node, node.uid, len(cand_uids), raw_count))
                progress.update(1)
        for a_uid, ranked in directional.items():
            a_node = uid_to_node[a_uid]
            topk = _adaptive_channel_topk(channel, base_topk, a_node, bridgeiness.get(a_uid, 0.0), cfg)
            selected = ranked[:topk]
            for score, b_uid in selected:
                if mutual:
                    b_node = uid_to_node[b_uid]
                    reverse_topk = _adaptive_channel_topk(channel, base_topk, b_node, bridgeiness.get(b_uid, 0.0), cfg)
                    reverse = {uid for _, uid in directional.get(b_uid, [])[:reverse_topk]}
                    if a_uid not in reverse:
                        continue
                key = tuple(sorted((a_uid, b_uid)))
                if score > merged_scores.get(key, -1.0):
                    merged_scores[key] = score
                merged_channels[key].add(channel)
                channel_selected += 1
        pool_sorted = sorted(pool_sizes)
        def _pct(q: float) -> int:
            if not pool_sorted:
                return 0
            idx = max(0, min(len(pool_sorted) - 1, int((len(pool_sorted) - 1) * q)))
            return int(pool_sorted[idx])
        channel_stats[channel] = {
            "directional_candidates": channel_raw,
            "selected_directional": channel_selected,
            "topk_per_node": base_topk,
            "adaptive_topk_mean": round(adaptive_sum / max(1, len(nodes)), 3),
            "mutual_required": int(mutual),
            "elapsed_sec": round(time.perf_counter() - channel_start, 3),
            "eligible_nodes_with_pool": eligible_nodes,
            "candidate_pool_p50": _pct(0.50),
            "candidate_pool_p95": _pct(0.95),
            "candidate_pool_p99": _pct(0.99),
            "candidate_pool_max": max(pool_sizes) if pool_sizes else 0,
            "slowest_nodes": [
                {"uid": uid, "elapsed_sec": round(elapsed, 4), "pool_size": pool_size, "raw_candidates": raw_count}
                for elapsed, uid, pool_size, raw_count in sorted(slowest_nodes, reverse=True)
            ],
        }
    merged = sorted(((score, a_uid, b_uid) for (a_uid, b_uid), score in merged_scores.items()), reverse=True)
    residual_summary_cache: dict[str, dict] = {}
    residual_neighbor_cache: dict[str, list[str]] = {}
    residual_existing_cache: dict[tuple[str, str], list[str]] = {}
    sorted_budget_residuals = sorted(budget_residual_heap, reverse=True)
    residual_stubs: list[ResidualStub] = []
    with create_progress(len(sorted_budget_residuals), desc="Global residual prepare [budget_residual_prefilter]", enabled=cfg.show_progress, unit="pair") as residual_progress:
        for score, a_uid, b_uid in sorted_budget_residuals:
            if tuple(sorted((a_uid, b_uid))) in merged_scores:
                residual_progress.update(1)
                continue
            residual_stubs.append(_pair_stub(a_uid, b_uid, lexical_score=score, stage="budget_residual_prefilter", risk_score=score))
            residual_progress.update(1)
    residual_payloads = _cap_residual_payloads(
        residual_stubs,
        cfg.omission_audit_residual_pool_cap,
        graph=graph,
        uid_to_node=uid_to_node,
        enabled_progress=cfg.show_progress,
        progress_desc="Global residual materialize [budget_residual_prefilter]",
        summary_cache=residual_summary_cache,
        neighbor_cache=residual_neighbor_cache,
        existing_rel_cache=residual_existing_cache,
    )
    diagnostics: dict[str, object] = {
        "candidate_budget_policy": "channelized(short_range + bridge + sparse_global, adaptive_topk+active_pool+streaming)",
        "candidate_budget_used": len(merged),
        "raw_prefiltered_pairs": len(merged),
        "prefilter_budget_used": len(merged),
        "budgeted_out_before_embedding": 0,
        "channel_stats": channel_stats,
        "channel_pair_counts": {name: stats["selected_directional"] for name, stats in channel_stats.items()},
        "channelized_enabled": True,
        "adaptive_shortlist_enabled": bool(cfg.enable_adaptive_global_shortlist),
        "sparse_source_count": len(sparse_sources),
        "bridge_token_df_cap": max_df_count,
        "near_max_sections": cfg.global_near_max_sections,
        "bridge_tokens_per_node": cfg.global_bridge_tokens_per_node,
        "node_meta_precomputed": True,
        "bounded_residual_heap_enabled": True,
        "budget_residual_prefilter_seen": residual_seen,
        "budget_residual_prefilter_retained": len(sorted_budget_residuals),
        "shortlist_progress_split_by_channel": True,
    }
    debug_payload = {"budget_residual_prefilter_pairs": residual_payloads, "pair_channels": {"||".join(k): sorted(v) for k, v in merged_channels.items()}}
    diagnostics['shortlist_frontier_reused'] = False
    diagnostics['shortlist_frontier_signature'] = reuse_signature
    _set_shortlist_frontier_cache(llm_client, {
        'signature': reuse_signature,
        'merged_pairs': copy.deepcopy(merged),
        'diagnostics': copy.deepcopy(diagnostics),
        'debug_payload': copy.deepcopy(debug_payload),
    })
    return merged, diagnostics, debug_payload


# ---------------------------------------------------------------------------
# Channelized global candidate compression
# ---------------------------------------------------------------------------

TOPIC_BRIDGES: dict[str, set[str]] = {
    "execution": {"orca", "path", "orcadir", "executable", "startup", "run", "mpirun", "parallel", "serial", "shell"},
    "gbw_restart": {"gbw", "moinp", "moread", "autostart", "restart", "orbital", "orbitals", "orca_plot"},
    "geometry_opt": {"geometry", "optimization", "opt", "imaginary", "frequency", "frequencies", "goat", "constraint", "constraints", "copt", "convergence"},
    "input_syntax": {"input", "syntax", "block", "keyword", "quotes", "xyz", "xyzfile", "coords", "end", "symbols", "file"},
    "basis": {"basis", "aux", "autoaux", "rijk", "rijcosx", "rij", "auxc", "def2", "pople"},
    "memory_disk": {"memory", "maxcore", "disk", "sharing", "output", "tmp"},
    "troubleshoot": {"error", "errors", "warning", "warnings", "problem", "problems", "troubleshooting", "fail", "failure"},
}

BRIDGE_KIND_WHITELIST: set[tuple[str, str]] = {
    tuple(sorted(("ExampleTemplate", "Concept"))),
    tuple(sorted(("ExampleTemplate", "UseCase"))),
    tuple(sorted(("ExampleTemplate", "SyntaxCommand"))),
    tuple(sorted(("ExampleTemplate", "SyntaxOption"))),
    tuple(sorted(("ExampleTemplate", "SyntaxParameter"))),
    tuple(sorted(("TemplateVariable", "SyntaxParameter"))),
    tuple(sorted(("TemplateVariable", "FileType"))),
    tuple(sorted(("TemplateVariable", "EnvironmentVariable"))),
    tuple(sorted(("SyntaxCommand", "UseCase"))),
    tuple(sorted(("SyntaxOption", "UseCase"))),
    tuple(sorted(("SyntaxBlock", "TemplateVariable"))),
    tuple(sorted(("WorkflowStep", "SyntaxCommand"))),
    tuple(sorted(("WorkflowStep", "SyntaxOption"))),
    tuple(sorted(("WorkflowStep", "ExampleTemplate"))),
    tuple(sorted(("Problem", "Solution"))),
    tuple(sorted(("Problem", "Recommendation"))),
}

SPARSE_GLOBAL_KINDS: set[str] = {
    "EnvironmentVariable", "FileType", "SyntaxCommand", "SyntaxPattern",
    "Problem", "Solution", "ExampleTemplate", "TemplateVariable", "UseCase",
    "WorkflowStep", "Program",
}


def _listify(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value if v not in (None, "")]
    if isinstance(value, (set, tuple)):
        return [str(v) for v in value if v not in (None, "")]
    if value in (None, ""):
        return []
    return [str(value)]


def _build_section_info(graph: KnowledgeGraph) -> dict[str, dict[str, object]]:
    chunk_doc_index: dict[str, int] = {}
    for node in graph.nodes.values():
        if node.kind == "Chunk":
            idx = (node.properties or {}).get("doc_index")
            if isinstance(idx, int):
                chunk_doc_index[node.uid] = idx
    info: dict[str, dict[str, object]] = {}
    for node in graph.nodes.values():
        if node.kind != "Section":
            continue
        props = node.properties or {}
        info[node.uid] = {
            "section_uid": node.uid,
            "section_name": node.name,
            "chapter": str(props.get("header_1") or ""),
            "header_2": str(props.get("header_2") or ""),
            "header_3": str(props.get("header_3") or ""),
            "doc_index": None,
        }
    for rel in graph.relations.values():
        if rel.rel_type == "HAS_CHUNK" and rel.start_uid in info and rel.end_uid in chunk_doc_index:
            info[rel.start_uid]["doc_index"] = chunk_doc_index[rel.end_uid]
        elif rel.rel_type == "PART_OF" and rel.end_uid in info and rel.start_uid in chunk_doc_index:
            info[rel.end_uid]["doc_index"] = chunk_doc_index[rel.start_uid]
    return info


def _node_section_uids(node: GraphNode) -> list[str]:
    return _listify((node.properties or {}).get("source_section_uid"))


def _node_chunk_uids(node: GraphNode) -> list[str]:
    return _listify((node.properties or {}).get("source_chunk_uid"))


def _node_chapters(node: GraphNode, section_info: dict[str, dict[str, object]]) -> set[str]:
    chapters = set(_listify((node.properties or {}).get("chapter")))
    for sid in _node_section_uids(node):
        chapter = str(section_info.get(sid, {}).get("chapter") or "")
        if chapter:
            chapters.add(chapter)
    return {c for c in chapters if c}


def _node_doc_indices(node: GraphNode, section_info: dict[str, dict[str, object]]) -> set[int]:
    out: set[int] = set()
    for sid in _node_section_uids(node):
        idx = section_info.get(sid, {}).get("doc_index")
        if isinstance(idx, int):
            out.add(idx)
    return out


def _node_header2(node: GraphNode, section_info: dict[str, dict[str, object]]) -> set[str]:
    out: set[str] = set()
    for sid in _node_section_uids(node):
        h2 = str(section_info.get(sid, {}).get("header_2") or "")
        if h2:
            out.add(h2)
    return out


def _node_alias_tokens(node: GraphNode) -> set[str]:
    props = node.properties or {}
    tokens: set[str] = set()
    for alias in _listify(props.get("aliases")):
        tokens.update(normalized_tokens(alias))
    return tokens


def _candidate_tokens_for_node(node: GraphNode) -> set[str]:
    tokens = set(normalized_tokens(node.name))
    tokens.update(_node_alias_tokens(node))
    desc = str((node.properties or {}).get("description") or "")
    for tok in normalized_tokens(desc):
        if len(tok) >= 4 and not tok.isdigit():
            tokens.add(tok)
    return tokens


def _node_topics(node: GraphNode) -> set[str]:
    tokens = _candidate_tokens_for_node(node)
    topics = {topic for topic, vocab in TOPIC_BRIDGES.items() if tokens & vocab}
    return topics


def _min_section_distance(a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]]) -> int | None:
    a_idx = _node_doc_indices(a, section_info)
    b_idx = _node_doc_indices(b, section_info)
    if not a_idx or not b_idx:
        return None
    return min(abs(x - y) for x in a_idx for y in b_idx)


def _same_section(a: GraphNode, b: GraphNode) -> bool:
    return bool(set(_node_section_uids(a)) & set(_node_section_uids(b)))


def _same_chapter(a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]]) -> bool:
    return bool(_node_chapters(a, section_info) & _node_chapters(b, section_info))


def _same_header2(a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]]) -> bool:
    return bool(_node_header2(a, section_info) & _node_header2(b, section_info))


def _bridge_kind_allowed(a: GraphNode, b: GraphNode) -> bool:
    return tuple(sorted((a.kind, b.kind))) in BRIDGE_KIND_WHITELIST


def _sparse_global_allowed(a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]], require_topic_overlap: bool) -> bool:
    if a.kind not in SPARSE_GLOBAL_KINDS or b.kind not in SPARSE_GLOBAL_KINDS:
        return False
    if _same_section(a, b):
        return False
    if require_topic_overlap and not (_node_topics(a) & _node_topics(b)):
        return False
    return True


def _channel_bonus(channel: str, a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]]) -> float:
    bonus = 0.0
    if a.kind == b.kind:
        bonus += 0.05
    if _same_section(a, b):
        bonus += 0.05
    elif _same_chapter(a, b, section_info):
        bonus += 0.03
    if _node_topics(a) & _node_topics(b):
        bonus += 0.06
    if channel == "bridge" and _bridge_kind_allowed(a, b):
        bonus += 0.08
    if channel == "sparse_global":
        bonus += 0.04
    return bonus


def _iter_channel_specs(cfg: DemoConfig) -> list[dict[str, object]]:
    specs: list[dict[str, object]] = []
    if cfg.global_channel_local_topk > 0:
        specs.append({"name": "local", "topk": cfg.global_channel_local_topk, "mutual": cfg.global_channel_local_require_mutual})
    if cfg.global_channel_near_topk > 0:
        specs.append({"name": "near", "topk": cfg.global_channel_near_topk, "mutual": cfg.global_channel_near_require_mutual})
    if cfg.global_channel_bridge_topk > 0:
        specs.append({"name": "bridge", "topk": cfg.global_channel_bridge_topk, "mutual": False})
    if cfg.global_channel_sparse_topk > 0:
        specs.append({"name": "sparse_global", "topk": cfg.global_channel_sparse_topk, "mutual": False})
    return specs


def _channel_allows_pair(channel: str, a: GraphNode, b: GraphNode, cfg: DemoConfig, section_info: dict[str, dict[str, object]]) -> bool:
    if a.uid == b.uid:
        return False
    if channel == "local":
        return _same_section(a, b)
    if channel == "near":
        if _same_section(a, b):
            return False
        if not _same_chapter(a, b, section_info):
            return False
        dist = _min_section_distance(a, b, section_info)
        if dist is not None and dist <= cfg.global_near_section_window:
            return True
        return _same_header2(a, b, section_info)
    if channel == "bridge":
        if not _bridge_kind_allowed(a, b):
            return False
        return _same_chapter(a, b, section_info) or bool(_node_topics(a) & _node_topics(b)) or _same_section(a, b)
    if channel == "sparse_global":
        return _sparse_global_allowed(a, b, section_info, cfg.global_sparse_require_topic_overlap)
    return False


def _node_bridgeiness(node: GraphNode, section_info: dict[str, dict[str, object]], node_topics: dict[str, set[str]], token_df: dict[str, int], node_tokens: dict[str, set[str]], total_nodes: int) -> float:
    section_span = len(set(_node_section_uids(node)))
    family_span = len(set(node.families or []))
    topic_span = len(node_topics.get(node.uid, set()))
    toks = node_tokens.get(node.uid, set())
    avg_df = (sum(token_df.get(tok, 1) for tok in toks) / max(1, len(toks))) if toks else 1.0
    redundancy = avg_df / max(1, total_nodes)
    score = 0.0
    score += min(1.0, math.log1p(section_span) / math.log(4.0)) * 0.45
    score += min(1.0, family_span / 3.0) * 0.25
    score += min(1.0, topic_span / 2.0) * 0.20
    if node.kind in SPARSE_GLOBAL_KINDS:
        score += 0.10
    score -= min(0.20, redundancy)
    return max(0.0, min(1.0, score))


def _adaptive_channel_topk(channel: str, base_topk: int, node: GraphNode, bridgeiness: float, cfg: DemoConfig) -> int:
    if base_topk <= 0:
        return 0
    if not cfg.enable_adaptive_global_shortlist:
        return base_topk
    extra = 0
    if channel == "near":
        if bridgeiness >= 0.55:
            extra += 1
        extra = min(extra, cfg.global_near_topk_extra_cap)
    elif channel == "bridge":
        if bridgeiness >= 0.35:
            extra += 1
        if bridgeiness >= 0.65:
            extra += 1
        extra = min(extra, cfg.global_bridge_topk_extra_cap)
    elif channel == "sparse_global":
        if bridgeiness >= 0.45:
            extra += 1
        if bridgeiness >= 0.75:
            extra += 1
        extra = min(extra, cfg.global_sparse_topk_extra_cap)
    return max(1, base_topk + extra)





def _build_node_meta_cache(
    nodes: list[GraphNode],
    section_info: dict[str, dict[str, object]],
    node_tokens: dict[str, set[str]],
    node_topics: dict[str, set[str]],
    node_bridge_tokens: dict[str, list[str]],
    bridgeiness: dict[str, float],
) -> dict[str, NodeMeta]:
    meta: dict[str, NodeMeta] = {}
    for node in nodes:
        section_uids = tuple(sorted(set(_node_section_uids(node))))
        chunk_uids = tuple(sorted(set(_node_chunk_uids(node))))
        chapters = frozenset(_node_chapters(node, section_info))
        header2 = frozenset(_node_header2(node, section_info))
        doc_indices = frozenset(_node_doc_indices(node, section_info))
        meta[node.uid] = NodeMeta(
            uid=node.uid,
            tokens=frozenset(node_tokens.get(node.uid, set())),
            topics=frozenset(node_topics.get(node.uid, set())),
            section_uids=section_uids,
            chunk_uids=chunk_uids,
            chapters=chapters,
            header2=header2,
            doc_indices=doc_indices,
            bridge_tokens=tuple(node_bridge_tokens.get(node.uid, [])),
            bridgeiness=float(bridgeiness.get(node.uid, 0.0)),
        )
    return meta


def _same_section_meta(a: NodeMeta, b: NodeMeta) -> bool:
    return bool(set(a.section_uids) & set(b.section_uids))


def _same_chapter_meta(a: NodeMeta, b: NodeMeta) -> bool:
    return bool(a.chapters & b.chapters)


def _same_header2_meta(a: NodeMeta, b: NodeMeta) -> bool:
    return bool(a.header2 & b.header2)


def _min_section_distance_meta(a: NodeMeta, b: NodeMeta) -> int | None:
    if not a.doc_indices or not b.doc_indices:
        return None
    return min(abs(x - y) for x in a.doc_indices for y in b.doc_indices)


def _channel_bonus_meta(channel: str, a_node: GraphNode, b_node: GraphNode, a_meta: NodeMeta, b_meta: NodeMeta) -> float:
    bonus = 0.0
    if a_node.kind == b_node.kind:
        bonus += 0.05
    if _same_section_meta(a_meta, b_meta):
        bonus += 0.05
    elif _same_chapter_meta(a_meta, b_meta):
        bonus += 0.03
    if a_meta.topics & b_meta.topics:
        bonus += 0.06
    if channel == "bridge" and _bridge_kind_allowed(a_node, b_node):
        bonus += 0.08
    if channel == "sparse_global":
        bonus += 0.04
    return bonus


def _channel_allows_pair_meta(channel: str, a_node: GraphNode, b_node: GraphNode, a_meta: NodeMeta, b_meta: NodeMeta, cfg: DemoConfig) -> bool:
    if a_node.uid == b_node.uid:
        return False
    if channel == "local":
        return _same_section_meta(a_meta, b_meta)
    if channel == "near":
        if _same_section_meta(a_meta, b_meta):
            return False
        if not _same_chapter_meta(a_meta, b_meta):
            return False
        dist = _min_section_distance_meta(a_meta, b_meta)
        if dist is not None and dist <= cfg.global_near_section_window:
            return True
        return _same_header2_meta(a_meta, b_meta)
    if channel == "bridge":
        if not _bridge_kind_allowed(a_node, b_node):
            return False
        return _same_chapter_meta(a_meta, b_meta) or bool(a_meta.topics & b_meta.topics) or _same_section_meta(a_meta, b_meta)
    if channel == "sparse_global":
        if a_node.kind not in SPARSE_GLOBAL_KINDS or b_node.kind not in SPARSE_GLOBAL_KINDS:
            return False
        if _same_section_meta(a_meta, b_meta):
            return False
        if cfg.global_sparse_require_topic_overlap and not (a_meta.topics & b_meta.topics):
            return False
        return True
    return False


def _pair_key(a_uid: str, b_uid: str) -> tuple[str, str]:
    return tuple(sorted((str(a_uid), str(b_uid))))


def _shortlist_config_signature(cfg: DemoConfig) -> tuple:
    return (
        bool(cfg.enable_channelized_global_candidates),
        bool(cfg.enable_adaptive_global_shortlist),
        int(cfg.global_near_section_window),
        int(cfg.global_near_max_sections),
        int(cfg.global_bridge_tokens_per_node),
        float(cfg.global_bridge_max_token_df_ratio),
        int(cfg.global_bridge_max_token_df_count),
        float(cfg.global_sparse_source_percentile),
        int(cfg.global_channel_local_topk),
        int(cfg.global_channel_near_topk),
        int(cfg.global_channel_bridge_topk),
        int(cfg.global_channel_sparse_topk),
        int(cfg.global_channel_expansion_factor),
        bool(cfg.global_channel_local_require_mutual),
        bool(cfg.global_channel_near_require_mutual),
        bool(cfg.global_sparse_require_topic_overlap),
    )


def _node_shortlist_signature(node: GraphNode) -> tuple:
    props = node.properties or {}
    raw_sections = props.get('source_section_uid', [])
    if isinstance(raw_sections, list):
        section_uids = tuple(sorted(str(x) for x in raw_sections if x))
    elif raw_sections:
        section_uids = (str(raw_sections),)
    else:
        section_uids = tuple()
    aliases = tuple(sorted(str(x) for x in _listify(props.get('aliases')) if x))
    families = tuple(sorted(str(x) for x in (node.families or [])))
    return (
        str(node.uid),
        str(node.kind),
        normalize_lower(str(node.name)),
        families,
        section_uids,
        normalize_lower(str(props.get('description', '') or '')),
        aliases,
    )


def _global_shortlist_frontier_signature(nodes: list[GraphNode], cfg: DemoConfig) -> str:
    h = hashlib.sha1()
    h.update(repr(_shortlist_config_signature(cfg)).encode('utf-8'))
    for node in sorted(nodes, key=lambda n: str(n.uid)):
        h.update(repr(_node_shortlist_signature(node)).encode('utf-8'))
    return h.hexdigest()


def _get_shortlist_frontier_cache(llm_client: OpenAILLMClient | None) -> dict | None:
    if llm_client is None:
        return None
    cache = getattr(llm_client, '_global_shortlist_frontier_cache', None)
    return cache if isinstance(cache, dict) else None


def _set_shortlist_frontier_cache(llm_client: OpenAILLMClient | None, payload: dict) -> None:
    if llm_client is None:
        return
    setattr(llm_client, '_global_shortlist_frontier_cache', payload)


def _global_similarity_static_signature(frontier_signature: str, budgeted_pairs: list[tuple[float, str, str]], cfg: DemoConfig, threshold: float | None) -> str:
    h = hashlib.sha1()
    h.update(str(frontier_signature).encode("utf-8"))
    h.update(str(cfg.embedding_model).encode("utf-8"))
    h.update(str(cfg.embedding_dimensions).encode("utf-8"))
    h.update(str(bool(cfg.enable_blockwise_global_similarity)).encode("utf-8"))
    h.update(str(int(cfg.global_similarity_block_cols)).encode("utf-8"))
    h.update(str(threshold).encode("utf-8"))
    for _score, a_uid, b_uid in budgeted_pairs:
        h.update(f"{a_uid}||{b_uid}".encode("utf-8"))
    return h.hexdigest()


def _get_global_similarity_static_cache(llm_client: OpenAILLMClient | None) -> dict | None:
    if llm_client is None:
        return None
    cache = getattr(llm_client, '_global_similarity_static_cache', None)
    return cache if isinstance(cache, dict) else None


def _set_global_similarity_static_cache(llm_client: OpenAILLMClient | None, payload: dict) -> None:
    if llm_client is None:
        return
    setattr(llm_client, '_global_similarity_static_cache', payload)


def _score_pairs_blockwise_static(
    scored_pairs: list[tuple[float, str, str]],
    vectors: dict[str, list[float]],
    cfg: DemoConfig,
    *,
    progress_desc: str | None = None,
    show_progress: bool = False,
) -> tuple[list[tuple[float, str, str]], dict[str, int | float | None]]:
    vecs_np: dict[str, np.ndarray] = {uid: np.asarray(vec, dtype=np.float32) for uid, vec in vectors.items()}
    grouped: dict[str, list[str]] = defaultdict(list)
    missing_vector_skipped = 0
    with create_progress(len(scored_pairs), desc=_format_stage_desc(progress_desc, "Global similarity prepare"), enabled=show_progress, unit="pair") as prep_progress:
        for _lex, a_uid, b_uid in scored_pairs:
            if a_uid not in vecs_np or b_uid not in vecs_np:
                missing_vector_skipped += 1
                prep_progress.update(1)
                continue
            grouped[a_uid].append(b_uid)
            prep_progress.update(1)
    raw_grouped_pairs = sum(len(v) for v in grouped.values())
    block_cols = max(64, int((cfg.global_similarity_block_cols if cfg is not None else 1024)))
    prepared_groups: list[tuple[str, np.ndarray, list[str]]] = []
    filtered_directional_pairs = 0
    with create_progress(len(grouped), desc=_format_stage_desc(progress_desc, "Global similarity static"), enabled=show_progress, unit="node") as static_progress:
        for a_uid, b_uids in grouped.items():
            src_vec = vecs_np[a_uid]
            prepared_groups.append((a_uid, src_vec, b_uids))
            filtered_directional_pairs += len(b_uids)
            if hasattr(static_progress, 'set_postfix_str'):
                static_progress.set_postfix_str(f"pairs={filtered_directional_pairs}")
            static_progress.update(1)
    prescored: list[tuple[float, str, str]] = []
    with create_progress(len(prepared_groups), desc=(progress_desc or "Global similarity static score"), enabled=show_progress, unit="node") as score_progress:
        for a_uid, src_vec, b_uids in prepared_groups:
            for offset in range(0, len(b_uids), block_cols):
                block_uids = b_uids[offset: offset + block_cols]
                block_mat = np.stack([vecs_np[uid] for uid in block_uids], axis=0)
                sims = block_mat @ src_vec
                prescored.extend((float(sim), a_uid, b_uid) for sim, b_uid in zip(sims.tolist(), block_uids))
            if hasattr(score_progress, 'set_postfix_str'):
                score_progress.set_postfix_str(f"scored={len(prescored)}")
            score_progress.update(1)
    stats: dict[str, int | float | None] = {
        'unique_embedded_nodes': len(vecs_np),
        'grouped_source_nodes': len(grouped),
        'prepared_source_nodes': len(prepared_groups),
        'raw_grouped_pairs': raw_grouped_pairs,
        'filtered_directional_pairs': filtered_directional_pairs,
        'missing_vector_skipped': missing_vector_skipped,
        'static_scored_pairs': len(prescored),
    }
    return prescored, stats



def _build_candidates_from_prescored_edges(
    graph: KnowledgeGraph,
    uid_to_node: dict[str, GraphNode],
    prescored_pairs: list[tuple[float, str, str]],
    active_pair_keys: set[tuple[str, str]],
    threshold: float | None,
    topk_per_node: int,
    max_pairs: int,
    residual_cap: int = 0,
    progress_desc: str | None = None,
    show_progress: bool = False,
    pair_channels: dict[str, list[str]] | None = None,
    cfg: DemoConfig | None = None,
    llm_client: OpenAILLMClient | None = None,
    *,
    cache_reused: bool = False,
) -> tuple[list[PairRelationCandidate], dict[str, int | float | None | str | bool], dict[str, list[dict]]]:
    """Build relation candidates from cached/static similarity scores.

    New global main path: no hard per-node top-k. All active, threshold-passing
    pairs enter a frontier and a label-agnostic scheduler chooses the current
    judge batch. Unselected pairs become scheduler_delayed_residual, not
    topk_residual. Existing semantic relations and rejected pairs are handled as
    frontier status, and a fast non-anchor relation pair index avoids the old
    O(pairs * relations) filter.
    """
    index_t0 = time.time()
    non_anchor_pair_map = _build_non_anchor_relation_pair_map(graph)
    relation_pair_keys = set(non_anchor_pair_map.keys())
    neighbor_summary_map = _build_non_anchor_neighbor_summary_map(graph)
    index_build_sec = time.time() - index_t0
    threshold_filtered_out = 0
    existing_relation_skipped = 0
    inactive_pair_skipped = 0
    active_seen = 0
    threshold_heap: list[tuple[float, str, str]] = []

    # Reuse the in-memory frontier if it was created for the same scored pair
    # set and threshold. The signature intentionally ignores rejected-pair
    # filtering so rejected pairs can be updated as status instead of forcing a
    # full frontier rebuild every round.
    signature_keys = {_pair_key(a_uid, b_uid) for _sim, a_uid, b_uid in prescored_pairs} or set(active_pair_keys)
    frontier_signature_h = hashlib.sha1()
    frontier_signature_h.update(str(threshold).encode('utf-8'))
    for key in sorted(signature_keys):
        frontier_signature_h.update(_pair_key_str(key).encode('utf-8'))
    frontier_signature = frontier_signature_h.hexdigest()

    cfg_eff = cfg or DemoConfig()
    frontier_cache_hit = False
    frontier_entries: list[FrontierEntry] = []
    if bool(getattr(cfg_eff, "enable_similarity_frontier_cache", True)):
        cached = _get_global_similarity_frontier_cache(llm_client)
        if cached and cached.get("signature") == frontier_signature:
            cached_entries = cached.get("entries") or []
            if isinstance(cached_entries, list):
                frontier_entries = cached_entries
                frontier_cache_hit = True

    if frontier_cache_hit:
        with create_progress(len(frontier_entries), desc=_format_stage_desc(progress_desc, "Global frontier refresh"), enabled=show_progress, unit="pair") as progress:
            for e in frontier_entries:
                edge_key = e.pair_key
                if edge_key not in active_pair_keys:
                    inactive_pair_skipped += 1
                    if e.status not in {"judged_none", "judged_relation", "existing_edge", "invalidated"}:
                        e.status = "judged_none"
                    progress.update(1)
                    continue
                active_seen += 1
                if e.a_uid not in uid_to_node or e.b_uid not in uid_to_node:
                    inactive_pair_skipped += 1
                    e.status = "invalidated"
                    progress.update(1)
                    continue
                if edge_key in relation_pair_keys:
                    existing_relation_skipped += 1
                    e.status = "existing_edge"
                    progress.update(1)
                    continue
                if e.status in {"existing_edge", "invalidated"}:
                    e.status = "unjudged"
                if threshold is not None and (e.similarity is not None) and e.similarity < threshold:
                    threshold_filtered_out += 1
                    e.status = "threshold_residual"
                    _push_pair_heap(threshold_heap, residual_cap, (float(e.similarity), edge_key[0], edge_key[1]))
                elif e.status not in {"queued", "judged_none", "judged_relation", "judged_uncertain"}:
                    # Keep scheduler_delayed entries delayed; otherwise make them eligible again.
                    if e.status != "scheduler_delayed":
                        e.status = "unjudged"
                    if e.evidence_score is None and e.a_uid in uid_to_node and e.b_uid in uid_to_node:
                        e.evidence_score = _generic_evidence_score(float(e.similarity or 0.0), uid_to_node[e.a_uid], uid_to_node[e.b_uid], pair_channels=pair_channels)
                progress.update(1)
    else:
        with create_progress(len(prescored_pairs), desc=_format_stage_desc(progress_desc, "Global frontier build"), enabled=show_progress, unit="pair") as progress:
            for sim, a_uid, b_uid in prescored_pairs:
                edge_key = _pair_key(a_uid, b_uid)
                if edge_key not in active_pair_keys:
                    inactive_pair_skipped += 1
                    progress.update(1)
                    continue
                active_seen += 1
                if a_uid not in uid_to_node or b_uid not in uid_to_node:
                    inactive_pair_skipped += 1
                    progress.update(1)
                    continue
                a = uid_to_node[a_uid]
                b = uid_to_node[b_uid]
                channels = tuple(sorted(set((pair_channels or {}).get(_pair_key_str(edge_key), []) or ())))
                if edge_key in relation_pair_keys:
                    existing_relation_skipped += 1
                    status = "existing_edge"
                    evidence = None
                elif threshold is not None and sim < threshold:
                    threshold_filtered_out += 1
                    _push_pair_heap(threshold_heap, residual_cap, (float(sim), edge_key[0], edge_key[1]))
                    status = "threshold_residual"
                    evidence = float(sim)
                else:
                    status = "unjudged"
                    evidence = _generic_evidence_score(float(sim), a, b, pair_channels=pair_channels)
                frontier_entries.append(FrontierEntry(
                    pair_key=edge_key,
                    a_uid=edge_key[0],
                    b_uid=edge_key[1],
                    similarity=float(sim),
                    channels=channels,
                    section_scope=_entry_section_scope(a, b),
                    evidence_score=evidence,
                    status=status,
                ))
                progress.update(1)
        if bool(getattr(cfg_eff, "enable_similarity_frontier_cache", True)):
            _set_global_similarity_frontier_cache(llm_client, {
                "signature": frontier_signature,
                "entries": frontier_entries,
            })

    valid_entries = [e for e in frontier_entries if e.status in {"unjudged", "scheduler_delayed"}]
    selected_entries, delayed_entries, scheduler_stats = _schedule_frontier_entries(valid_entries, max_pairs, cfg_eff)

    # Materialize only selected candidates; residuals are capped before payload expansion.
    # This stage used to be invisible in logs and could take minutes because
    # summarize_node()/neighbor_summary() repeatedly scanned all graph relations.
    materialize_t0 = time.time()
    summary_cache: dict[str, dict] = {}
    neighbor_cache: dict[str, list[str]] = {}
    existing_rel_cache: dict[tuple[str, str], list[str]] = {}
    out: list[PairRelationCandidate] = []
    with create_progress(
        len(selected_entries),
        desc=_format_stage_desc(progress_desc, "Global candidate materialize"),
        enabled=show_progress,
        unit="pair",
    ) as materialize_progress:
        for e in selected_entries:
            if e.a_uid not in uid_to_node or e.b_uid not in uid_to_node:
                materialize_progress.update(1)
                continue
            a = uid_to_node[e.a_uid]
            b = uid_to_node[e.b_uid]
            out.append(PairRelationCandidate(
                pair_id=f"{e.a_uid}||{e.b_uid}",
                similarity=float(e.similarity or e.evidence_score or 0.0),
                node_a=summarize_node(
                    graph,
                    a,
                    summary_cache=summary_cache,
                    neighbor_cache=neighbor_cache,
                    neighbor_summary_map=neighbor_summary_map,
                ),
                node_b=summarize_node(
                    graph,
                    b,
                    summary_cache=summary_cache,
                    neighbor_cache=neighbor_cache,
                    neighbor_summary_map=neighbor_summary_map,
                ),
                existing_relations=non_anchor_pair_map.get(e.pair_key, []),
            ))
            materialize_progress.update(1)
    candidate_materialize_sec = time.time() - materialize_t0

    residual_select_t0 = time.time()
    threshold_stubs = [
        _pair_stub(a_uid, b_uid, similarity=sim, stage="threshold_residual", risk_score=(threshold - sim) if threshold is not None else sim)
        for sim, a_uid, b_uid in _heap_to_desc_list(threshold_heap)
    ]
    delayed_key = lambda e: float(e.adjusted_score if e.adjusted_score is not None else (e.evidence_score or e.similarity or 0.0))
    if residual_cap > 0 and len(delayed_entries) > residual_cap:
        delayed_ranked = heapq.nlargest(residual_cap, delayed_entries, key=delayed_key)
    else:
        delayed_ranked = sorted(delayed_entries, key=delayed_key, reverse=True)
    delayed_stubs = [
        _pair_stub(e.a_uid, e.b_uid, similarity=e.similarity, stage="scheduler_delayed_residual", risk_score=delayed_key(e))
        for e in delayed_ranked
    ]
    residual_select_sec = time.time() - residual_select_t0
    budget_stubs: list[ResidualStub] = []
    threshold_payloads = _cap_residual_payloads(
        threshold_stubs,
        residual_cap,
        graph=graph,
        uid_to_node=uid_to_node,
        enabled_progress=show_progress,
        progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [threshold_residual]"),
        summary_cache=summary_cache,
        neighbor_cache=neighbor_cache,
        existing_rel_cache=existing_rel_cache,
        non_anchor_pair_map=non_anchor_pair_map,
        neighbor_summary_map=neighbor_summary_map,
    )
    delayed_payloads = _cap_residual_payloads(
        delayed_stubs,
        residual_cap,
        graph=graph,
        uid_to_node=uid_to_node,
        enabled_progress=show_progress,
        progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [scheduler_delayed_residual]"),
        summary_cache=summary_cache,
        neighbor_cache=neighbor_cache,
        existing_rel_cache=existing_rel_cache,
        non_anchor_pair_map=non_anchor_pair_map,
        neighbor_summary_map=neighbor_summary_map,
    )
    budget_payloads = _cap_residual_payloads(
        budget_stubs,
        residual_cap,
        graph=graph,
        uid_to_node=uid_to_node,
        enabled_progress=show_progress,
        progress_desc=_format_stage_desc(progress_desc, "Global residual materialize [budget_residual_after_scoring]"),
        summary_cache=summary_cache,
        neighbor_cache=neighbor_cache,
        existing_rel_cache=existing_rel_cache,
        non_anchor_pair_map=non_anchor_pair_map,
        neighbor_summary_map=neighbor_summary_map,
    )
    residuals = {
        "threshold_residual_pairs": threshold_payloads,
        "scheduler_delayed_residual_pairs": delayed_payloads,
        # Compatibility alias for existing omission-audit consumers. The semantic
        # meaning is now delayed-by-scheduler, not hard top-k rejection.
        "topk_residual_pairs": delayed_payloads,
        "budget_residual_after_scoring_pairs": budget_payloads,
    }
    active_nodes: set[str] = set()
    for a_uid, b_uid in active_pair_keys:
        active_nodes.add(a_uid)
        active_nodes.add(b_uid)
    stats: dict[str, int | float | None | str | bool] = {
        'grouped_source_nodes': len(active_nodes),
        'prepared_source_nodes': len(active_nodes),
        'raw_grouped_pairs': len(active_pair_keys),
        'filtered_directional_pairs': max(0, active_seen - existing_relation_skipped),
        'existing_relation_skipped': existing_relation_skipped,
        'inactive_pair_skipped': inactive_pair_skipped,
        'missing_vector_skipped': 0,
        'threshold_filtered_out': threshold_filtered_out,
        'embedding_scored_pairs': len(valid_entries),
        'retrieval_keep_per_node': 0,
        'hard_topk_removed': True,
        'scheduler_delayed_count': len(delayed_entries),
        'similarity_static_cache_reused': bool(cache_reused),
        'final_pair_count': len(out),
        'threshold_used': threshold,
        'similarity_mode': 'frontier_adaptive_scheduler',
        'frontier_signature': frontier_signature,
        'frontier_total': len(frontier_entries),
        'frontier_cache_hit': bool(frontier_cache_hit),
        'frontier_valid': len(valid_entries),
        'active_seen_count': active_seen,
        'similarity_scan_ratio': (active_seen / max(1, len(out))),
        'non_anchor_index_build_sec': round(index_build_sec, 4),
        'candidate_materialize_sec': round(candidate_materialize_sec, 4),
        'residual_stub_select_sec': round(residual_select_sec, 4),
        'non_anchor_pair_index_size': len(non_anchor_pair_map),
        'neighbor_summary_index_size': len(neighbor_summary_map),
        **scheduler_stats,
    }
    return out, stats, residuals

def _get_last_global_omission_report(llm_client: OpenAILLMClient | None) -> dict | None:
    if llm_client is None:
        return None
    report = getattr(llm_client, "_last_global_omission_report", None)
    return report if isinstance(report, dict) else None


def _latest_omission_gate_upper(llm_client: OpenAILLMClient | None, cfg: DemoConfig) -> tuple[float | None, str]:
    report = _get_last_global_omission_report(llm_client)
    if not report:
        return None, "none"
    gate_bucket = str(report.get("gate_bucket") or cfg.omission_gate_bucket)
    bucket = next((b for b in (report.get("buckets") or []) if str(b.get("bucket")) == gate_bucket), None)
    if not bucket:
        return None, "none"
    upper = bucket.get("wilson_upper_bound")
    try:
        upper_val = float(upper)
    except (TypeError, ValueError):
        return None, "none"
    return max(0.0, min(1.0, upper_val)), f"{report.get('phase', 'round')}:{report.get('round_index', 'na')}"


def _latest_omission_bucket_upper(llm_client: OpenAILLMClient | None, cfg: DemoConfig, bucket_label: str | None) -> tuple[float | None, str]:
    report = _get_last_global_omission_report(llm_client)
    if report and bucket_label:
        bucket = next((b for b in (report.get("buckets") or []) if str(b.get("bucket")) == str(bucket_label)), None)
        if bucket is not None:
            upper = bucket.get("wilson_upper_bound")
            try:
                upper_val = float(upper)
            except (TypeError, ValueError):
                upper_val = None
            if upper_val is not None:
                return max(0.0, min(1.0, upper_val)), f"bucket:{bucket_label}:{report.get('phase', 'round')}:{report.get('round_index', 'na')}"
    return _latest_omission_gate_upper(llm_client, cfg)


def _tail_group_stats_state(llm_client: OpenAILLMClient | None) -> tuple[dict, set[tuple[str, int]]]:
    if llm_client is None:
        return {}, set()
    stats = getattr(llm_client, "_global_tail_group_stats", None)
    processed = getattr(llm_client, "_global_tail_group_stats_reports", None)
    if not isinstance(stats, dict):
        stats = {}
        setattr(llm_client, "_global_tail_group_stats", stats)
    if not isinstance(processed, set):
        processed = set()
        setattr(llm_client, "_global_tail_group_stats_reports", processed)
    return stats, processed


def _pair_distance_band(a: GraphNode, b: GraphNode, section_info: dict[str, dict[str, object]], cfg: DemoConfig) -> str:
    if _same_section(a, b):
        return "same_section"
    dist = _min_section_distance(a, b, section_info)
    if _same_chapter(a, b, section_info):
        if dist is not None and dist <= max(0, cfg.global_near_section_window):
            return "near_window"
        return "same_chapter_far"
    return "cross_chapter"


def _infer_pair_channel(a: GraphNode, b: GraphNode, cfg: DemoConfig, section_info: dict[str, dict[str, object]], node_topics: dict[str, set[str]]) -> str:
    if _channel_allows_pair("near", a, b, cfg, section_info):
        return "near"
    if _channel_allows_pair("bridge", a, b, cfg, section_info):
        return "bridge"
    if _channel_allows_pair("sparse_global", a, b, cfg, section_info):
        return "sparse_global"
    if _same_section(a, b):
        return "local"
    return "other"


def _pair_sampling_group_key(
    a: GraphNode,
    b: GraphNode,
    cfg: DemoConfig,
    section_info: dict[str, dict[str, object]],
    node_topics: dict[str, set[str]],
    *,
    pair_channels: list[str] | None = None,
) -> tuple[str, str, str, int]:
    channel_label = "+".join(sorted(pair_channels)) if pair_channels else _infer_pair_channel(a, b, cfg, section_info, node_topics)
    kind_pair = "|".join(sorted((str(a.kind), str(b.kind))))
    dist_band = _pair_distance_band(a, b, section_info, cfg)
    topic_overlap = int(bool(node_topics.get(a.uid, set()) & node_topics.get(b.uid, set())))
    return (channel_label, kind_pair, dist_band, topic_overlap)


def _update_tail_group_stats_from_last_omission_report(
    llm_client: OpenAILLMClient | None,
    uid_to_node: dict[str, GraphNode],
    cfg: DemoConfig,
    section_info: dict[str, dict[str, object]],
    node_topics: dict[str, set[str]],
) -> None:
    report = _get_last_global_omission_report(llm_client)
    if not report:
        return
    report_id = (str(report.get("phase") or "round"), int(report.get("round_index") or 0))
    stats, processed = _tail_group_stats_state(llm_client)
    if report_id in processed:
        return
    for bucket in (report.get("buckets") or []):
        for judgement in (bucket.get("judgements") or []):
            pair_id = str(judgement.get("pair_id") or "")
            if "||" not in pair_id:
                continue
            a_uid, b_uid = pair_id.split("||", 1)
            if a_uid not in uid_to_node or b_uid not in uid_to_node:
                continue
            group = _pair_sampling_group_key(uid_to_node[a_uid], uid_to_node[b_uid], cfg, section_info, node_topics)
            row = stats.setdefault(group, {"material": 0, "sampled": 0})
            row["sampled"] += 1
            if str(judgement.get("decision") or "") == "material_missed_link":
                row["material"] += 1
    processed.add(report_id)


def _get_pair_exposure_counts(llm_client: OpenAILLMClient | None) -> dict[str, int]:
    if llm_client is None:
        return {}
    counts = getattr(llm_client, "_global_prefilter_pair_exposures", None)
    if not isinstance(counts, dict):
        counts = {}
        setattr(llm_client, "_global_prefilter_pair_exposures", counts)
    return counts


def _record_pair_exposures(llm_client: OpenAILLMClient | None, scored_pairs: list[tuple[float, str, str]]) -> None:
    counts = _get_pair_exposure_counts(llm_client)
    if not counts:
        if llm_client is None:
            return
        counts = getattr(llm_client, "_global_prefilter_pair_exposures")
    for _, a_uid, b_uid in scored_pairs:
        key = "||".join(_pair_key(a_uid, b_uid))
        counts[key] = int(counts.get(key, 0)) + 1


def _get_residual_pair_exposures(llm_client: OpenAILLMClient | None) -> dict[str, int]:
    if llm_client is None:
        return {}
    counts = getattr(llm_client, "_global_residual_pair_exposures", None)
    if not isinstance(counts, dict):
        counts = {}
        setattr(llm_client, "_global_residual_pair_exposures", counts)
    return counts


def _record_residual_pair_exposures(
    llm_client: OpenAILLMClient | None,
    bucket_label: str,
    items: list[ResidualPair | ResidualStub],
) -> None:
    counts = _get_residual_pair_exposures(llm_client)
    if not counts:
        if llm_client is None:
            return
        counts = getattr(llm_client, "_global_residual_pair_exposures")
    for item in items:
        a_uid, b_uid = _residual_item_uids(item)
        if not a_uid or not b_uid:
            continue
        key = f"{bucket_label}||{'||'.join(_pair_key(a_uid, b_uid))}"
        counts[key] = int(counts.get(key, 0)) + 1


def _residual_item_uids(item: ResidualPair | ResidualStub) -> tuple[str | None, str | None]:
    if isinstance(item, ResidualStub):
        return item.a_uid, item.b_uid
    pair_id = getattr(item, "pair_id", None)
    if isinstance(pair_id, str) and "||" in pair_id:
        a_uid, b_uid = pair_id.split("||", 1)
        return a_uid, b_uid
    return None, None


def _residual_item_base_score(item: ResidualPair | ResidualStub, bucket_label: str) -> float:
    lexical = float(getattr(item, "lexical_score", None) or 0.0)
    similarity = float(getattr(item, "similarity", None) or 0.0)
    risk = float(getattr(item, "risk_score", None) or 0.0)
    if bucket_label.startswith("threshold"):
        return similarity if similarity > 0.0 else max(0.0, -risk)
    if bucket_label.startswith("budget"):
        return max(lexical, similarity, risk)
    if bucket_label.startswith("topk"):
        return max(similarity, risk, lexical)
    return max(risk, similarity, lexical)


def _compose_residual_pool_with_tail_rollover(
    items: list[ResidualPair | ResidualStub],
    cap: int,
    *,
    uid_to_node: dict[str, GraphNode],
    cfg: DemoConfig,
    llm_client: OpenAILLMClient | None,
    section_info: dict[str, dict[str, object]],
    node_topics: dict[str, set[str]],
    bucket_label: str,
    pair_channels: dict[str, list[str]] | None = None,
) -> tuple[list[ResidualPair | ResidualStub], dict[str, object]]:
    total_available = len(items)
    tail_rollover_enabled = bool(getattr(cfg, "enable_global_residual_tail_rollover", True))
    if cap <= 0 or total_available <= cap or not tail_rollover_enabled:
        selected = items[:cap] if cap > 0 else items
        return selected, {
            "residual_tail_rollover_enabled": tail_rollover_enabled,
            "residual_tail_rollover_used": False,
            "residual_head_budget_used": len(selected),
            "residual_explore_budget_used": 0,
            "residual_explore_upper_bound": 0.0,
            "residual_explore_source": "none",
            "residual_group_count": 0,
        }

    omission_upper, omission_source = _latest_omission_bucket_upper(llm_client, cfg, bucket_label)
    if omission_upper is None or omission_upper <= 0.0:
        selected = items[:cap]
        _record_residual_pair_exposures(llm_client, bucket_label, selected)
        return selected, {
            "residual_tail_rollover_enabled": True,
            "residual_tail_rollover_used": False,
            "residual_head_budget_used": len(selected),
            "residual_explore_budget_used": 0,
            "residual_explore_upper_bound": omission_upper or 0.0,
            "residual_explore_source": omission_source,
            "residual_group_count": 0,
        }

    _update_tail_group_stats_from_last_omission_report(llm_client, uid_to_node, cfg, section_info, node_topics)
    group_stats, _ = _tail_group_stats_state(llm_client)
    residual_exposures = _get_residual_pair_exposures(llm_client)

    explore_budget = min(cap, int(math.ceil(cap * omission_upper)))
    head_budget = max(0, cap - explore_budget)
    head_items = items[:head_budget]
    tail_items = items[head_budget:]
    if not tail_items or explore_budget <= 0:
        _record_residual_pair_exposures(llm_client, bucket_label, head_items)
        return head_items, {
            "residual_tail_rollover_enabled": True,
            "residual_tail_rollover_used": False,
            "residual_head_budget_used": len(head_items),
            "residual_explore_budget_used": 0,
            "residual_explore_upper_bound": omission_upper,
            "residual_explore_source": omission_source,
            "residual_group_count": 0,
        }

    grouped: dict[tuple[str, str, str, int], list[ResidualPair | ResidualStub]] = defaultdict(list)
    for item in tail_items:
        a_uid, b_uid = _residual_item_uids(item)
        if not a_uid or not b_uid or a_uid not in uid_to_node or b_uid not in uid_to_node:
            continue
        key = "||".join(_pair_key(a_uid, b_uid))
        channels = (pair_channels or {}).get(key)
        group = _pair_sampling_group_key(uid_to_node[a_uid], uid_to_node[b_uid], cfg, section_info, node_topics, pair_channels=channels)
        grouped[group].append(item)

    if not grouped:
        selected = items[:cap]
        _record_residual_pair_exposures(llm_client, bucket_label, selected)
        return selected, {
            "residual_tail_rollover_enabled": True,
            "residual_tail_rollover_used": False,
            "residual_head_budget_used": len(selected),
            "residual_explore_budget_used": 0,
            "residual_explore_upper_bound": omission_upper,
            "residual_explore_source": omission_source,
            "residual_group_count": 0,
        }

    weights: dict[tuple[str, str, str, int], float] = {}
    for group, group_items in grouped.items():
        row = group_stats.get(group) or {}
        sampled = int(row.get("sampled") or 0)
        material = int(row.get("material") or 0)
        group_upper = _wilson_bound(material, sampled, cfg.omission_confirm_confidence_z, upper=True) if sampled > 0 else omission_upper
        if group_upper is None:
            group_upper = omission_upper
        weights[group] = max(0.0, float(group_upper) * math.log1p(len(group_items)))

    total_weight = sum(weights.values())
    quotas: dict[tuple[str, str, str, int], int] = {g: 0 for g in grouped}
    if total_weight <= 0:
        total_weight = float(len(grouped))
        for g in grouped:
            weights[g] = 1.0

    remainders: list[tuple[float, tuple[str, str, str, int]]] = []
    assigned = 0
    for group, group_items in grouped.items():
        raw = explore_budget * (weights[group] / total_weight)
        quota = min(len(group_items), int(math.floor(raw)))
        quotas[group] = quota
        assigned += quota
        remainders.append((raw - quota, group))
    remaining = max(0, min(explore_budget, sum(len(v) for v in grouped.values())) - assigned)
    for _, group in sorted(remainders, reverse=True):
        if remaining <= 0:
            break
        if quotas[group] >= len(grouped[group]):
            continue
        quotas[group] += 1
        remaining -= 1

    sampled_tail: list[ResidualPair | ResidualStub] = []
    leftovers: list[tuple[float, ResidualPair | ResidualStub]] = []
    for group, group_items in grouped.items():
        ranked = sorted(
            group_items,
            key=lambda item: (
                _residual_item_base_score(item, bucket_label) / (1.0 + residual_exposures.get(f"{bucket_label}||{'||'.join(_pair_key(*_residual_item_uids(item)))}", 0)),
                _residual_item_base_score(item, bucket_label),
            ),
            reverse=True,
        )
        q = min(quotas.get(group, 0), len(ranked))
        sampled_tail.extend(ranked[:q])
        for item in ranked[q:]:
            a_uid, b_uid = _residual_item_uids(item)
            key = f"{bucket_label}||{'||'.join(_pair_key(a_uid, b_uid))}" if a_uid and b_uid else bucket_label
            priority = _residual_item_base_score(item, bucket_label) / (1.0 + residual_exposures.get(key, 0))
            leftovers.append((priority, item))

    if len(sampled_tail) < explore_budget and leftovers:
        need = explore_budget - len(sampled_tail)
        for _, item in sorted(leftovers, reverse=True)[:need]:
            sampled_tail.append(item)

    selected = head_items + sampled_tail
    selected = selected[:cap]
    _record_residual_pair_exposures(llm_client, bucket_label, selected)
    return selected, {
        "residual_tail_rollover_enabled": True,
        "residual_tail_rollover_used": bool(sampled_tail),
        "residual_head_budget_used": len(head_items),
        "residual_explore_budget_used": max(0, len(selected) - len(head_items)),
        "residual_explore_upper_bound": omission_upper,
        "residual_explore_source": omission_source,
        "residual_group_count": len(grouped),
    }


def _compose_budgeted_pairs_with_tail_rollover(
    merged_pairs: list[tuple[float, str, str]],
    total_budget: int,
    *,
    uid_to_node: dict[str, GraphNode],
    cfg: DemoConfig,
    llm_client: OpenAILLMClient | None,
    section_info: dict[str, dict[str, object]],
    node_topics: dict[str, set[str]],
    pair_channels: dict[str, list[str]] | None = None,
) -> tuple[list[tuple[float, str, str]], dict[str, object]]:
    total_available = len(merged_pairs)
    tail_rollover_enabled = bool(getattr(cfg, "enable_global_tail_rollover", True))
    if total_budget <= 0 or total_available <= total_budget or not tail_rollover_enabled:
        selected = merged_pairs[:total_budget] if total_budget > 0 else merged_pairs
        return selected, {
            "tail_rollover_enabled": tail_rollover_enabled,
            "tail_rollover_used": False,
            "head_budget_used": len(selected),
            "explore_budget_used": 0,
            "explore_upper_bound": 0.0,
            "explore_source": "none",
            "tail_group_count": 0,
        }

    omission_upper, omission_source = _latest_omission_gate_upper(llm_client, cfg)
    if omission_upper is None or omission_upper <= 0.0:
        selected = merged_pairs[:total_budget]
        return selected, {
            "tail_rollover_enabled": True,
            "tail_rollover_used": False,
            "head_budget_used": len(selected),
            "explore_budget_used": 0,
            "explore_upper_bound": omission_upper or 0.0,
            "explore_source": omission_source,
            "tail_group_count": 0,
        }

    _update_tail_group_stats_from_last_omission_report(llm_client, uid_to_node, cfg, section_info, node_topics)
    group_stats, _ = _tail_group_stats_state(llm_client)
    pair_exposures = _get_pair_exposure_counts(llm_client)

    explore_budget = min(total_budget, int(math.ceil(total_budget * omission_upper)))
    head_budget = max(0, total_budget - explore_budget)
    head_pairs = merged_pairs[:head_budget]
    tail_pairs = merged_pairs[head_budget:]
    if not tail_pairs or explore_budget <= 0:
        return head_pairs, {
            "tail_rollover_enabled": True,
            "tail_rollover_used": False,
            "head_budget_used": len(head_pairs),
            "explore_budget_used": 0,
            "explore_upper_bound": omission_upper,
            "explore_source": omission_source,
            "tail_group_count": 0,
        }

    grouped: dict[tuple[str, str, str, int], list[tuple[float, str, str]]] = defaultdict(list)
    for score, a_uid, b_uid in tail_pairs:
        key = "||".join(_pair_key(a_uid, b_uid))
        channels = (pair_channels or {}).get(key)
        group = _pair_sampling_group_key(uid_to_node[a_uid], uid_to_node[b_uid], cfg, section_info, node_topics, pair_channels=channels)
        grouped[group].append((score, a_uid, b_uid))

    if not grouped:
        selected = merged_pairs[:total_budget]
        return selected, {
            "tail_rollover_enabled": True,
            "tail_rollover_used": False,
            "head_budget_used": len(selected),
            "explore_budget_used": 0,
            "explore_upper_bound": omission_upper,
            "explore_source": omission_source,
            "tail_group_count": 0,
        }

    weights: dict[tuple[str, str, str, int], float] = {}
    for group, items in grouped.items():
        row = group_stats.get(group) or {}
        sampled = int(row.get("sampled") or 0)
        material = int(row.get("material") or 0)
        group_upper = _wilson_bound(material, sampled, cfg.omission_confirm_confidence_z, upper=True) if sampled > 0 else omission_upper
        if group_upper is None:
            group_upper = omission_upper
        weights[group] = max(0.0, float(group_upper) * math.log1p(len(items)))

    total_weight = sum(weights.values())
    quotas: dict[tuple[str, str, str, int], int] = {g: 0 for g in grouped}
    if total_weight <= 0:
        total_weight = float(len(grouped))
        for g in grouped:
            weights[g] = 1.0

    remainders: list[tuple[float, tuple[str, str, str, int]]] = []
    assigned = 0
    for group, items in grouped.items():
        raw = explore_budget * (weights[group] / total_weight)
        quota = min(len(items), int(math.floor(raw)))
        quotas[group] = quota
        assigned += quota
        remainders.append((raw - quota, group))
    remaining = max(0, min(explore_budget, sum(len(v) for v in grouped.values())) - assigned)
    for _, group in sorted(remainders, reverse=True):
        if remaining <= 0:
            break
        if quotas[group] >= len(grouped[group]):
            continue
        quotas[group] += 1
        remaining -= 1

    sampled_tail: list[tuple[float, str, str]] = []
    leftovers: list[tuple[float, tuple[float, str, str]]] = []
    for group, items in grouped.items():
        ranked = sorted(
            items,
            key=lambda item: (
                item[0] / (1.0 + pair_exposures.get("||".join(_pair_key(item[1], item[2])), 0)),
                item[0],
                item[1],
                item[2],
            ),
            reverse=True,
        )
        q = min(quotas.get(group, 0), len(ranked))
        sampled_tail.extend(ranked[:q])
        for item in ranked[q:]:
            priority = item[0] / (1.0 + pair_exposures.get("||".join(_pair_key(item[1], item[2])), 0))
            leftovers.append((priority, item))

    if len(sampled_tail) < explore_budget and leftovers:
        need = explore_budget - len(sampled_tail)
        for _, item in sorted(leftovers, reverse=True)[:need]:
            sampled_tail.append(item)

    selected = head_pairs + sampled_tail
    selected = sorted(selected, reverse=True)[:total_budget]
    return selected, {
        "tail_rollover_enabled": True,
        "tail_rollover_used": bool(sampled_tail),
        "head_budget_used": len(head_pairs),
        "explore_budget_used": max(0, len(selected) - len(head_pairs)),
        "explore_upper_bound": omission_upper,
        "explore_source": omission_source,
        "tail_group_count": len(grouped),
    }


def _filter_rejected_pairs(
    scored_pairs: list[tuple[float, str, str]],
    rejected_pairs: set[tuple[str, str]] | None,
    conflict_uids: set[str] | None = None,
) -> list[tuple[float, str, str]]:
    if not rejected_pairs:
        return scored_pairs
    conflict_uids = conflict_uids or set()
    out: list[tuple[float, str, str]] = []
    for score, a_uid, b_uid in scored_pairs:
        key = _pair_key(a_uid, b_uid)
        if key in rejected_pairs and a_uid not in conflict_uids and b_uid not in conflict_uids:
            continue
        out.append((score, a_uid, b_uid))
    return out


def select_global_relation_candidates(graph: KnowledgeGraph, llm_client: OpenAILLMClient | None, cfg: DemoConfig, label: str = "global", rejected_pairs: set[tuple[str, str]] | None = None, conflict_uids: set[str] | None = None) -> list[PairRelationCandidate]:
    if llm_client is None or not cfg.enable_global_relation_judge:
        return []
    nodes = [n for n in graph.nodes.values() if is_eligible(n)]
    if len(nodes) < 2:
        return []
    calibration = _calibrate_global_threshold(graph, nodes, llm_client, cfg, label=label)
    uid_to_node = {n.uid: n for n in nodes}

    # Late-round fast path: consume the cached similarity frontier directly.
    # This avoids rebuilding channel shortlist and rescanning prescored pairs when
    # the previous round showed a very high scan-to-selected ratio. It is still
    # safe because frontier refresh marks existing/rejected/invalidated pairs.
    last_report = getattr(llm_client, "_last_global_candidate_report", None)
    last_diag = getattr(last_report, "diagnostics", {}) if last_report is not None else {}
    cached_frontier = _get_global_similarity_frontier_cache(llm_client)
    last_scan_ratio = float((last_diag or {}).get("similarity_scan_ratio") or 0.0) if isinstance(last_diag, dict) else 0.0
    last_final_count = int((last_diag or {}).get("final_pair_count") or 0) if isinstance(last_diag, dict) else 0
    if (
        bool(getattr(cfg, "enable_frozen_frontier_mode", True))
        and cached_frontier
        and not conflict_uids
        and last_final_count > 0
        and last_final_count < int(getattr(cfg, "frozen_frontier_candidate_threshold", 1000))
        and last_scan_ratio > float(getattr(cfg, "frozen_frontier_scan_ratio_threshold", 50.0))
    ):
        cached_entries = cached_frontier.get("entries") or []
        active_pair_keys = {e.pair_key for e in cached_entries if isinstance(e, FrontierEntry)}
        pair_channels = {_pair_key_str(e.pair_key): list(e.channels or ()) for e in cached_entries if isinstance(e, FrontierEntry)}
        final_budget, final_budget_policy = _adaptive_global_final_pair_budget_from_calibration(cfg, calibration, len(active_pair_keys), llm_client=llm_client)
        out, cand_stats, residuals = _build_candidates_from_prescored_edges(
            graph,
            uid_to_node,
            [],
            active_pair_keys,
            calibration.selected_threshold,
            0,
            final_budget,
            cfg.omission_audit_residual_pool_cap,
            progress_desc=f"Global frozen frontier [{label}]",
            show_progress=cfg.show_progress,
            pair_channels=pair_channels,
            cfg=cfg,
            llm_client=llm_client,
            cache_reused=True,
        )
        calibration.selected_candidate_pairs = len(out)
        calibration.diagnostics.update({
            "eligible_nodes": len(nodes),
            "frozen_frontier_mode": True,
            "final_pair_budget_policy": final_budget_policy,
            "final_pair_budget_used": final_budget,
            **cand_stats,
            "raw_selected_candidates": len(out),
        })
        _write_report(cfg, calibration)
        setattr(llm_client, "_last_global_candidate_report", calibration)
        setattr(llm_client, "_last_global_candidate_debug", {**residuals, "pair_channels": pair_channels})
        return out

    if cfg.enable_channelized_global_candidates:
        merged_pairs, channel_stats, channel_debug = _build_channelized_global_pairs(graph, nodes, cfg, llm_client=llm_client, allow_reuse=(not conflict_uids))
        raw_prefiltered = len(merged_pairs)
        if not merged_pairs:
            calibration.selected_candidate_pairs = 0
            calibration.notes.append("No channelized global candidate pairs survived structural filtering.")
            calibration.diagnostics.update({"eligible_nodes": len(nodes), **channel_stats})
            _write_report(cfg, calibration)
            setattr(llm_client, "_last_global_candidate_report", calibration)
            setattr(llm_client, "_last_global_candidate_debug", channel_debug)
            return []

        provisional_final_budget, provisional_final_policy = _adaptive_global_final_pair_budget_from_calibration(cfg, calibration, raw_prefiltered, llm_client=llm_client)
        pre_budget, pre_budget_policy = _adaptive_prefilter_budget("global", cfg, len(nodes), raw_prefiltered, provisional_final_budget, llm_client=llm_client, bridge_pressure=(channel_stats.get("channel_pair_counts", {}).get("bridge", 0) / max(1, raw_prefiltered)) if isinstance(channel_stats, dict) else 0.0)
        section_info = _build_section_info(graph)
        node_topics = {node.uid: _node_topics(node) for node in nodes}
        pair_channels = dict((channel_debug.get("pair_channels") or {}))
        budgeted_pairs, rollover_stats = _compose_budgeted_pairs_with_tail_rollover(
            merged_pairs,
            pre_budget,
            uid_to_node=uid_to_node,
            cfg=cfg,
            llm_client=llm_client,
            section_info=section_info,
            node_topics=node_topics,
            pair_channels=pair_channels,
        )
        budget_pair_keys = { _pair_key(a_uid, b_uid) for _, a_uid, b_uid in budgeted_pairs }
        prefiltered = _filter_rejected_pairs(budgeted_pairs, rejected_pairs, conflict_uids)
        _record_pair_exposures(llm_client, prefiltered)
        budget_residual_prefilter = [item for item in merged_pairs if _pair_key(item[1], item[2]) not in budget_pair_keys]

        final_budget, final_budget_policy = _adaptive_global_final_pair_budget_from_calibration(cfg, calibration, len(prefiltered), llm_client=llm_client)

        calibration.diagnostics.update({
            "eligible_nodes": len(nodes),
            **channel_stats,
            "candidate_budget_policy": pre_budget_policy,
            "candidate_budget_used": pre_budget,
            "prefilter_budget_used": len(prefiltered),
            "budgeted_out_before_embedding": max(0, raw_prefiltered - len(budgeted_pairs)),
            "rejected_pair_filtered_out": max(0, len(budgeted_pairs) - len(prefiltered)),
            "final_pair_budget_policy": final_budget_policy,
            "final_pair_budget_used": final_budget,
            "channelized_enabled": True,
            **rollover_stats,
        })

        active_pair_keys = {_pair_key(a_uid, b_uid) for _, a_uid, b_uid in prefiltered}
        static_cache_reused = False
        static_cache_signature = None
        if bool(cfg.enable_blockwise_global_similarity) and bool(getattr(cfg, "enable_global_similarity_static_cache", True)):
            frontier_signature = channel_stats.get("shortlist_frontier_signature") if isinstance(channel_stats, dict) else None
            if not frontier_signature:
                frontier_signature = _global_shortlist_frontier_signature(nodes, cfg)
            static_cache_signature = _global_similarity_static_signature(
                str(frontier_signature),
                budgeted_pairs,
                cfg,
                calibration.selected_threshold,
            )
            static_cache = _get_global_similarity_static_cache(llm_client)
            if static_cache and static_cache.get("signature") == static_cache_signature:
                prescored_pairs = list(static_cache.get("prescored_pairs") or [])
                static_stats = copy.deepcopy(static_cache.get("stats") or {})
                static_cache_reused = True
            else:
                needed_nodes = [uid_to_node[uid] for uid in {uid for _, a_uid, b_uid in budgeted_pairs for uid in (a_uid, b_uid)}]
                vectors = _embed_needed_nodes(needed_nodes, llm_client, cfg, progress_desc=f"Global channel embed [{label}]", show_progress=cfg.show_progress)
                prescored_pairs, static_stats = _score_pairs_blockwise_static(
                    budgeted_pairs,
                    vectors,
                    cfg,
                    progress_desc=f"Global channel similarity [{label}]",
                    show_progress=cfg.show_progress,
                )
                static_stats["unique_embedded_nodes"] = len(needed_nodes)
                _set_global_similarity_static_cache(llm_client, {
                    "signature": static_cache_signature,
                    "prescored_pairs": prescored_pairs,
                    "stats": copy.deepcopy(static_stats),
                })
            out, cand_stats, residuals = _build_candidates_from_prescored_edges(
                graph,
                uid_to_node,
                prescored_pairs,
                active_pair_keys,
                calibration.selected_threshold,
                cfg.global_relation_topk_per_node,
                final_budget,
                cfg.omission_audit_residual_pool_cap,
                progress_desc=f"Global channel similarity [{label}]",
                show_progress=cfg.show_progress,
                pair_channels=pair_channels,
                cfg=cfg,
                llm_client=llm_client,
                cache_reused=static_cache_reused,
            )
            calibration.selected_candidate_pairs = len(out)
            calibration.diagnostics.update({
                **static_stats,
                **cand_stats,
                "similarity_static_cache_reused": static_cache_reused,
                "similarity_static_cache_signature": static_cache_signature,
                "raw_selected_candidates": len(out),
            })
        else:
            needed_nodes = [uid_to_node[uid] for uid in {uid for _, a_uid, b_uid in prefiltered for uid in (a_uid, b_uid)}]
            vectors = _embed_needed_nodes(needed_nodes, llm_client, cfg, progress_desc=f"Global channel embed [{label}]", show_progress=cfg.show_progress)
            out, cand_stats, residuals = _build_candidates_from_scored(
                graph,
                uid_to_node,
                prefiltered,
                vectors,
                calibration.selected_threshold,
                cfg.global_relation_topk_per_node,
                final_budget,
                cfg.omission_audit_residual_pool_cap,
                progress_desc=f"Global channel similarity [{label}]",
                show_progress=cfg.show_progress,
                use_blockwise=bool(cfg.enable_blockwise_global_similarity),
                cfg=cfg,
                llm_client=llm_client,
                pair_channels=pair_channels,
            )
            calibration.selected_candidate_pairs = len(out)
            calibration.diagnostics.update({
                "unique_embedded_nodes": len(needed_nodes),
                **cand_stats,
                "similarity_static_cache_reused": False,
                "raw_selected_candidates": len(out),
            })
        _write_report(cfg, calibration)
        setattr(llm_client, "_last_global_candidate_report", calibration)
        debug_payload = {
            **channel_debug,
            **residuals,
            "budget_residual_prefilter_pairs": _cap_residual_payloads(
                [
                    _pair_stub(a_uid, b_uid, lexical_score=score, stage='budget_residual_prefilter', risk_score=score)
                    for score, a_uid, b_uid in budget_residual_prefilter
                ],
                cfg.omission_audit_residual_pool_cap,
                graph=graph,
                uid_to_node=uid_to_node,
                enabled_progress=cfg.show_progress,
                progress_desc=f"Global residual materialize [budget_residual_prefilter] [{label}]",
                cfg=cfg,
                llm_client=llm_client,
                bucket_label="budget_residual_prefilter",
                section_info=section_info,
                node_topics=node_topics,
                pair_channels=pair_channels,
            ),
        }
        setattr(llm_client, "_last_global_candidate_debug", debug_payload)
        return out

    # Legacy fallback path.
    prefiltered_all, pre_stats = _prefilter_pairs(nodes, 0, progress_desc=f"Global prefilter [{label}]", show_progress=cfg.show_progress)
    raw_prefiltered = pre_stats["raw_prefiltered_pairs"]
    final_budget, final_budget_policy = _adaptive_final_pair_budget("global", cfg, len(nodes), raw_prefiltered)
    pre_budget, pre_budget_policy = _adaptive_prefilter_budget("global", cfg, len(nodes), raw_prefiltered, final_budget, llm_client=llm_client)
    budgeted_pairs = prefiltered_all[:pre_budget] if pre_budget > 0 else prefiltered_all
    prefiltered = _filter_rejected_pairs(budgeted_pairs, rejected_pairs, conflict_uids)
    budget_residual_prefilter = prefiltered_all[len(budgeted_pairs):]
    final_budget, final_budget_policy = _adaptive_global_final_pair_budget_from_calibration(cfg, calibration, len(prefiltered), llm_client=llm_client)
    calibration.diagnostics.update({
        "eligible_nodes": len(nodes),
        **pre_stats,
        "candidate_budget_policy": pre_budget_policy,
        "candidate_budget_used": pre_budget,
        "final_pair_budget_policy": final_budget_policy,
        "final_pair_budget_used": final_budget,
        "channelized_enabled": False,
    })
    if not prefiltered:
        calibration.selected_candidate_pairs = 0
        calibration.notes.append("No lexical candidate pairs survived global prefiltering.")
        _write_report(cfg, calibration)
        setattr(llm_client, "_last_global_candidate_report", calibration)
        return []
    needed_nodes = [uid_to_node[uid] for uid in {uid for _, a_uid, b_uid in prefiltered for uid in (a_uid, b_uid)}]
    vectors = _embed_needed_nodes(needed_nodes, llm_client, cfg, progress_desc=f"Global candidate embed [{label}]", show_progress=cfg.show_progress)
    out, cand_stats, residuals = _build_candidates_from_scored(
        graph,
        uid_to_node,
        prefiltered,
        vectors,
        calibration.selected_threshold,
        cfg.global_relation_topk_per_node,
        final_budget,
        cfg.omission_audit_residual_pool_cap,
        progress_desc=f"Global similarity scoring [{label}]",
        show_progress=cfg.show_progress,
        use_blockwise=bool(cfg.enable_blockwise_global_similarity),
        cfg=cfg,
    )
    calibration.selected_candidate_pairs = len(out)
    calibration.diagnostics.update({
        "unique_embedded_nodes": len(needed_nodes),
        **cand_stats,
        "raw_selected_candidates": len(out),
    })
    _write_report(cfg, calibration)
    setattr(llm_client, "_last_global_candidate_report", calibration)
    legacy_summary_cache: dict[str, dict] = {}
    legacy_neighbor_cache: dict[str, list[str]] = {}
    legacy_existing_cache: dict[tuple[str, str], list[str]] = {}
    legacy_budget_stubs = [
        _pair_stub(a_uid, b_uid, lexical_score=score, stage="budget_residual_prefilter", risk_score=score)
        for score, a_uid, b_uid in budget_residual_prefilter
    ]
    setattr(llm_client, "_last_global_candidate_debug", {
        "budget_residual_prefilter_pairs": _cap_residual_payloads(
            legacy_budget_stubs,
            cfg.omission_audit_residual_pool_cap,
            graph=graph,
            uid_to_node=uid_to_node,
            enabled_progress=cfg.show_progress,
            progress_desc="Global residual materialize [budget_residual_prefilter]",
            summary_cache=legacy_summary_cache,
            neighbor_cache=legacy_neighbor_cache,
            existing_rel_cache=legacy_existing_cache,
        ),
        **residuals,
    })
    return out
