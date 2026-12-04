from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Sequence

from orca_openclaw.core.paths import project_root

_DEFAULT_CONFIG_RELATIVE_PATH = Path("configs") / "orca_output_reader.default.json"


@dataclass(frozen=True)
class SeparatorRule:
    character: str
    minimum_run: int
    max_inner_lines: int
    minimum_inline_side_run: int
    framed: bool = True
    inline: bool = True


@dataclass(frozen=True)
class PagedTextConfig:
    page_chars: int
    minimum_page_chars: int
    catalog_page_size: int
    catalog_label_chars: int
    catalog_landmark_limit: int
    heading_text_max_chars: int
    page_id_prefix: str
    page_id_width: int
    separator_rules: tuple[SeparatorRule, ...]


@dataclass(frozen=True)
class DetectedHeading:
    start_char: int
    end_char: int
    text: str
    kind: str
    separator: str


@dataclass(frozen=True)
class TextPage:
    page_id: str
    start_char: int
    end_char: int
    text: str
    label: str
    landmarks: tuple[str, ...]
    landmark_count: int
    part: int
    part_count: int


@dataclass(frozen=True)
class PageCatalogItem:
    page_id: str
    label: str
    chars: int
    part: int
    part_count: int
    landmarks: tuple[str, ...]
    landmark_count: int


def load_paged_text_config(
    *,
    root: str | Path | None = None,
    config_path: str | Path | None = None,
) -> PagedTextConfig:
    """Load paging behavior from a project JSON file.

    No environment variables or process-global mutable settings are consulted.
    An explicit config_path is accepted for tests and alternate installations;
    normal runtime uses configs/orca_output_reader.default.json.
    """

    base = project_root(root) if root is not None else project_root()
    path = Path(config_path).expanduser() if config_path is not None else base / _DEFAULT_CONFIG_RELATIVE_PATH
    if not path.is_absolute():
        path = (base / path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Paged output reader config does not exist: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Paged output reader config must be a JSON object: {path}")

    page_chars = _bounded_int(data.get("page_chars"), 8000, 1000, 200_000)
    minimum_page_chars = _bounded_int(data.get("minimum_page_chars"), min(3200, page_chars), 1, page_chars)
    catalog_page_size = _bounded_int(data.get("catalog_page_size"), 24, 1, 200)
    catalog_label_chars = _bounded_int(data.get("catalog_label_chars"), 88, 24, 300)
    catalog_landmark_limit = _bounded_int(data.get("catalog_landmark_limit"), 4, 0, 12)
    heading_text_max_chars = _bounded_int(data.get("heading_text_max_chars"), 160, 8, 1000)
    page_id_width = _bounded_int(data.get("page_id_width"), 4, 2, 10)
    page_id_prefix = str(data.get("page_id_prefix") or "P").strip()
    if not page_id_prefix or len(page_id_prefix) > 8 or not page_id_prefix.isalnum():
        raise ValueError("page_id_prefix must be 1-8 alphanumeric characters")

    raw_rules = data.get("separator_rules")
    if not isinstance(raw_rules, list) or not raw_rules:
        raise ValueError("separator_rules must be a non-empty list")
    rules: list[SeparatorRule] = []
    seen: set[str] = set()
    for raw in raw_rules:
        if not isinstance(raw, dict):
            raise ValueError("Each separator_rules entry must be a JSON object")
        character = str(raw.get("character") or "")
        if len(character) != 1 or character.isspace():
            raise ValueError("separator_rules.character must be one non-whitespace character")
        if character in seen:
            raise ValueError(f"Duplicate separator rule for {character!r}")
        seen.add(character)
        framed = bool(raw.get("framed", True))
        inline = bool(raw.get("inline", True))
        if not framed and not inline:
            raise ValueError(f"Separator rule {character!r} enables neither framed nor inline headings")
        rules.append(
            SeparatorRule(
                character=character,
                minimum_run=_bounded_int(raw.get("minimum_run"), 8, 3, 500),
                max_inner_lines=_bounded_int(raw.get("max_inner_lines"), 2, 1, 8),
                minimum_inline_side_run=_bounded_int(raw.get("minimum_inline_side_run"), 3, 2, 200),
                framed=framed,
                inline=inline,
            )
        )

    return PagedTextConfig(
        page_chars=page_chars,
        minimum_page_chars=minimum_page_chars,
        catalog_page_size=catalog_page_size,
        catalog_label_chars=catalog_label_chars,
        catalog_landmark_limit=catalog_landmark_limit,
        heading_text_max_chars=heading_text_max_chars,
        page_id_prefix=page_id_prefix,
        page_id_width=page_id_width,
        separator_rules=tuple(rules),
    )


def paginate_text(text: str, config: PagedTextConfig) -> tuple[list[TextPage], list[DetectedHeading]]:
    """Split arbitrary text into ordered, lossless, bounded pages.

    Separator-shaped headings are only soft page boundaries and catalog labels.
    Text content is never interpreted, summarized, classified, or discarded.
    Concatenating page.text in order always reproduces the input string exactly.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")
    headings = detect_separator_headings(text, config)
    raw_ranges = _page_ranges(text, headings, config)
    pages = _build_pages(text, raw_ranges, headings, config)
    if "".join(page.text for page in pages) != text:
        raise AssertionError("Paged text reconstruction mismatch")
    return pages, headings


def detect_separator_headings(text: str, config: PagedTextConfig) -> list[DetectedHeading]:
    lines = text.splitlines(keepends=True)
    offsets: list[int] = []
    cursor = 0
    for line in lines:
        offsets.append(cursor)
        cursor += len(line)

    by_char = {rule.character: rule for rule in config.separator_rules}
    headings: list[DetectedHeading] = []
    consumed_lines: set[int] = set()

    for index, line in enumerate(lines):
        if index in consumed_lines:
            continue
        stripped = line.strip()
        if not stripped:
            continue
        rule = _pure_separator_rule(stripped, by_char)
        if rule is None or not rule.framed:
            continue
        upper = min(len(lines), index + rule.max_inner_lines + 2)
        for closing in range(index + 2, upper):
            closing_stripped = lines[closing].strip()
            if not _is_separator_run(closing_stripped, rule.character, rule.minimum_run):
                continue
            inner_lines = lines[index + 1 : closing]
            if not inner_lines or len(inner_lines) > rule.max_inner_lines:
                continue
            label = _clean_framed_label(inner_lines, rule.character, config.heading_text_max_chars)
            if not label:
                continue
            headings.append(
                DetectedHeading(
                    start_char=offsets[index],
                    end_char=offsets[closing] + len(lines[closing]),
                    text=label,
                    kind="framed",
                    separator=rule.character,
                )
            )
            consumed_lines.update(range(index, closing + 1))
            break

    for index, line in enumerate(lines):
        if index in consumed_lines:
            continue
        stripped = line.strip()
        if not stripped:
            continue
        for rule in config.separator_rules:
            if not rule.inline:
                continue
            label = _inline_enclosed_label(
                stripped,
                rule.character,
                rule.minimum_inline_side_run,
                config.heading_text_max_chars,
            )
            if not label:
                continue
            headings.append(
                DetectedHeading(
                    start_char=offsets[index],
                    end_char=offsets[index] + len(line),
                    text=label,
                    kind="inline",
                    separator=rule.character,
                )
            )
            break

    headings.sort(key=lambda item: (item.start_char, item.end_char, item.text))
    deduped: list[DetectedHeading] = []
    seen: set[tuple[int, int, str]] = set()
    for heading in headings:
        key = (heading.start_char, heading.end_char, heading.text)
        if key in seen:
            continue
        seen.add(key)
        deduped.append(heading)
    return deduped


def catalog_item(page: TextPage) -> PageCatalogItem:
    return PageCatalogItem(
        page_id=page.page_id,
        label=page.label,
        chars=len(page.text),
        part=page.part,
        part_count=page.part_count,
        landmarks=page.landmarks,
        landmark_count=page.landmark_count,
    )


def _page_ranges(
    text: str,
    headings: Sequence[DetectedHeading],
    config: PagedTextConfig,
) -> list[tuple[int, int]]:
    if not text:
        return [(0, 0)]
    heading_starts = sorted({h.start_char for h in headings if 0 < h.start_char < len(text)})
    ranges: list[tuple[int, int]] = []
    start = 0
    while start < len(text):
        hard_end = min(len(text), start + config.page_chars)
        if hard_end >= len(text):
            ranges.append((start, len(text)))
            break
        soft_start = min(hard_end, start + config.minimum_page_chars)
        boundary = _last_value_between(heading_starts, soft_start, hard_end)
        if boundary is None:
            boundary = _fallback_text_boundary(text, start, soft_start, hard_end)
        if boundary <= start:
            boundary = hard_end
        ranges.append((start, boundary))
        start = boundary
    return ranges


def _build_pages(
    text: str,
    ranges: Sequence[tuple[int, int]],
    headings: Sequence[DetectedHeading],
    config: PagedTextConfig,
) -> list[TextPage]:
    drafts: list[dict[str, Any]] = []
    for number, (start, end) in enumerate(ranges, start=1):
        inside = [h for h in headings if start <= h.start_char < end]
        previous = _last_heading_at_or_before(headings, start)
        label, landmarks = _page_label(inside, previous, config)
        drafts.append(
            {
                "page_id": f"{config.page_id_prefix}{number:0{config.page_id_width}d}",
                "start_char": start,
                "end_char": end,
                "text": text[start:end],
                "label": label,
                "landmarks": landmarks,
                "landmark_count": len(inside),
                "anchor": previous.text if previous and not inside else (inside[0].text if inside else (previous.text if previous else "Output")),
            }
        )

    part_map: dict[int, tuple[int, int]] = {}
    cursor = 0
    while cursor < len(drafts):
        anchor = str(drafts[cursor]["anchor"])
        end = cursor + 1
        while end < len(drafts) and str(drafts[end]["anchor"]) == anchor:
            end += 1
        count = end - cursor
        for part, idx in enumerate(range(cursor, end), start=1):
            part_map[idx] = (part, count)
        cursor = end

    pages: list[TextPage] = []
    for idx, draft in enumerate(drafts):
        part, part_count = part_map[idx]
        label = str(draft["label"])
        if not draft["landmarks"] and part_count > 1:
            suffix = f" · {part}/{part_count}"
            label = _shorten(label, max(8, config.catalog_label_chars - len(suffix))) + suffix
        pages.append(
            TextPage(
                page_id=str(draft["page_id"]),
                start_char=int(draft["start_char"]),
                end_char=int(draft["end_char"]),
                text=str(draft["text"]),
                label=_shorten(label, config.catalog_label_chars),
                landmarks=tuple(draft["landmarks"]),
                landmark_count=int(draft["landmark_count"]),
                part=part,
                part_count=part_count,
            )
        )
    return pages


def _page_label(
    inside: Sequence[DetectedHeading],
    previous: DetectedHeading | None,
    config: PagedTextConfig,
) -> tuple[str, tuple[str, ...]]:
    limit = config.catalog_landmark_limit
    landmarks_all = [_shorten(h.text, config.catalog_label_chars) for h in inside]
    if limit <= 0:
        landmarks: list[str] = []
    elif len(landmarks_all) <= limit:
        landmarks = landmarks_all
    elif limit == 1:
        landmarks = [landmarks_all[0]]
    else:
        landmarks = landmarks_all[: limit - 1] + [landmarks_all[-1]]

    if inside:
        first = inside[0].text
        last = inside[-1].text
        label = first if first == last else f"{first} → {last}"
    elif previous:
        label = previous.text
    else:
        label = "Output"
    return _shorten(label, config.catalog_label_chars), tuple(landmarks)


def _pure_separator_rule(stripped: str, rules: dict[str, SeparatorRule]) -> SeparatorRule | None:
    if not stripped:
        return None
    first = stripped[0]
    rule = rules.get(first)
    if rule is None:
        return None
    return rule if _is_separator_run(stripped, first, rule.minimum_run) else None


def _is_separator_run(value: str, character: str, minimum_run: int) -> bool:
    return len(value) >= minimum_run and set(value) == {character}


def _clean_framed_label(lines: Sequence[str], character: str, max_chars: int) -> str:
    cleaned: list[str] = []
    for line in lines:
        value = line.strip()
        if not value:
            continue
        value = value.strip(character).strip()
        if not value:
            continue
        cleaned.append(" ".join(value.split()))
    label = " / ".join(cleaned)
    if not label or len(label) > max_chars:
        return ""
    return label


def _inline_enclosed_label(value: str, character: str, minimum_side_run: int, max_chars: int) -> str:
    left = 0
    while left < len(value) and value[left] == character:
        left += 1
    right = 0
    while right < len(value) - left and value[len(value) - 1 - right] == character:
        right += 1
    if left < minimum_side_run or right < minimum_side_run:
        return ""
    inner = value[left : len(value) - right].strip()
    if not inner or set(inner) <= {character}:
        return ""
    label = " ".join(inner.split())
    if len(label) > max_chars:
        return ""
    return label


def _fallback_text_boundary(text: str, start: int, soft_start: int, hard_end: int) -> int:
    blank = text.rfind("\n\n", soft_start, hard_end)
    if blank >= soft_start:
        return blank + 2
    newline = text.rfind("\n", soft_start, hard_end)
    if newline >= soft_start:
        return newline + 1
    return hard_end


def _last_value_between(values: Sequence[int], lower: int, upper: int) -> int | None:
    selected: int | None = None
    for value in values:
        if value < lower:
            continue
        if value > upper:
            break
        selected = value
    return selected


def _last_heading_at_or_before(headings: Sequence[DetectedHeading], position: int) -> DetectedHeading | None:
    selected: DetectedHeading | None = None
    for heading in headings:
        if heading.start_char > position:
            break
        selected = heading
    return selected


def _shorten(value: Any, limit: int) -> str:
    text = " ".join(str(value or "").split())
    if len(text) <= limit:
        return text
    if limit <= 1:
        return text[:limit]
    return text[: limit - 1].rstrip() + "…"


def _bounded_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        number = default
    return max(minimum, min(number, maximum))
