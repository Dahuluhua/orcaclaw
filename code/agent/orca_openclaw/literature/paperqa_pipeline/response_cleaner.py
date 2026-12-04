#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clean PaperQA responses for user-facing CLI output."""

from __future__ import annotations

import re
from typing import Any


def strip_paperqa_citations(text: str) -> str:
    if not text:
        return text
    text = re.sub(
        r"\s*\([^()]*?(?:pages?\s+\d+(?:-\d+)?)[^()]*?\)",
        "",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        r"\s*\((?:pqac-[a-f0-9]+(?:,\s*)?)+\)",
        "",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def get_clean_answer(response: Any) -> str:
    session = getattr(response, "session", None)
    answer = (
        getattr(session, "answer", None)
        or getattr(response, "answer", None)
        or getattr(response, "raw_answer", None)
        or getattr(response, "formatted_answer", None)
        or str(response)
    )
    return strip_paperqa_citations(str(answer))


def get_sources_from_response(response: Any) -> list[str]:
    sources: list[str] = []
    seen: set[str] = set()

    session = getattr(response, "session", None)
    contexts = getattr(session, "contexts", None) if session is not None else None
    if contexts is None:
        contexts = getattr(response, "context", None)

    for ctx in contexts or []:
        text_obj = getattr(ctx, "text", None)
        doc = getattr(text_obj, "doc", None) if text_obj is not None else None
        if doc is None:
            doc = getattr(ctx, "doc", None)
        if doc is None:
            continue

        citation = str(getattr(doc, "citation", "") or "")
        citation = citation.replace("Unknown authors. ", "").replace("Unknown journal, Unknown year. ", "").strip()
        dockey = str(getattr(doc, "dockey", "") or "").strip()
        docname = str(getattr(doc, "docname", "") or "").strip()

        key = citation or docname or dockey
        if not key or key in seen:
            continue
        seen.add(key)
        sources.append(key)

    return sources
