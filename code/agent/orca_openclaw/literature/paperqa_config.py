from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.paths import project_root, resolve_project_path
from orca_openclaw.literature.paperqa_pipeline.common import (
    LibraryPaths,
    ensure_library_dirs,
    resolve_library,
)


MAX_TOOL_TARGET_PAPERS = 10
INGEST_FRESHNESS_SECONDS = 3600
DEFAULT_PROVIDERS = ("openalex", "arxiv", "europepmc", "crossref")


@dataclass(frozen=True)
class QueryConfig:
    search_count: int = 30
    evidence_k: int = 18
    answer_max_sources: int = 8


@dataclass(frozen=True)
class IngestConfig:
    target_papers: int = MAX_TOOL_TARGET_PAPERS
    providers: tuple[str, ...] = DEFAULT_PROVIDERS
    timeout_per_download: int = 75
    max_mb: int = 120
    openalex_api_key_env: str = "OPENALEX_API_KEY"


@dataclass(frozen=True)
class LlmConfig:
    model: str
    api_base: str
    api_key_env: str
    temperature: float
    timeout_seconds: int


@dataclass(frozen=True)
class LiteratureRuntimeConfig:
    config_path: Path
    default_library: str
    selected_library: str
    libraries_root: Path
    query: QueryConfig
    ingest: IngestConfig
    llm: LlmConfig
    embedding_model: str
    library_paths: LibraryPaths


def default_literature_config_path() -> Path:
    return project_root() / "configs" / "literature_qa.paperqa.json"


def resolve_config_path(config_path: Optional[str | Path] = None) -> Path:
    path = Path(config_path).expanduser() if config_path else default_literature_config_path()
    return path if path.is_absolute() else (project_root() / path).resolve()


def _as_int(value: Any, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return int(default)


def _as_float(value: Any, default: float) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return float(default)


def clamp_target_papers(value: Any, default: int = MAX_TOOL_TARGET_PAPERS) -> int:
    return max(1, min(MAX_TOOL_TARGET_PAPERS, _as_int(value, default)))


def load_raw_literature_config(config_path: Optional[str | Path] = None) -> tuple[Path, dict[str, Any]]:
    path = resolve_config_path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Literature QA config not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Literature QA config must be a JSON object: {path}")
    return path, data


def load_literature_runtime_config(
    *,
    config_path: Optional[str | Path] = None,
    library: Optional[str] = None,
    create_dirs: bool = False,
) -> LiteratureRuntimeConfig:
    config_file, cfg = load_raw_literature_config(config_path)
    root = project_root()
    libraries_root = resolve_project_path(
        cfg.get("libraries_root") or "data/literature/libraries",
        root=root,
    )

    default_library = str(cfg.get("default_library") or "chem_autonomous").strip()
    selected_library = str(library or default_library).strip()
    if not selected_library:
        raise ValueError("Literature library name is required.")
    library_paths = resolve_library(selected_library, libraries_root)
    if create_dirs:
        ensure_library_dirs(library_paths)

    query_cfg = dict(cfg.get("query") or {})
    query = QueryConfig(
        search_count=max(1, min(60, _as_int(query_cfg.get("search_count"), 30))),
        evidence_k=max(5, min(60, _as_int(query_cfg.get("evidence_k"), 18))),
        answer_max_sources=max(1, min(20, _as_int(query_cfg.get("answer_max_sources"), 8))),
    )

    ingest_cfg = dict(cfg.get("ingest") or {})
    providers_value = ingest_cfg.get("providers") or DEFAULT_PROVIDERS
    if isinstance(providers_value, str):
        providers = tuple(item.strip() for item in providers_value.split(",") if item.strip())
    else:
        providers = tuple(str(item).strip() for item in providers_value if str(item).strip())
    ingest = IngestConfig(
        target_papers=clamp_target_papers(ingest_cfg.get("target_papers", MAX_TOOL_TARGET_PAPERS)),
        providers=providers or DEFAULT_PROVIDERS,
        timeout_per_download=max(1, _as_int(ingest_cfg.get("timeout_per_download"), 75)),
        max_mb=max(1, _as_int(ingest_cfg.get("max_mb"), 120)),
        openalex_api_key_env=str(ingest_cfg.get("openalex_api_key_env") or "OPENALEX_API_KEY").strip()
        or "OPENALEX_API_KEY",
    )

    llm_cfg = dict(cfg.get("llm") or {})
    llm = LlmConfig(
        model=str(llm_cfg.get("model") or 'openai/deepseek-v4.1-flash').strip(),
        api_base=str(llm_cfg.get("api_base") or "").strip(),
        api_key_env=str(llm_cfg.get("api_key_env") or "").strip(),
        temperature=_as_float(llm_cfg.get("temperature"), 0.1),
        timeout_seconds=max(1, _as_int(llm_cfg.get("timeout_seconds"), 900)),
    )

    return LiteratureRuntimeConfig(
        config_path=config_file,
        default_library=default_library,
        selected_library=selected_library,
        libraries_root=libraries_root,
        query=query,
        ingest=ingest,
        llm=llm,
        embedding_model=str(cfg.get("embedding_model") or "st-multi-qa-MiniLM-L6-cos-v1").strip(),
        library_paths=library_paths,
    )


def list_literature_libraries(*, config_path: Optional[str | Path] = None) -> dict[str, Any]:
    runtime = load_literature_runtime_config(config_path=config_path, create_dirs=False)
    names = (
        [item.name for item in sorted(runtime.libraries_root.iterdir(), key=lambda path: path.name.lower()) if item.is_dir()]
        if runtime.libraries_root.exists()
        else []
    )
    return {
        "default_library": runtime.default_library,
        "libraries": list(dict.fromkeys([runtime.default_library, *names])),
    }
