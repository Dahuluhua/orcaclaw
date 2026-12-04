from __future__ import annotations

import re

_SAFE = re.compile(r"[^A-Za-z0-9_.-]+")
_TOKEN = re.compile(r"[^a-z0-9]+")


def safe_label(value: str, default: str = "molecule") -> str:
    text = _SAFE.sub("_", (value or "").strip()).strip("._-")
    return text[:96] or default


def name_keys(value: str) -> set[str]:
    """Return strict whole-name keys; no token splitting and no substring match."""
    raw = (value or "").strip().lower()
    normalized = _TOKEN.sub(" ", raw).strip()
    collapsed = normalized.replace(" ", "")
    underscore = normalized.replace(" ", "_")
    hyphen = normalized.replace(" ", "-")
    compact_raw = re.sub(r"\s+", "", raw)
    return {k for k in {raw, normalized, collapsed, underscore, hyphen, compact_raw} if k}
