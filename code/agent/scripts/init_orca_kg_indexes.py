#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from orca_openclaw.kg.config_loader import load_kg_config  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description="Initialize ORCA manual KG indexes. This is an admin script, not an OpenClaw MCP tool.")
    ap.add_argument("--config", default=None)
    args = ap.parse_args()
    cfg = load_kg_config(args.config)
    try:
        from orca_openclaw.kg_retrieval.agent import Neo4jRetrievalAgent
    except Exception as exc:
        print(f"Cannot import KG backend: {exc}")
        return 1
    agent = Neo4jRetrievalAgent(cfg)
    try:
        agent.init_indexes()
        print(f"Initialized KG indexes for {cfg.neo4j_uri} / {cfg.neo4j_database} / namespace={cfg.graph_namespace}")
        return 0
    finally:
        agent.close()


if __name__ == "__main__":
    raise SystemExit(main())
