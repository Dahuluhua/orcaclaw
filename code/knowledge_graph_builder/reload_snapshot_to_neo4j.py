#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Iterable

from neo4j import GraphDatabase
from neo4j.exceptions import Neo4jError

BATCH_SIZE_NODES = 1000
BATCH_SIZE_RELS = 1000


def sanitize_label(label: str) -> str:
    if not label:
        return "Unknown"
    out = re.sub(r"[^0-9A-Za-z_]", "_", str(label))
    if not out:
        out = "Unknown"
    if out[0].isdigit():
        out = f"K_{out}"
    return out


def batched(items: list[dict[str, Any]], size: int) -> Iterable[list[dict[str, Any]]]:
    for i in range(0, len(items), size):
        yield items[i:i + size]


def load_snapshot(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("snapshot 顶层不是对象(dict)")
    if "nodes" not in data or "relations" not in data:
        raise ValueError("snapshot 缺少 nodes 或 relations")
    if not isinstance(data["nodes"], list) or not isinstance(data["relations"], list):
        raise ValueError("snapshot 中 nodes/relations 不是列表")
    return data


def build_node_rows(nodes: list[dict[str, Any]], fallback_namespace: str, fallback_build_id: str) -> list[dict[str, Any]]:
    rows = []
    for n in nodes:
        uid = n.get("uid")
        if not uid:
            continue
        kind = str(n.get("kind") or "Unknown")
        props = dict(n.get("properties") or {})
        rows.append(
            {
                "uid": uid,
                "kind": kind,
                "kind_label": sanitize_label(kind),
                "name": n.get("name"),
                "families": list(n.get("families") or []),
                "graph_namespace": n.get("graph_namespace") or fallback_namespace,
                "graph_build_id": n.get("graph_build_id") or fallback_build_id,
                "merged_props": {
                    "uid": uid,
                    "kind": kind,
                    "name": n.get("name"),
                    "families": list(n.get("families") or []),
                    "graph_namespace": n.get("graph_namespace") or fallback_namespace,
                    "graph_build_id": n.get("graph_build_id") or fallback_build_id,
                    **props,
                },
            }
        )
    return rows


def build_rel_rows(rels: list[dict[str, Any]], fallback_namespace: str, fallback_build_id: str) -> list[dict[str, Any]]:
    rows = []
    for r in rels:
        start_uid = r.get("start_uid")
        end_uid = r.get("end_uid")
        rel_type = r.get("rel_type")
        if not start_uid or not end_uid or not rel_type:
            continue
        rows.append(
            {
                "start_uid": start_uid,
                "end_uid": end_uid,
                "rel_type": str(rel_type),
                "rel_type_clean": sanitize_label(str(rel_type)),
                "graph_namespace": r.get("graph_namespace") or fallback_namespace,
                "graph_build_id": r.get("graph_build_id") or fallback_build_id,
                "merged_props": {
                    "graph_namespace": r.get("graph_namespace") or fallback_namespace,
                    "graph_build_id": r.get("graph_build_id") or fallback_build_id,
                    **dict(r.get("properties") or {}),
                },
            }
        )
    return rows


def ensure_constraints(driver, database: str) -> None:
    with driver.session(database=database) as session:
        session.run(
            "CREATE CONSTRAINT kg_node_uid IF NOT EXISTS FOR (n:KGNode) REQUIRE n.uid IS UNIQUE"
        )


def clear_namespace(driver, database: str, namespace: str) -> None:
    with driver.session(database=database) as session:
        session.run(
            "MATCH ()-[r]->() WHERE r.graph_namespace = $ns DELETE r",
            ns=namespace,
        )
        session.run(
            "MATCH (n:KGNode) WHERE n.graph_namespace = $ns DETACH DELETE n",
            ns=namespace,
        )


def write_nodes(driver, database: str, node_rows: list[dict[str, Any]]) -> None:
    with driver.session(database=database) as session:
        for batch in batched(node_rows, BATCH_SIZE_NODES):
            by_label = {}
            for row in batch:
                by_label.setdefault(row["kind_label"], []).append(row)
            for kind_label, rows in by_label.items():
                query = f'''
                UNWIND $rows AS row
                MERGE (n:KGNode:{kind_label} {{uid: row.uid}})
                SET n += row.merged_props
                '''
                session.run(query, rows=rows)


def write_relations(driver, database: str, rel_rows: list[dict[str, Any]]) -> None:
    with driver.session(database=database) as session:
        for batch in batched(rel_rows, BATCH_SIZE_RELS):
            by_type = {}
            for row in batch:
                by_type.setdefault(row["rel_type_clean"], []).append(row)
            for rel_type_clean, rows in by_type.items():
                query = f'''
                UNWIND $rows AS row
                MATCH (a:KGNode {{uid: row.start_uid}})
                MATCH (b:KGNode {{uid: row.end_uid}})
                MERGE (a)-[r:{rel_type_clean}]->(b)
                SET r += row.merged_props
                SET r.rel_type = row.rel_type
                '''
                session.run(query, rows=rows)


def count_written(driver, database: str, namespace: str) -> tuple[int, int]:
    with driver.session(database=database) as session:
        n = session.run(
            "MATCH (x:KGNode {graph_namespace: $ns}) RETURN count(x) AS c",
            ns=namespace,
        ).single()["c"]
        r = session.run(
            "MATCH ()-[x]->() WHERE x.graph_namespace = $ns RETURN count(x) AS c",
            ns=namespace,
        ).single()["c"]
    return int(n), int(r)


def parse_args():
    p = argparse.ArgumentParser(description="从 orca_kg_snapshot.json 重新写入 Neo4j")
    p.add_argument("--snapshot", default="outputs/orca_kg_snapshot.json", help="snapshot JSON 路径")
    p.add_argument("--uri", default=os.getenv("NEO4J_URI", "bolt://localhost:7687"))
    p.add_argument("--user", default=os.getenv("NEO4J_USER", "neo4j"))
    p.add_argument("--password", default=os.getenv("NEO4J_PASSWORD", "password"))
    p.add_argument("--database", default=os.getenv("NEO4J_DATABASE", "chemcompute"))
    p.add_argument("--clear-namespace", action="store_true", help="写入前先清空同 namespace 数据")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    if not args.password:
        print("[ERROR] 缺少 Neo4j 密码。请传 --password 或设置 NEO4J_PASSWORD", file=sys.stderr)
        return 2

    snapshot_path = Path(args.snapshot)
    if not snapshot_path.exists():
        print(f"[ERROR] snapshot 不存在: {snapshot_path}", file=sys.stderr)
        return 2

    print(f"[LOAD] 读取 snapshot: {snapshot_path}")
    data = load_snapshot(snapshot_path)

    graph_namespace = str(data.get("graph_namespace") or "default")
    graph_build_id = str(data.get("graph_build_id") or "")
    raw_nodes = data["nodes"]
    raw_rels = data["relations"]

    print(f"[SNAPSHOT] namespace={graph_namespace} build_id={graph_build_id}")
    print(f"[SNAPSHOT] nodes={len(raw_nodes)} relations={len(raw_rels)}")

    node_rows = build_node_rows(raw_nodes, graph_namespace, graph_build_id)
    rel_rows = build_rel_rows(raw_rels, graph_namespace, graph_build_id)

    print(f"[PREPARED] valid_nodes={len(node_rows)} valid_relations={len(rel_rows)}")

    driver = GraphDatabase.driver(args.uri, auth=(args.user, args.password))
    t0 = time.time()
    try:
        print(f"[NEO4J] 连接 {args.uri} / database={args.database}")
        ensure_constraints(driver, args.database)

        if args.clear_namespace:
            print(f"[NEO4J] 清空 namespace={graph_namespace}")
            clear_namespace(driver, args.database, graph_namespace)

        print("[NEO4J] 写入节点 ...")
        write_nodes(driver, args.database, node_rows)

        print("[NEO4J] 写入关系 ...")
        write_relations(driver, args.database, rel_rows)

        written_nodes, written_rels = count_written(driver, args.database, graph_namespace)
        dt = time.time() - t0
        print(f"[DONE] 写入完成，用时 {dt:.1f}s")
        print(f"[VERIFY] namespace={graph_namespace} nodes={written_nodes} relations={written_rels}")
        return 0
    except Neo4jError as e:
        print(f"[ERROR] Neo4jError: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    finally:
        driver.close()


if __name__ == "__main__":
    raise SystemExit(main())
