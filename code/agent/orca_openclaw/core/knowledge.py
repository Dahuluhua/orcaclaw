from __future__ import annotations

import re
from pathlib import Path
from typing import Dict, List, Optional

from .paths import knowledge_dir


def _tokens(text: str) -> set[str]:
    return {t.lower() for t in re.findall(r"[A-Za-z0-9_+-]{3,}", text or "")}


def retrieve_notes(query: str, molecule: Optional[str] = None, limit: int = 5) -> Dict[str, object]:
    q = f"{query or ''} {molecule or ''}".strip()
    q_tokens = _tokens(q)
    notes: List[dict] = []
    for path in sorted(knowledge_dir().glob("*.md")):
        text = path.read_text(encoding="utf-8")
        sections = re.split(r"\n(?=##\s+)", text)
        for sec in sections:
            if q_tokens and not (q_tokens & _tokens(sec)):
                continue
            notes.append({"source": path.name, "text": sec.strip()[:1800]})
            if len(notes) >= max(1, int(limit or 5)):
                return {
                    "notes": notes,
                    "boundary": "Local notes are guidance only. Do not claim ORCA results exist unless a tool generated or parsed run artifacts.",
                }
    return {
        "notes": notes,
        "boundary": "Local notes are guidance only. Do not claim ORCA results exist unless a tool generated or parsed run artifacts.",
    }
