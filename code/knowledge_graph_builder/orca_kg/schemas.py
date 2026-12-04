from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


def _merge_value(old: Any, new: Any) -> Any:
    if old is None or old == "":
        return new
    if new is None or new == "":
        return old
    if old == new:
        return old

    if isinstance(old, list) and isinstance(new, list):
        merged = old[:]
        for item in new:
            if item not in merged:
                merged.append(item)
        return merged

    if isinstance(old, list):
        return old if new in old else old + [new]

    if isinstance(new, list):
        return [old] + [x for x in new if x != old]

    return old


@dataclass
class GraphNode:
    uid: str
    kind: str
    name: str
    properties: dict[str, Any] = field(default_factory=dict)
    families: set[str] = field(default_factory=set)
    graph_namespace: str = ""
    graph_build_id: str = ""

    def merge(self, other: "GraphNode") -> None:
        self.families.update(other.families)
        if not self.graph_namespace and other.graph_namespace:
            self.graph_namespace = other.graph_namespace
        if not self.graph_build_id and other.graph_build_id:
            self.graph_build_id = other.graph_build_id
        for k, v in other.properties.items():
            self.properties[k] = _merge_value(self.properties.get(k), v)


@dataclass
class GraphRelation:
    start_uid: str
    end_uid: str
    rel_type: str
    properties: dict[str, Any] = field(default_factory=dict)
    graph_namespace: str = ""
    graph_build_id: str = ""

    @property
    def dedup_key(self) -> tuple[str, str, str]:
        return (self.start_uid, self.rel_type, self.end_uid)


@dataclass
class KnowledgeGraph:
    nodes: dict[str, GraphNode] = field(default_factory=dict)
    relations: dict[tuple[str, str, str], GraphRelation] = field(default_factory=dict)
    graph_namespace: str = ""
    graph_build_id: str = ""

    def add_node(self, node: GraphNode) -> None:
        if self.graph_namespace and not node.graph_namespace:
            node.graph_namespace = self.graph_namespace
        if self.graph_build_id and not node.graph_build_id:
            node.graph_build_id = self.graph_build_id
        if node.graph_namespace:
            node.properties.setdefault("graph_namespace", node.graph_namespace)
        if node.graph_build_id:
            node.properties.setdefault("graph_build_id", node.graph_build_id)
        if node.uid in self.nodes:
            self.nodes[node.uid].merge(node)
        else:
            self.nodes[node.uid] = node

    def add_relation(self, relation: GraphRelation) -> None:
        if self.graph_namespace and not relation.graph_namespace:
            relation.graph_namespace = self.graph_namespace
        if self.graph_build_id and not relation.graph_build_id:
            relation.graph_build_id = self.graph_build_id
        if relation.graph_namespace:
            relation.properties.setdefault("graph_namespace", relation.graph_namespace)
        if relation.graph_build_id:
            relation.properties.setdefault("graph_build_id", relation.graph_build_id)
        key = relation.dedup_key
        if key in self.relations:
            for k, v in relation.properties.items():
                self.relations[key].properties[k] = _merge_value(
                    self.relations[key].properties.get(k), v
                )
        else:
            self.relations[key] = relation

    def merge_graph(self, other: "KnowledgeGraph") -> None:
        if not self.graph_namespace and other.graph_namespace:
            self.graph_namespace = other.graph_namespace
        if not self.graph_build_id and other.graph_build_id:
            self.graph_build_id = other.graph_build_id
        for node in other.nodes.values():
            self.add_node(node)
        for relation in other.relations.values():
            self.add_relation(relation)

    def save_json(self, path: str | Path) -> None:
        path = Path(path)
        payload = {
            "graph_namespace": self.graph_namespace,
            "graph_build_id": self.graph_build_id,
            "nodes": [
                {
                    "uid": node.uid,
                    "kind": node.kind,
                    "name": node.name,
                    "properties": self._safe(node.properties),
                    "families": sorted(node.families),
                    "graph_namespace": node.graph_namespace,
                    "graph_build_id": node.graph_build_id,
                }
                for node in self.nodes.values()
            ],
            "relations": [
                {
                    "start_uid": rel.start_uid,
                    "end_uid": rel.end_uid,
                    "rel_type": rel.rel_type,
                    "graph_namespace": rel.graph_namespace,
                    "graph_build_id": rel.graph_build_id,
                    "properties": self._safe(rel.properties),
                }
                for rel in self.relations.values()
            ],
        }
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def summary(self) -> dict[str, Any]:
        kind_count: dict[str, int] = {}
        rel_count: dict[str, int] = {}
        for node in self.nodes.values():
            kind_count[node.kind] = kind_count.get(node.kind, 0) + 1
        for rel in self.relations.values():
            rel_count[rel.rel_type] = rel_count.get(rel.rel_type, 0) + 1

        return {
            "total_nodes": len(self.nodes),
            "total_relations": len(self.relations),
            "node_kinds": kind_count,
            "relation_types": rel_count,
        }

    @staticmethod
    def _safe(value: Any) -> Any:
        if isinstance(value, dict):
            return {k: KnowledgeGraph._safe(v) for k, v in value.items()}
        if isinstance(value, set):
            return sorted(value)
        if isinstance(value, list):
            return [KnowledgeGraph._safe(v) for v in value]
        return value
