from __future__ import annotations

import json
import re
from typing import Any

from neo4j import GraphDatabase

from orca_kg.schemas import KnowledgeGraph

_ALLOWED_REL_TYPE = re.compile(r"^[A-Z_][A-Z0-9_]*$")


def _neo4j_safe_value(value: Any) -> Any:
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, set):
        return sorted(_neo4j_safe_value(v) for v in value)
    if isinstance(value, list):
        converted = [_neo4j_safe_value(v) for v in value]
        # neo4j list 属性最好保持同构；复杂对象统一转字符串
        normalized = []
        for item in converted:
            if isinstance(item, (str, int, float, bool)) or item is None:
                normalized.append(item)
            else:
                normalized.append(json.dumps(item, ensure_ascii=False))
        return normalized
    return value


def _sanitize_properties(properties: dict[str, Any]) -> dict[str, Any]:
    safe = {}
    for k, v in (properties or {}).items():
        safe[k] = _neo4j_safe_value(v)
    return safe


class Neo4jStore:
    def __init__(self, uri: str, user: str, password: str, database: str = "neo4j", graph_namespace: str = "orca_manual", graph_build_id: str = "") -> None:
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self.database = database
        self.graph_namespace = graph_namespace
        self.graph_build_id = graph_build_id

    def close(self) -> None:
        self.driver.close()

    def write_graph(self, graph: KnowledgeGraph) -> None:
        with self.driver.session(database=self.database) as session:
            session.run("CREATE CONSTRAINT kg_node_uid IF NOT EXISTS FOR (n:KGNode) REQUIRE n.uid IS UNIQUE")
            for node in graph.nodes.values():
                payload = {
                    "uid": node.uid,
                    "kind": node.kind,
                    "name": node.name,
                    "graph_namespace": node.graph_namespace or self.graph_namespace,
                    "graph_build_id": node.graph_build_id or self.graph_build_id,
                    "families": sorted(node.families),
                    "properties": _sanitize_properties(node.properties),
                }
                session.run(
                    """
                    MERGE (n:KGNode {uid: $uid})
                    SET n.kind = $kind,
                        n.name = $name,
                        n.graph_namespace = $graph_namespace,
                        n.graph_build_id = $graph_build_id,
                        n.families = $families
                    SET n += $properties
                    """,
                    payload,
                )

            for rel in graph.relations.values():
                if not _ALLOWED_REL_TYPE.match(rel.rel_type):
                    raise ValueError(f"非法关系类型: {rel.rel_type}")

                cypher = f"""
                MATCH (a:KGNode {{uid: $start_uid}})
                MATCH (b:KGNode {{uid: $end_uid}})
                MERGE (a)-[r:{rel.rel_type}]->(b)
                SET r += $properties
                """
                session.run(
                    cypher,
                    {
                        "start_uid": rel.start_uid,
                        "end_uid": rel.end_uid,
                        "properties": _sanitize_properties({**rel.properties, "graph_namespace": rel.graph_namespace or self.graph_namespace, "graph_build_id": rel.graph_build_id or self.graph_build_id}),
                    },
                )
