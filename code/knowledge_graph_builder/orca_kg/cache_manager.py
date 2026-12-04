from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

from orca_kg.config import DemoConfig
from orca_kg.extractors.base import ExtractionContext
from orca_kg.loader import SimpleDocument
from orca_kg.schemas import GraphNode, GraphRelation, KnowledgeGraph

CACHE_VERSION = 1


def _jsonable(obj: Any) -> Any:
    if is_dataclass(obj):
        return asdict(obj)
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, set):
        return sorted(_jsonable(x) for x in obj)
    if isinstance(obj, (list, tuple)):
        return [_jsonable(x) for x in obj]
    return obj


def _stable_hash(payload: Any) -> str:
    raw = json.dumps(_jsonable(payload), ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _graph_to_payload(graph: KnowledgeGraph) -> dict[str, Any]:
    return {
        "graph_namespace": graph.graph_namespace,
        "graph_build_id": graph.graph_build_id,
        "nodes": [
            {
                "uid": node.uid,
                "kind": node.kind,
                "name": node.name,
                "properties": _jsonable(node.properties),
                "families": sorted(node.families),
                "graph_namespace": node.graph_namespace,
                "graph_build_id": node.graph_build_id,
            } for node in graph.nodes.values()
        ],
        "relations": [
            {
                "start_uid": rel.start_uid,
                "end_uid": rel.end_uid,
                "rel_type": rel.rel_type,
                "properties": _jsonable(rel.properties),
                "graph_namespace": rel.graph_namespace,
                "graph_build_id": rel.graph_build_id,
            } for rel in graph.relations.values()
        ],
    }


def _graph_from_payload(payload: dict[str, Any]) -> KnowledgeGraph:
    graph = KnowledgeGraph(graph_namespace=str(payload.get("graph_namespace") or ""), graph_build_id=str(payload.get("graph_build_id") or ""))
    for node in payload.get("nodes", []):
        graph.add_node(GraphNode(
            uid=str(node.get("uid", "")),
            kind=str(node.get("kind", "")),
            name=str(node.get("name", "")),
            properties=dict(node.get("properties") or {}),
            families=set(node.get("families") or []),
            graph_namespace=str(node.get("graph_namespace") or ""),
            graph_build_id=str(node.get("graph_build_id") or ""),
        ))
    for rel in payload.get("relations", []):
        graph.add_relation(GraphRelation(
            start_uid=str(rel.get("start_uid", "")),
            end_uid=str(rel.get("end_uid", "")),
            rel_type=str(rel.get("rel_type", "")),
            properties=dict(rel.get("properties") or {}),
            graph_namespace=str(rel.get("graph_namespace") or ""),
            graph_build_id=str(rel.get("graph_build_id") or ""),
        ))
    return graph


class CacheManager:
    def __init__(self, cfg: DemoConfig) -> None:
        self.cfg = cfg
        self._local_signature_cache: str | None = None
        self._doc_hash_cache: dict[tuple[str, int], str] = {}
        base = Path(cfg.cache_dir) if cfg.cache_dir else Path(cfg.output_dir) / "cache"
        self.base_dir = base / cfg.graph_namespace / (cfg.cache_tag or "default")
        self.local_dir = self.base_dir / "local"
        self.merged_dir = self.base_dir / "merged"
        for d in (self.base_dir, self.local_dir, self.merged_dir):
            d.mkdir(parents=True, exist_ok=True)

    def enabled(self) -> bool:
        return bool(self.cfg.enable_cache_resume)

    def is_fresh_mode(self) -> bool:
        return self.cfg.cache_mode.strip().lower() == "fresh"

    def _doc_hash(self, doc: SimpleDocument, context: ExtractionContext) -> str:
        # The same section hash is checked on load, save, and aggregate snapshot
        # creation. Cache it for the current process to avoid repeated JSON
        # serialization and hashing across hundreds of sections.
        key = (str(context.section_uid), int(context.doc_index))
        cached = self._doc_hash_cache.get(key)
        if cached is not None:
            return cached
        payload = {
            "page_content": doc.page_content,
            "metadata": doc.metadata,
            "section_uid": context.section_uid,
            "hierarchy_path": context.hierarchy_path,
            "doc_index": context.doc_index,
        }
        value = _stable_hash(payload)
        self._doc_hash_cache[key] = value
        return value

    def aggregate_doc_hash(self, contexts: list[tuple[SimpleDocument, ExtractionContext]]) -> str:
        return _stable_hash([{"section_uid": ctx.section_uid, "doc_hash": self._doc_hash(doc, ctx)} for doc, ctx in contexts])

    def local_signature(self) -> str:
        if self._local_signature_cache is not None:
            return self._local_signature_cache
        payload = {
            "cache_version": CACHE_VERSION,
            "software_name": self.cfg.software_name,
            "prompt_profile": self.cfg.prompt_profile,
            "use_llm": self.cfg.use_llm,
            "llm_only": self.cfg.llm_only,
            "llm_provider": self.cfg.llm_provider,
            "llm_model": self.cfg.llm_model,
            "enable_router": self.cfg.enable_router,
            "enable_validator": self.cfg.enable_validator,
            "enable_rule_fallback": self.cfg.enable_rule_fallback,
            "force_agents": list(self.cfg.force_agents),
            "llm_max_chars": self.cfg.llm_max_chars,
        }
        self._local_signature_cache = _stable_hash(payload)
        return self._local_signature_cache

    def should_rerun_section(self, context: ExtractionContext) -> bool:
        pats = tuple(x for x in self.cfg.rerun_sections if x)
        if not pats:
            return False
        hay = [context.section_uid, context.section_name, context.hierarchy_path, str(context.doc_index)]
        return any(any(p.lower() in (h or "").lower() for h in hay) for p in pats)

    def _local_path(self, section_uid: str) -> Path:
        return self.local_dir / f"{section_uid.replace(':', '_')}.json"

    def try_load_local(self, doc: SimpleDocument, context: ExtractionContext) -> tuple[KnowledgeGraph, list[str]] | None:
        if not self.enabled() or self.is_fresh_mode() or self.should_rerun_section(context):
            return None
        path = self._local_path(context.section_uid)
        if not path.exists():
            return None
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return None
        meta = payload.get("meta") or {}
        if str(meta.get("section_uid") or "") != context.section_uid:
            return None
        if str(meta.get("doc_hash") or "") != self._doc_hash(doc, context):
            return None
        if str(meta.get("local_signature") or "") != self.local_signature():
            return None
        return _graph_from_payload(payload.get("subgraph") or {}), [str(x) for x in (payload.get("errors") or [])]

    def save_local(self, doc: SimpleDocument, context: ExtractionContext, graph: KnowledgeGraph, errors: list[str]) -> None:
        if not self.enabled():
            return
        path = self._local_path(context.section_uid)
        payload = {
            "meta": {
                "cache_version": CACHE_VERSION,
                "section_uid": context.section_uid,
                "doc_hash": self._doc_hash(doc, context),
                "local_signature": self.local_signature(),
                "software_name": self.cfg.software_name,
                "prompt_profile": self.cfg.prompt_profile,
            },
            "subgraph": _graph_to_payload(graph),
            "errors": list(errors or []),
        }
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
        tmp.replace(path)

    def try_load_pre_global(self, contexts: list[tuple[SimpleDocument, ExtractionContext]]) -> KnowledgeGraph | None:
        if not self.enabled() or self.is_fresh_mode() or not self.cfg.reuse_pre_global_snapshot:
            return None
        if any(self.should_rerun_section(ctx) for _, ctx in contexts):
            return None
        path = self.merged_dir / 'pre_global_graph.json'
        if not path.exists():
            return None
        try:
            payload = json.loads(path.read_text(encoding='utf-8'))
        except Exception:
            return None
        meta = payload.get('meta') or {}
        if str(meta.get('aggregate_doc_hash') or '') != self.aggregate_doc_hash(contexts):
            return None
        if str(meta.get('local_signature') or '') != self.local_signature():
            return None
        return _graph_from_payload(payload.get('graph') or {})

    def save_pre_global(self, contexts: list[tuple[SimpleDocument, ExtractionContext]], graph: KnowledgeGraph) -> None:
        if not self.enabled() or not self.cfg.save_pre_global_snapshot:
            return
        path = self.merged_dir / 'pre_global_graph.json'
        payload = {
            'meta': {
                'cache_version': CACHE_VERSION,
                'aggregate_doc_hash': self.aggregate_doc_hash(contexts),
                'local_signature': self.local_signature(),
                'section_count': len(contexts),
            },
            'graph': _graph_to_payload(graph),
        }
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
        tmp.replace(path)
