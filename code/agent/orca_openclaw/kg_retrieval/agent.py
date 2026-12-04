from __future__ import annotations

from neo4j import GraphDatabase

from .config import RetrievalConfig
from .models import AnswerPayload, RetrievalBundle
from .planner import QueryPlanner
from .queries import build_index_init_statements
from .searcher import Neo4jSearcher
from .synthesizer import AnswerSynthesizer


class Neo4jRetrievalAgent:
    def __init__(self, cfg: RetrievalConfig) -> None:
        self.cfg = cfg
        self.planner = QueryPlanner(cfg)
        self.searcher = Neo4jSearcher(cfg)
        self.synthesizer = AnswerSynthesizer(cfg)

    def close(self) -> None:
        self.searcher.close()

    def init_indexes(self) -> None:
        driver = GraphDatabase.driver(
            self.cfg.neo4j_uri,
            auth=(self.cfg.neo4j_user, self.cfg.neo4j_password),
        )
        try:
            params = {
                "graph_namespace": self.cfg.graph_namespace,
                "use_namespace_filter": self.cfg.enable_namespace_filter and bool(self.cfg.graph_namespace),
            }
            statements = build_index_init_statements(
                rebuild_fulltext_indexes=self.cfg.rebuild_fulltext_indexes,
            )
            with driver.session(database=self.cfg.neo4j_database) as session:
                for stmt in statements:
                    session.run(stmt, params)
        finally:
            driver.close()

    def retrieve(self, question: str) -> RetrievalBundle:
        plan = self.planner.plan(question)
        return self.searcher.search(plan)

    def ask(self, question: str) -> AnswerPayload:
        bundle = self.retrieve(question)
        return self.synthesizer.answer(bundle)
