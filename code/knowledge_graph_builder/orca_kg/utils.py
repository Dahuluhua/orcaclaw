from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from typing import Iterable
from datetime import datetime
from pathlib import Path

EN_STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "into", "when", "then",
    "also", "use", "using", "used", "can", "may", "should", "must", "your", "you",
    "are", "is", "be", "or", "to", "of", "in", "on", "by", "as", "an", "a", "it",
    "at", "if", "not", "manual", "chapter", "section", "example", "examples",
    "orca", "command", "commands", "option", "options"
}

ts = datetime.now().strftime("%Y%m%d_%H%M%S")

def stable_uid(prefix: str, *parts: object) -> str:
    raw = "||".join("" if p is None else str(p) for p in parts)
    digest = hashlib.md5(raw.encode("utf-8")).hexdigest()[:16]
    return f"{prefix}:{digest}"


def compact_text(text: str, max_len: int = 280) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= max_len:
        return text
    return text[: max_len - 3] + "..."


def extract_code_blocks(text: str) -> list[str]:
    if not text:
        return []
    pattern = r"```(?:[\w+-]*)\n(.*?)```"
    return [m.strip() for m in re.findall(pattern, text, flags=re.DOTALL)]


def extract_inline_code(text: str) -> list[str]:
    if not text:
        return []
    return [m.strip() for m in re.findall(r"`([^`]+)`", text)]


def extract_options(text: str) -> list[str]:
    return sorted(set(re.findall(r"(?<!\w)(--[a-zA-Z0-9][\w-]*|-[a-zA-Z])(?!\w)", text or "")))


def extract_placeholders(text: str) -> list[str]:
    matches = re.findall(r"(<[^>]+>|\[[^\]]+\]|\{[^}]+\})", text or "")
    cleaned = []
    for item in matches:
        value = item.strip()
        if value and value not in cleaned:
            cleaned.append(value)
    return cleaned


def normalize_name(value: str) -> str:
    value = (value or "").strip()
    value = re.sub(r"\s+", " ", value)
    return value


def safe_json_string(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def split_lines(text: str) -> list[str]:
    return [line.strip() for line in (text or "").splitlines() if line.strip()]


def find_shell_like_commands(text: str) -> list[str]:
    candidates = []
    for line in split_lines(text):
        if line.startswith("$ "):
            line = line[2:].strip()
        if line.startswith("orca "):
            candidates.append(line)
        elif line == "orca":
            candidates.append(line)
    return candidates


def infer_command_name(command_line: str) -> str | None:
    line = normalize_name(command_line)
    if not line:
        return None

    tokens = line.split()
    if not tokens:
        return None
    if tokens[0] != "orca":
        return None

    if len(tokens) >= 2 and not tokens[1].startswith("-"):
        return f"orca {tokens[1]}"
    return "orca"


def make_template(text: str) -> str:
    value = text or ""
    value = re.sub(r'"[^"\n]+"', '"{TEXT}"', value)
    value = re.sub(r"'[^'\n]+'", "'{TEXT}'", value)
    value = re.sub(r"\b\d+\b", "{NUMBER}", value)
    value = re.sub(r"/[A-Za-z0-9_\-./]+", "{PATH}", value)
    value = re.sub(r"<([^>]+)>", lambda m: "{" + m.group(1).strip().upper().replace("-", "_") + "}", value)
    value = re.sub(r"\[([^\]]+)\]", lambda m: "{OPTIONAL_" + m.group(1).strip().upper().replace("-", "_") + "}", value)
    return value.strip()


def extract_emphasis_terms(text: str) -> list[str]:
    bold_terms = re.findall(r"\*\*([^*]+)\*\*", text or "")
    header_like = re.findall(r"^[#]+\s+(.+)$", text or "", flags=re.MULTILINE)
    results = []
    for item in bold_terms + header_like:
        name = normalize_name(item)
        if name and len(name) >= 2 and name not in results:
            results.append(name)
    return results


def tokenize_concepts(text: str) -> list[str]:
    if not text:
        return []

    english_terms = re.findall(r"\b[A-Za-z][A-Za-z0-9_-]{2,}\b", text)
    chinese_terms = re.findall(r"[\u4e00-\u9fff]{2,}", text)

    merged = []
    for term in english_terms + chinese_terms:
        normalized = normalize_name(term)
        lower = normalized.lower()
        if lower in EN_STOPWORDS:
            continue
        if len(normalized) < 2:
            continue
        merged.append(normalized)

    counts = Counter(merged)
    ranked = [term for term, _ in counts.most_common(12)]
    return ranked


def keyword_overlap(left: Iterable[str], right: Iterable[str]) -> float:
    a = set(x.lower() for x in left if x)
    b = set(x.lower() for x in right if x)
    if not a or not b:
        return 0.0
    return len(a & b) / max(len(a | b), 1)


def _make_run_dir(output_dir: str) -> Path:
    run_dir = Path(output_dir) / "run_logs" / ts
    run_dir.mkdir(parents=True, exist_ok=True)
    return run_dir