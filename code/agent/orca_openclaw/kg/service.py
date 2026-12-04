from __future__ import annotations

from typing import Optional

from .artifact_writer import write_kg_query_artifacts
from .config_loader import load_kg_config
from .serializers import (
    compact_bundle_stats,
    compact_citations,
    compact_literal_match,
    compact_retrieval_evidence,
    compact_version_evidence,
    manual_source_versions,
)


def _artifact_refs_to_dicts(items: list) -> list[dict]:
    """Make prompt-facing artifact refs JSON-safe across worker process boundary."""
    out: list[dict] = []
    for item in items or []:
        if hasattr(item, "to_dict"):
            try:
                data = item.to_dict()
            except Exception:
                continue
            if isinstance(data, dict) and data.get("kind") and data.get("relpath"):
                out.append(data)
        elif isinstance(item, dict) and item.get("kind") and item.get("relpath"):
            data = {"kind": str(item.get("kind")), "relpath": str(item.get("relpath"))}
            if item.get("name"):
                data["name"] = str(item.get("name"))
            out.append(data)
    return out


def inspect_kg_status(*, config_path: Optional[str] = None) -> dict:
    cfg = load_kg_config(config_path)
    status = {
        "neo4j_uri": cfg.neo4j_uri,
        "database": cfg.neo4j_database,
        "graph_namespace": cfg.graph_namespace,
        "retrieval_mode": "llm_assisted" if cfg.use_llm else "deterministic",
    }
    if cfg.use_llm:
        status["llm_model"] = cfg.llm_model
    try:
        from neo4j import GraphDatabase
    except Exception as exc:
        status["connected"] = False
        status["error"] = f"neo4j package unavailable: {exc}"
        return status
    try:
        driver = GraphDatabase.driver(cfg.neo4j_uri, auth=(cfg.neo4j_user, cfg.neo4j_password))
        try:
            with driver.session(database=cfg.neo4j_database) as session:
                session.run("RETURN 1 AS ok").single()
            status["connected"] = True
        finally:
            driver.close()
    except Exception as exc:
        status["connected"] = False
        status["error"] = str(exc)
    return status


def query_orca_manual_kg(*, question: str, run_id: Optional[str] = None, config_path: Optional[str] = None, kg_options: Optional[dict] = None) -> dict:
    question = (question or "").strip()
    if not question:
        raise ValueError("question is required")
    cfg = load_kg_config(config_path, kg_options=kg_options)
    from orca_openclaw.kg_retrieval.agent import Neo4jRetrievalAgent
    agent = Neo4jRetrievalAgent(cfg)
    try:
        answer_payload = agent.ask(question)
    finally:
        agent.close()
    artifacts = []
    if run_id:
        artifacts = write_kg_query_artifacts(run_id=run_id, question=question, answer_payload=answer_payload)
    stats = compact_bundle_stats(answer_payload)
    literal_match = compact_literal_match(answer_payload)
    evidence_groups = compact_retrieval_evidence(answer_payload) if literal_match else {}
    return {
        "answer": str(getattr(answer_payload, "answer", "") or ""),
        "citations": compact_citations(answer_payload),
        "manual_source_versions": manual_source_versions(answer_payload),
        "version_evidence": compact_version_evidence(answer_payload),
        **stats,
        **({"literal_match": literal_match} if literal_match else {}),
        **(
            {
                "direct_evidence": evidence_groups.get("direct", []),
                "related_evidence": evidence_groups.get("related", []),
            }
            if evidence_groups
            else {}
        ),
        "boundary": "KG evidence is ORCA/manual/method guidance unless supported by parsed ORCA outputs.",
        "artifacts": _artifact_refs_to_dicts(artifacts),
    }
