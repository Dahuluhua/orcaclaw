from __future__ import annotations

import json
import shutil
import sys
import traceback
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any
from orca_kg.utils import _make_run_dir


class Tee:
    """Write to multiple streams at the same time."""

    def __init__(self, *streams):
        self.streams = streams

    def write(self, data: str) -> None:
        for stream in self.streams:
            stream.write(data)
            stream.flush()

    def flush(self) -> None:
        for stream in self.streams:
            stream.flush()

    def isatty(self) -> bool:
        return any(getattr(stream, "isatty", lambda: False)() for stream in self.streams)


def _jsonable(obj: Any) -> Any:
    if is_dataclass(obj):
        return asdict(obj)
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple, set)):
        return [_jsonable(x) for x in obj]
    return obj


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(_jsonable(data), f, ensure_ascii=False, indent=2)


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _write_lines(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for line in lines:
            f.write(f"{line}\n")


def _purge_pycache(root: Path) -> None:
    for p in root.rglob("__pycache__"):
        shutil.rmtree(p, ignore_errors=True)


def _print_banner(cfg) -> None:
    print("=" * 80)
    print("Orca Manual KG Demo (Logged)")
    print("=" * 80)
    print(f"[1] 文档目录: {cfg.root_directory}")
    print(f"[2] 输出目录: {cfg.output_dir}")
    print(f"[3] 是否写入 Neo4j: {cfg.enable_neo4j}")
    print(f"[4] NEO4J_DATABASE: {cfg.neo4j_database}")
    print(f"[5] 文档限制 LIMIT_DOCS: {cfg.limit_docs or '不限制'}")
    print(f"[6] 是否启用 LLM: {cfg.use_llm}")
    print(f"[7] 是否仅使用 LLM: {cfg.llm_only}")
    print(f"[8] LLM_PROVIDER: {cfg.llm_provider}")
    print(f"[9] LLM_MODEL: {cfg.llm_model}")
    print(f"[10] LLM_MAX_CHARS: {cfg.llm_max_chars}")
    print(f"[11] ENABLE_PARALLEL: {cfg.enable_parallel}")
    print(f"[12] MAX_WORKERS: {cfg.max_workers}")
    print(f"[13] SHOW_PROGRESS: {cfg.show_progress}")
    print(f"[14] ENABLE_ROUTER: {cfg.enable_router}")
    print(f"[14.1] ENABLE_CACHE_RESUME: {cfg.enable_cache_resume}")
    print(f"[14.2] CACHE_MODE: {cfg.cache_mode}")
    print(f"[14.3] CACHE_TAG: {cfg.cache_tag}")
    print(f"[15] ENABLE_VALIDATOR: {cfg.enable_validator}")
    print(f"[16] ENABLE_RULE_FALLBACK: {cfg.enable_rule_fallback}")
    print(f"[17] FORCE_AGENTS: {','.join(cfg.force_agents) if cfg.force_agents else '(auto)'}")
    print(f"[18] PROMPT_DIR: {cfg.prompt_dir}")
    print(f"[19] GRAPH_NAMESPACE: {cfg.graph_namespace}")
    print(f"[20] GRAPH_BUILD_ID: {cfg.graph_build_id or '(auto/empty)'}")
    print(f"[21] ENABLE_GLOBAL_PROCESSING: {cfg.enable_global_processing}")
    print(f"[22] ENABLE_GLOBAL_FUSION: {cfg.enable_global_fusion}")
    print(f"[23] ENABLE_GLOBAL_VALIDATOR: {cfg.enable_global_validator}")
    print(f"[24] ENABLE_GLOBAL_JUDGE: {cfg.enable_global_judge}")
    print("-" * 80)


def main() -> None:
    project_root = Path(__file__).resolve().parent

    from orca_kg.agent import OrcaKnowledgeGraphAgent
    from orca_kg.config import DemoConfig
    from orca_kg.loader import load_documents

    cfg = DemoConfig.from_env()
    Path(cfg.output_dir).mkdir(parents=True, exist_ok=True)

    run_dir = _make_run_dir(cfg.output_dir)
    log_path = run_dir / "run.log"
    config_path = run_dir / "config.json"
    summary_path = run_dir / "summary.json"
    errors_path = run_dir / "errors.txt"
    traceback_path = run_dir / "traceback.txt"

    with log_path.open("w", encoding="utf-8") as log_file:
        tee_stdout = Tee(sys.stdout, log_file)
        tee_stderr = Tee(sys.stderr, log_file)

        with redirect_stdout(tee_stdout), redirect_stderr(tee_stderr):
            print(f"[RUN_DIR] {run_dir}")
            print(f"[LOG_FILE] {log_path}")
            # _write_json(config_path, cfg)
            _print_banner(cfg)

            graph = None
            agent = None

            try:
                docs = load_documents(cfg.root_directory, limit_docs=cfg.limit_docs)
                print(f"[LOAD] 已加载文档数: {len(docs)}")

                agent = OrcaKnowledgeGraphAgent(cfg)
                graph = agent.build(docs)

                json_path = Path(cfg.output_dir) / "orca_kg_snapshot.json"
                graph.save_json(json_path)
                print(f"[SAVE] 图谱 JSON 已导出: {json_path}")

                snapshot_copy = run_dir / "orca_kg_snapshot.json"
                if json_path.exists():
                    shutil.copy2(json_path, snapshot_copy)

                print("-" * 80)
                print("[SUMMARY]")
                summary = graph.summary()
                for k, v in summary.items():
                    print(f"  - {k}: {v}")
                _write_json(summary_path, summary)

                all_errors: list[str] = []
                if agent.last_errors:
                    print(f"  - extraction_errors: {len(agent.last_errors)}")
                    for err in agent.last_errors:
                        print(f"    * {err}")
                    all_errors.extend(agent.last_errors)
                _write_lines(errors_path, all_errors)

                if cfg.enable_neo4j:
                    print("-" * 80)
                    print("[NEO4J] 开始写入 Neo4j ...")
                    try:
                        from orca_kg.neo4j_store import Neo4jStore
                        store = Neo4jStore(
                            uri=cfg.neo4j_uri,
                            user=cfg.neo4j_user,
                            password=cfg.neo4j_password,
                            database=cfg.neo4j_database,
                            graph_namespace=cfg.graph_namespace,
                            graph_build_id=cfg.graph_build_id,
                        )
                        store.write_graph(graph)
                        store.close()
                        print("[NEO4J] 写入完成。")
                    except Exception as exc:
                        print("[WARN] Neo4j 写入失败，但本地 JSON 已成功导出。")
                        print(f"[WARN] {exc}")
                        traceback.print_exc()

                print("=" * 80)
                print("Demo 执行结束。")
                print(f"[ARTIFACTS] 运行日志目录: {run_dir}")

            except Exception as exc:
                print("=" * 80)
                print("[FATAL] Demo 主流程执行失败")
                print(f"[FATAL] {exc}")
                tb = traceback.format_exc()
                print(tb)
                _write_text(traceback_path, tb)
                if agent is not None and getattr(agent, "last_errors", None):
                    _write_lines(errors_path, list(agent.last_errors))
                print(f"[ARTIFACTS] 运行日志目录: {run_dir}")
                raise


if __name__ == "__main__":
    main()
