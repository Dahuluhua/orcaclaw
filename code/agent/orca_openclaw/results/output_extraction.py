from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import regex as regex_engine

from orca_openclaw.core.run_store import artifact_root, safe_artifact_relpath


_FIELD_NAME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,95}$")
_REGEX_TIMEOUT_SECONDS = 0.5
_MAX_FIELDS = 16
_MAX_PATTERN_CHARS = 4000
_MAX_RAW_MATCH_CHARS = 400


class OutputExtractionError(ValueError):
    pass


@dataclass(frozen=True)
class OutputRecord:
    record_id: str
    record: dict[str, Any]
    record_dir: Path
    raw_relpath: str
    raw_text: str
    section_index: dict[str, Any]


@dataclass(frozen=True)
class TextScope:
    text: str
    section_id: str | None
    job_block_id: str | None
    page_ids: tuple[str, ...]
    start_char: int
    end_char: int


def extract_output_fields(
    *,
    run_id: str,
    record_id: str,
    fields: list[dict[str, Any]],
) -> dict[str, Any]:
    """Extract caller-defined values from one exact, already parsed ORCA output.

    This is the single-run portion adapted from the former declarative
    extraction engine. Campaign/template/profile storage is intentionally not
    part of this interface.
    """

    record = _load_record(run_id, record_id)
    specs = _validate_fields(fields)
    extracted = [_extract_field(record, spec) for spec in specs]
    found_count = sum(bool(item.get("found")) for item in extracted)
    if found_count == len(extracted):
        status = "completed"
    elif found_count:
        status = "observed"
    else:
        status = "missing"
    return {
        "status": status,
        "record_id": record.record_id,
        "source_job_id": record.record.get("source_job_id"),
        "source_submission_id": record.record.get("source_submission_id"),
        "source_output_relpath": record.raw_relpath,
        "requested_field_count": len(specs),
        "found_field_count": found_count,
        "fields": extracted,
        "interpretation_scope": (
            "Values are deterministic text extractions with exact source spans. "
            "A matched label and number do not establish scientific meaning, state "
            "identity, method validity, or calculation success; inspect the surrounding "
            "ORCA evidence before interpreting them."
        ),
    }


def _load_record(run_id: str, record_id: str) -> OutputRecord:
    clean_record_id = str(record_id or "").strip()
    if not clean_record_id or not _FIELD_NAME_RE.fullmatch(clean_record_id):
        raise OutputExtractionError("record_id must be an exact parsed ORCA record identifier")
    root = artifact_root(run_id, create=False)
    record_dir = root / "parsed" / "orca_outputs" / clean_record_id
    record = _read_object(record_dir / "output_record.json")
    if not record:
        raise OutputExtractionError(f"parsed ORCA record does not exist: {clean_record_id}")
    raw_relpath = safe_artifact_relpath(
        str((record.get("raw_files") or {}).get("output") or ""),
        default_dir="",
    )
    raw_path = root / raw_relpath
    if not raw_path.is_file():
        raise OutputExtractionError(
            f"parsed ORCA record has no readable raw output: {clean_record_id}"
        )
    return OutputRecord(
        record_id=clean_record_id,
        record=record,
        record_dir=record_dir,
        raw_relpath=raw_relpath,
        raw_text=raw_path.read_text(encoding="utf-8", errors="replace"),
        section_index=_read_object(record_dir / "section_index.json"),
    )


def _validate_fields(fields: list[dict[str, Any]]) -> list[dict[str, Any]]:
    if not isinstance(fields, list) or not fields:
        raise OutputExtractionError("fields must contain at least one extraction request")
    if len(fields) > _MAX_FIELDS:
        raise OutputExtractionError(f"fields accepts at most {_MAX_FIELDS} requests")
    names: set[str] = set()
    validated: list[dict[str, Any]] = []
    for position, raw in enumerate(fields):
        if not isinstance(raw, dict):
            raise OutputExtractionError(f"fields[{position}] must be an object")
        name = str(raw.get("name") or "").strip()
        if not _FIELD_NAME_RE.fullmatch(name):
            raise OutputExtractionError(
                f"fields[{position}].name must use letters, numbers, and underscores"
            )
        if name in names:
            raise OutputExtractionError(f"duplicate field name: {name}")
        names.add(name)
        pattern = str(raw.get("pattern") or "")
        if not pattern or len(pattern) > _MAX_PATTERN_CHARS:
            raise OutputExtractionError(
                f"fields[{position}].pattern must contain 1-{_MAX_PATTERN_CHARS} characters"
            )
        value_type = str(raw.get("value_type") or "number").strip().casefold()
        if value_type not in {"number", "integer", "string", "boolean"}:
            raise OutputExtractionError(
                f"fields[{position}].value_type must be number, integer, string, or boolean"
            )
        match = str(raw.get("match") or "first").strip().casefold()
        if match not in {"first", "last", "minimum", "maximum"}:
            raise OutputExtractionError(
                f"fields[{position}].match must be first, last, minimum, or maximum"
            )
        if match in {"minimum", "maximum"} and value_type not in {"number", "integer"}:
            raise OutputExtractionError(
                f"fields[{position}].match={match} requires a numeric value_type"
            )
        value_group = raw.get("value_group", "value")
        if not isinstance(value_group, (str, int)) or isinstance(value_group, bool):
            raise OutputExtractionError(
                f"fields[{position}].value_group must be a capture name or number"
            )
        validated.append(
            {
                "name": name,
                "pattern": pattern,
                "value_group": value_group,
                "value_type": value_type,
                "match": match,
                "unit": str(raw.get("unit") or "").strip() or None,
                "section_id": str(raw.get("section_id") or "").strip() or None,
                "section_title": str(raw.get("section_title") or "").strip() or None,
                "job_block_id": str(raw.get("job_block_id") or "").strip() or None,
            }
        )
    return validated


def _extract_field(record: OutputRecord, spec: dict[str, Any]) -> dict[str, Any]:
    base = {
        "name": spec["name"],
        "value_type": spec["value_type"],
        "unit": spec.get("unit"),
    }
    try:
        scope = _select_scope(record, spec)
        pattern = regex_engine.compile(
            spec["pattern"],
            regex_engine.IGNORECASE | regex_engine.MULTILINE,
        )
        selected: dict[str, Any] | None = None
        match_count = 0
        try:
            for match in pattern.finditer(scope.text, timeout=_REGEX_TIMEOUT_SECONDS):
                try:
                    raw_value = match.group(spec["value_group"])
                except (IndexError, KeyError) as exc:
                    raise OutputExtractionError(
                        f"capture group {spec['value_group']!r} is unavailable"
                    ) from exc
                value = _cast_value(raw_value, spec["value_type"])
                candidate = {
                    "value": value,
                    "raw_match": _bounded_text(match.group(0)),
                    "captures": {
                        key: _normalize_capture(value)
                        for key, value in match.groupdict().items()
                    },
                    "match_start_char": scope.start_char + match.start(),
                    "match_end_char": scope.start_char + match.end(),
                }
                match_count += 1
                selected = _choose_streamed_match(selected, candidate, spec["match"])
        except TimeoutError as exc:
            raise OutputExtractionError("extraction regex exceeded the execution timeout") from exc
        if selected is None:
            return {
                **base,
                "found": False,
                "reason": "pattern matched no values in the selected scope",
                "scope": _scope_provenance(record, scope),
            }
        return {
            **base,
            "found": True,
            "value": selected["value"],
            "match_policy": spec["match"],
            "match_count": match_count,
            "evidence": {
                key: selected[key]
                for key in (
                    "raw_match",
                    "captures",
                    "match_start_char",
                    "match_end_char",
                )
            },
            "scope": _scope_provenance(record, scope),
        }
    except (OutputExtractionError, regex_engine.error) as exc:
        return {**base, "found": False, "reason": str(exc)}


def _select_scope(record: OutputRecord, spec: dict[str, Any]) -> TextScope:
    sections = [
        item
        for item in record.section_index.get("sections") or []
        if isinstance(item, dict)
    ]
    section_id = spec.get("section_id")
    section_title = spec.get("section_title")
    job_block_id = spec.get("job_block_id")
    if section_id and section_title:
        raise OutputExtractionError("set section_id or section_title, not both")
    if section_id or section_title:
        selected = sections
        if section_id:
            selected = [
                item for item in selected if str(item.get("section_id") or "") == section_id
            ]
        else:
            normalized = _normalize_title(section_title)
            selected = [
                item
                for item in selected
                if _normalize_title(item.get("normalized_title") or item.get("title"))
                == normalized
            ]
        if job_block_id:
            selected = [
                item
                for item in selected
                if str(item.get("job_block_id") or "") == job_block_id
            ]
        if not selected:
            raise OutputExtractionError("the requested output section was not found")
        if len(selected) != 1:
            ids = [str(item.get("section_id") or "") for item in selected[:8]]
            raise OutputExtractionError(
                f"section title is ambiguous; select one exact section_id from {ids}"
            )
        return _scope_from_index_item(record.raw_text, selected[0])
    if job_block_id:
        blocks = [
            item
            for item in record.section_index.get("job_blocks") or []
            if isinstance(item, dict)
            and str(item.get("job_block_id") or "") == job_block_id
        ]
        if len(blocks) != 1:
            raise OutputExtractionError(f"job block was not found: {job_block_id}")
        return _scope_from_index_item(record.raw_text, blocks[0])
    return TextScope(
        text=record.raw_text,
        section_id=None,
        job_block_id=None,
        page_ids=(),
        start_char=0,
        end_char=len(record.raw_text),
    )


def _scope_from_index_item(text: str, item: dict[str, Any]) -> TextScope:
    try:
        start = max(0, int(item.get("start_char") or 0))
        end = min(len(text), int(item.get("end_char") or len(text)))
    except (TypeError, ValueError) as exc:
        raise OutputExtractionError("selected output scope has invalid text bounds") from exc
    if end < start:
        raise OutputExtractionError("selected output scope ends before it starts")
    return TextScope(
        text=text[start:end],
        section_id=str(item.get("section_id") or "").strip() or None,
        job_block_id=str(item.get("job_block_id") or "").strip() or None,
        page_ids=tuple(str(value) for value in item.get("page_ids") or [] if str(value)),
        start_char=start,
        end_char=end,
    )


def _choose_streamed_match(
    selected: dict[str, Any] | None,
    candidate: dict[str, Any],
    policy: str,
) -> dict[str, Any]:
    if selected is None or policy == "last":
        return candidate
    if policy == "first":
        return selected
    if policy == "minimum" and candidate["value"] < selected["value"]:
        return candidate
    if policy == "maximum" and candidate["value"] > selected["value"]:
        return candidate
    return selected


def _cast_value(value: Any, value_type: str) -> Any:
    text = str(value).strip()
    if value_type == "string":
        return text
    if value_type == "boolean":
        normalized = text.casefold()
        if normalized in {"true", "yes", "1"}:
            return True
        if normalized in {"false", "no", "0"}:
            return False
        raise OutputExtractionError(f"value is not boolean: {text!r}")
    try:
        numeric = float(text.replace("D", "E").replace("d", "e"))
    except ValueError as exc:
        raise OutputExtractionError(f"value is not numeric: {text!r}") from exc
    if not math.isfinite(numeric):
        raise OutputExtractionError(f"value is not finite: {text!r}")
    if value_type == "integer":
        if not numeric.is_integer():
            raise OutputExtractionError(f"value is not an integer: {text!r}")
        return int(numeric)
    return numeric


def _scope_provenance(record: OutputRecord, scope: TextScope) -> dict[str, Any]:
    page_ids = list(scope.page_ids)
    shown_page_ids = (
        page_ids
        if len(page_ids) <= 8
        else page_ids[:3] + page_ids[-3:]
    )
    return {
        "record_id": record.record_id,
        "raw_output_relpath": record.raw_relpath,
        "section_id": scope.section_id,
        "job_block_id": scope.job_block_id,
        "page_ids": shown_page_ids,
        "page_count": len(page_ids),
        "page_ids_truncated": len(shown_page_ids) < len(page_ids),
        "scope_start_char": scope.start_char,
        "scope_end_char": scope.end_char,
    }


def _normalize_capture(value: Any) -> Any:
    if value is None:
        return None
    text = str(value).strip()
    try:
        numeric = float(text.replace("D", "E").replace("d", "e"))
    except ValueError:
        return _bounded_text(text)
    return numeric if math.isfinite(numeric) else _bounded_text(text)


def _bounded_text(value: Any) -> str:
    text = str(value).strip()
    if len(text) <= _MAX_RAW_MATCH_CHARS:
        return text
    return text[:_MAX_RAW_MATCH_CHARS] + "…"


def _normalize_title(value: Any) -> str:
    return " ".join(str(value or "").casefold().split())


def _read_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return value if isinstance(value, dict) else {}
