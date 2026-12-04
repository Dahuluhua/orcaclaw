from __future__ import annotations

from pathlib import Path

from orca_openclaw.core.paths import project_root, xyz_dir


def molecular_xyz_root() -> Path:
    root = xyz_dir()
    root.mkdir(parents=True, exist_ok=True)
    (root / "_sources").mkdir(parents=True, exist_ok=True)
    return root


def xyz_path_for_label(label: str) -> Path:
    from .text import safe_label

    return molecular_xyz_root() / f"{safe_label(label)}.xyz"


def source_path_for_label(label: str) -> Path:
    from .text import safe_label

    return molecular_xyz_root() / "_sources" / f"{safe_label(label)}.json"


def project_relpath(path: Path) -> str:
    try:
        return path.resolve().relative_to(project_root().resolve()).as_posix()
    except Exception:
        return path.as_posix()
