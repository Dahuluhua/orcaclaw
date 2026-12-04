"""Deterministic ORCA result indexing helpers.

The package intentionally avoids eager imports so parser startup remains small.
"""

from __future__ import annotations

from importlib import import_module
from typing import Any

_EXPORTS: dict[str, tuple[str, str]] = {
    "DetectedHeading": ("orca_openclaw.results.paged_text", "DetectedHeading"),
    "PageCatalogItem": ("orca_openclaw.results.paged_text", "PageCatalogItem"),
    "PagedTextConfig": ("orca_openclaw.results.paged_text", "PagedTextConfig"),
    "TextPage": ("orca_openclaw.results.paged_text", "TextPage"),
    "load_paged_text_config": ("orca_openclaw.results.paged_text", "load_paged_text_config"),
    "paginate_text": ("orca_openclaw.results.paged_text", "paginate_text"),
}

__all__ = list(_EXPORTS)


def __getattr__(name: str) -> Any:
    try:
        module_name, attribute = _EXPORTS[name]
    except KeyError as exc:  # pragma: no cover - standard module protocol
        raise AttributeError(name) from exc
    value = getattr(import_module(module_name), attribute)
    globals()[name] = value
    return value
