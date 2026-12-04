from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any


def find_project_root(start: str | Path | None = None) -> Path:
    """Find the ORCA OpenClaw project root without relying on global env vars.

    Runtime launchers such as the OpenClaw MCP config and workflow plugin may
    still pass/use absolute installation paths. Inside Python code, the project
    root is resolved from an explicit start path or from the current working
    directory, then falls back to the installed package parent.
    """

    cur = Path(start or Path.cwd()).expanduser().resolve()
    if cur.is_file():
        cur = cur.parent

    for candidate in [cur, *cur.parents]:
        has_package = (candidate / "orca_openclaw").is_dir()
        has_configs = (candidate / "configs").is_dir()
        has_pyproject = (candidate / "pyproject.toml").exists()
        if has_package and (has_configs or has_pyproject):
            return candidate

    return Path(__file__).resolve().parents[2]


@lru_cache(maxsize=1)
def _default_project_root() -> Path:
    return find_project_root()


def project_root(start: str | Path | None = None) -> Path:
    return find_project_root(start) if start is not None else _default_project_root()


def outputs_root(root: str | Path | None = None) -> Path:
    base = project_root(root) if root else project_root()
    out = base / "outputs"
    out.mkdir(parents=True, exist_ok=True)
    return out


def runs_root() -> Path:
    root = outputs_root() / "runs"
    root.mkdir(parents=True, exist_ok=True)
    return root


def dataset_path() -> Path:
    return project_root() / "orca_dataset" / "orca_qa_benchmark_v1.json"


def xyz_dir() -> Path:
    return project_root() / "data" / "xyz"


def knowledge_dir() -> Path:
    return project_root() / "data" / "knowledge"


def resolve_project_path(value: str | Path, *, root: str | Path | None = None) -> Path:
    base = project_root(root) if root else project_root()
    p = Path(value).expanduser()
    return p.resolve() if p.is_absolute() else (base / p).resolve()


def to_project_relative(path: str | Path, *, root: str | Path | None = None) -> str:
    base = project_root(root) if root else project_root()
    p = Path(path).expanduser()
    if not p.is_absolute():
        return p.as_posix()
    try:
        return p.resolve().relative_to(base.resolve()).as_posix()
    except Exception:
        return p.name


def normalize_artifact_payload(value: Any, *, root: str | Path | None = None) -> Any:
    """Recursively normalize project-local path strings for artifacts/diagnostics.

    This is intentionally conservative: installer/plugin launch paths and model
    cache paths may be absolute, but memory artifacts should not persist project
    absolute paths when they are clearly under the project tree.
    """

    if isinstance(value, dict):
        return {str(k): normalize_artifact_payload(v, root=root) for k, v in value.items()}
    if isinstance(value, list):
        return [normalize_artifact_payload(v, root=root) for v in value]
    if isinstance(value, str):
        markers = ("/outputs/", "/configs/", "/orca_openclaw/", "\\outputs\\", "\\configs\\")
        if any(marker in value for marker in markers):
            return to_project_relative(value, root=root)
    return value
