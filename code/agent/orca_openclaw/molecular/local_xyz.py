from __future__ import annotations

from pathlib import Path
from typing import Any

from orca_openclaw.core.paths import project_root, xyz_dir

from .text import name_keys


def geometry_roots(include_outputs: bool = False):
    root = project_root()
    yield xyz_dir()
    yield root / "data" / "molecule_dataset" / "xyz"
    if include_outputs:
        yield root / "outputs" / "runs"


def relpath(path: Path) -> str:
    try:
        return path.resolve().relative_to(project_root().resolve()).as_posix()
    except Exception:
        return path.as_posix()


def xyz_match_keys(path: Path) -> set[str]:
    return name_keys(path.stem) | name_keys(path.name)


def exact_name_matches(query: str | None, haystack_keys: set[str]) -> bool:
    qkeys = name_keys(str(query or ""))
    if not qkeys:
        return True
    return bool(qkeys & haystack_keys)


def search_local_xyz_exact(query: str | None = None, *, limit: int = 50, include_outputs: bool = False, validate_fn=None) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    seen: set[str] = set()
    for root in geometry_roots(include_outputs=include_outputs):
        if not root.exists():
            continue
        for xyz in sorted(root.rglob("*.xyz")):
            key = str(xyz.resolve())
            if key in seen:
                continue
            seen.add(key)
            if query and not exact_name_matches(query, xyz_match_keys(xyz)):
                continue
            validation: dict[str, Any] = {"valid": True, "atom_count": 0}
            if validate_fn is not None:
                validation = validate_fn(xyz.read_text(encoding="utf-8", errors="ignore"))
            items.append({
                "molecule": xyz.stem,
                "filename": xyz.name,
                "relpath": relpath(xyz),
                "valid_xyz": bool(validation.get("valid")),
                "atom_count": int(validation.get("atom_count", 0)) if validation.get("valid") else 0,
                "match_mode": "local_exact_name",
            })
            if len(items) >= max(1, int(limit)):
                return items
    return items


def find_first_local_xyz_exact(name_terms: list[str], *, validate_fn=None) -> dict[str, Any] | None:
    for term in name_terms:
        hits = search_local_xyz_exact(term, limit=1, include_outputs=False, validate_fn=validate_fn)
        if hits:
            item = dict(hits[0])
            item.pop("filename", None)
            item.pop("valid_xyz", None)
            item["xyz_filename"] = Path(str(item.get("relpath") or "")).name
            return item
    return None
