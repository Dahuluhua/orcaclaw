from __future__ import annotations

from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.paths import project_root
from orca_openclaw.kg_retrieval.config import RetrievalConfig


def default_kg_config_path(root: Optional[Path] = None) -> Path:
    base = root or project_root()
    return base / "configs" / "kg_retrieval.default.json"


def _clamp_int(value: Any, default: int, lo: int, hi: int) -> int:
    try:
        n = int(value)
    except Exception:
        n = int(default)
    return max(lo, min(hi, n))


def _as_bool(value: Any, default: bool) -> bool:
    if value is None:
        return bool(default)
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return bool(value)
    text = str(value).strip().lower()
    if text in {"1", "true", "yes", "y", "on"}:
        return True
    if text in {"0", "false", "no", "n", "off"}:
        return False
    return bool(default)


def apply_kg_options(cfg: RetrievalConfig, kg_options: Optional[dict[str, Any]] = None) -> RetrievalConfig:
    """Apply a small, safe set of retrieval options for one KG query.

    This intentionally does not expose connection details, model credentials,
    build/rebuild switches, index names, or low-level rerank/debug internals.
    """
    opts = kg_options if isinstance(kg_options, dict) else {}
    cfg.top_k_per_route = _clamp_int(opts.get("top_k_per_route", cfg.top_k_per_route), cfg.top_k_per_route, 1, 12)
    cfg.max_neighbors = _clamp_int(opts.get("max_neighbors", cfg.max_neighbors), cfg.max_neighbors, 0, 30)
    cfg.max_context_items = _clamp_int(opts.get("max_context_items", cfg.max_context_items), cfg.max_context_items, 4, 40)
    cfg.max_evidence_paths = _clamp_int(opts.get("max_evidence_paths", cfg.max_evidence_paths), cfg.max_evidence_paths, 0, 30)
    cfg.keyword_limit = _clamp_int(opts.get("keyword_limit", cfg.keyword_limit), cfg.keyword_limit, 1, 16)
    cfg.max_source_snippets_per_item = _clamp_int(opts.get("max_source_snippets_per_item", cfg.max_source_snippets_per_item), cfg.max_source_snippets_per_item, 0, 6)
    cfg.enable_answer_synthesis = _as_bool(opts.get("enable_answer_synthesis"), cfg.enable_answer_synthesis)
    cfg.enable_multi_route = _as_bool(opts.get("enable_multi_route"), cfg.enable_multi_route)
    cfg.enable_zero_hit_fallback = _as_bool(opts.get("enable_zero_hit_fallback"), cfg.enable_zero_hit_fallback)
    return cfg


def load_kg_config(config_path: Optional[str] = None, kg_options: Optional[dict[str, Any]] = None) -> RetrievalConfig:
    path = Path(config_path).expanduser().resolve() if config_path else default_kg_config_path()
    cfg = RetrievalConfig.from_json(path)
    return apply_kg_options(cfg, kg_options)
