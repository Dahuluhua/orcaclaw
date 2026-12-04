from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Iterable

from orca_openclaw.core.paths import project_root
from orca_openclaw.core.run_store import safe_artifact_relpath, write_registered_artifact_json

_TOKEN_RE = re.compile(r"[A-Za-z0-9]+", re.UNICODE)
_MODEL_CACHE: dict[str, Any] = {}
_QUERY_VECTOR_CACHE: dict[tuple[str, tuple[str, ...]], list[list[float]]] = {}


def normalize_text(value: Any) -> str:
    return " ".join(_TOKEN_RE.findall(str(value or "").casefold()))


def build_title_index(run_id: str, root: Path) -> dict[str, Any]:
    base = root / "parsed" / "orca_outputs"
    occurrences: dict[str, dict[str, Any]] = {}
    for path in sorted(base.glob("*/section_index.json")):
        try:
            index = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        record_id = str(index.get("record_id") or path.parent.name)
        for section in index.get("sections") or []:
            if not isinstance(section, dict):
                continue
            title = " ".join(str(section.get("title") or "").split())
            normalized = normalize_text(title)
            if not normalized:
                continue
            row = occurrences.setdefault(
                normalized,
                {"title": title, "normalized_title": normalized, "occurrences": []},
            )
            row["occurrences"].append(
                {
                    "record_id": record_id,
                    "record_key": str(index.get("record_key") or ""),
                    "section_id": section.get("section_id"),
                }
            )

    titles = sorted(occurrences.values(), key=lambda item: item["normalized_title"])
    title_hash = hashlib.sha256(
        json.dumps([item["normalized_title"] for item in titles], ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    payload = {
        "version": 1,
        "title_hash": title_hash,
        "titles": titles,
    }
    relpath = "parsed/orca_outputs/title_index.json"
    write_registered_artifact_json(
        run_id,
        kind="parsed_output_title_index",
        relpath=relpath,
        data=payload,
        name="title_index.json",
    )
    payload["relpath"] = relpath
    return payload


def build_title_vectors(run_id: str, root: Path, title_index: dict[str, Any]) -> dict[str, Any] | None:
    vector_path = root / "parsed" / "orca_outputs" / "title_vectors.json"
    settings = _embedding_settings()
    titles = [str(item.get("title") or "") for item in title_index.get("titles") or [] if isinstance(item, dict)]
    if settings is None or not titles:
        return None
    model_name, device, local_files_only, batch_size = settings
    title_hash = str(title_index.get("title_hash") or "")
    if vector_path.is_file():
        try:
            existing = json.loads(vector_path.read_text(encoding="utf-8"))
            if (
                str(existing.get("model") or "") == model_name
                and str(existing.get("title_hash") or "") == title_hash
                and len(existing.get("vectors") or []) == len(titles)
            ):
                existing["relpath"] = "parsed/orca_outputs/title_vectors.json"
                return existing
        except Exception:
            pass
    try:
        model = _load_model(model_name, device=device, local_files_only=local_files_only)
        encoded = model.encode(
            titles,
            batch_size=batch_size,
            show_progress_bar=False,
            normalize_embeddings=True,
        )
        vectors = encoded.tolist() if hasattr(encoded, "tolist") else [list(row) for row in encoded]
    except Exception:
        return None

    payload = {
        "version": 1,
        "model": model_name,
        "title_hash": title_hash,
        "titles": [normalize_text(title) for title in titles],
        "vectors": [[float(value) for value in row] for row in vectors],
    }
    relpath = "parsed/orca_outputs/title_vectors.json"
    write_registered_artifact_json(
        run_id,
        kind="parsed_output_title_vectors",
        relpath=relpath,
        data=payload,
        name="title_vectors.json",
    )
    payload["relpath"] = relpath
    return payload


def load_section_indexes(
    root: Path,
    *,
    record_ids: set[str] | None = None,
    allowed_submission_ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    base = root / "parsed" / "orca_outputs"
    indexes: list[dict[str, Any]] = []
    for path in sorted(base.glob("*/section_index.json")):
        record_id = path.parent.name
        if record_ids is not None and record_id not in record_ids:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        submission_id = str(data.get("source_submission_id") or "")
        if allowed_submission_ids is not None and submission_id not in allowed_submission_ids:
            continue
        sections = data.get("sections")
        if not isinstance(sections, list):
            continue
        data["record_id"] = str(data.get("record_id") or record_id)
        indexes.append(data)
    return indexes


def query_record_targets(indexes: Iterable[dict[str, Any]], queries: Iterable[str]) -> list[set[str]]:
    rows = list(indexes)
    targets: list[set[str]] = []
    for query in queries:
        query_norm = normalize_text(query)
        targets.append(
            {
                str(index.get("record_id") or "")
                for index in rows
                if _record_key_matches_query(str(index.get("record_key") or ""), query_norm)
            }
        )
    return targets


def retrieve_sections(
    root: Path,
    indexes: list[dict[str, Any]],
    queries: Iterable[str],
    *,
    sections_per_record: int | None = None,
    max_total_chars: int | None = None,
    include_text: bool = True,
    targeted_record_ids_by_query: list[set[str]] | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Find every matching indexed section.

    Discovery is structural: no candidate is silently dropped by a default count
    or character budget.  Optional limits are honored only when a caller
    explicitly supplies them.  Extraction-profile discovery uses the unlimited
    catalog mode and reads raw text later through an exact section/page tool.
    """

    clean_queries = [" ".join(str(item or "").split())[:500] for item in queries]
    clean_queries = [item for item in clean_queries if item]
    if not clean_queries:
        return [], {"semantic": False}

    explicit_section_limit = None
    if sections_per_record is not None:
        explicit_section_limit = max(1, int(sections_per_record))

    targets = targeted_record_ids_by_query or query_record_targets(indexes, clean_queries)
    semantic_queries: list[str] = []
    for query_index, query in enumerate(clean_queries):
        target_ids = targets[query_index] if query_index < len(targets) else set()
        key_tokens = {
            token
            for index in indexes
            if str(index.get("record_id") or "") in target_ids
            for token in normalize_text(index.get("record_key")).split()
        }
        semantic_queries.append(_without_tokens(normalize_text(query), key_tokens))
    semantic = _semantic_title_scores(root, semantic_queries)
    selected: dict[tuple[str, str], dict[str, Any]] = {}

    for query_index, query in enumerate(clean_queries):
        query_norm = normalize_text(query)
        targeted = targets[query_index] if query_index < len(targets) else set()
        for index in indexes:
            record_id = str(index.get("record_id") or "")
            if targeted and record_id not in targeted:
                continue
            record_key_tokens = set(normalize_text(index.get("record_key")).split())
            content_query = _without_tokens(
                query_norm,
                record_key_tokens if record_id in targeted else set(),
            )
            query_tokens = set(content_query.split())
            ranked: list[tuple[float, dict[str, Any]]] = []
            for section in index.get("sections") or []:
                if not isinstance(section, dict):
                    continue
                title = str(section.get("title") or "")
                title_norm = normalize_text(title)
                lexical = _lexical_score(content_query, query_tokens, title_norm)
                semantic_score = semantic.get((query_index, title_norm), 0.0)
                score = lexical + 0.8 * semantic_score
                if lexical >= 0.8 or semantic_score >= 0.45:
                    ranked.append((score, section))
            ranked.sort(
                key=lambda item: (item[0], str(item[1].get("section_id") or "")),
                reverse=True,
            )
            if explicit_section_limit is not None:
                ranked = ranked[:explicit_section_limit]
            for score, section in ranked:
                section_id = str(section.get("section_id") or "")
                key = (record_id, section_id)
                row = selected.setdefault(
                    key,
                    {
                        "record_id": record_id,
                        "record_key": str(index.get("record_key") or ""),
                        "section_id": section.get("section_id"),
                        "job_block_id": section.get("job_block_id"),
                        "title": section.get("title"),
                        "page_ids": list(section.get("page_ids") or []),
                        "score": score,
                        "matched_queries": [],
                        "index": index,
                        "section": section,
                    },
                )
                row["score"] = max(float(row["score"]), score)
                if query not in row["matched_queries"]:
                    row["matched_queries"].append(query)

    by_record: dict[str, list[dict[str, Any]]] = {}
    for row in selected.values():
        by_record.setdefault(str(row["record_id"]), []).append(row)

    records: list[dict[str, Any]] = []
    raw_cache: dict[str, str] = {}
    explicit_char_budget = None
    if max_total_chars is not None:
        explicit_char_budget = max(1, int(max_total_chars))

    for record_id in sorted(by_record):
        matches = sorted(
            by_record[record_id],
            key=lambda item: (float(item["score"]), str(item["section_id"])),
            reverse=True,
        )
        index = matches[0]["index"]
        sections: list[dict[str, Any]] = []
        for item in sorted(matches, key=lambda row: str(row["section_id"])):
            section_payload: dict[str, Any] = {
                "section_id": item["section_id"],
                "job_block_id": item.get("job_block_id"),
                "title": item["title"],
                "page_ids": item.get("page_ids") or [],
            }
            if include_text:
                text = _read_section_text(root, index, item["section"], raw_cache)
                if explicit_char_budget is not None and len(text) > explicit_char_budget:
                    text = text[:explicit_char_budget]
                    section_payload["explicitly_limited"] = True
                section_payload["text"] = text
            sections.append(section_payload)

        records.append(
            {
                "record_id": record_id,
                "record_key": str(index.get("record_key") or ""),
                "source_submission_id": index.get("source_submission_id"),
                "source_job_id": index.get("source_job_id"),
                "matches": [
                    {
                        "section_id": item["section_id"],
                        "job_block_id": item.get("job_block_id"),
                        "title": item["title"],
                        "page_ids": item.get("page_ids") or [],
                        "score": round(float(item["score"]), 6),
                        "matched_title_queries": item["matched_queries"],
                    }
                    for item in matches
                ],
                "sections": sections,
            }
        )
    return records, {"semantic": bool(semantic)}

def packet_id(
    source_run_ids: Iterable[str],
    queries: Iterable[str],
    record_ids: Iterable[str],
) -> str:
    digest = hashlib.sha256(
        json.dumps(
            {
                "source_run_ids": list(source_run_ids),
                "queries": list(queries),
                "record_ids": sorted(record_ids),
            },
            ensure_ascii=False,
            sort_keys=True,
        ).encode("utf-8")
    ).hexdigest()[:16]
    return f"orca_evidence_{digest}"


def _lexical_score(query: str, query_tokens: set[str], title: str) -> float:
    if not title or not query_tokens:
        return 0.0
    title_tokens = set(title.split())
    shared = query_tokens & title_tokens
    if not shared and title not in query and query not in title:
        return 0.0
    # A single generic shared token is not sufficient evidence for a
    # multi-token title query.  Exact substring matches remain useful for
    # queries such as "vibrational entropy" against an "ENTROPY" heading.
    if (
        len(query_tokens) > 1
        and len(shared) < 2
        and title not in query
        and query not in title
    ):
        return 0.0
    score = 0.0
    if title == query:
        score += 4.0
    elif title in query or query in title:
        score += 2.5
    if title_tokens:
        score += 1.6 * len(shared) / len(title_tokens)
    score += 0.5 * len(shared) / len(query_tokens)
    return score


def _without_tokens(text: str, excluded: set[str]) -> str:
    values = [token for token in normalize_text(text).split() if token not in excluded]
    return " ".join(values)


def _record_key_matches_query(record_key: str, query: str) -> bool:
    key_tokens = set(normalize_text(record_key).split())
    query_tokens = set(normalize_text(query).split())
    return bool(key_tokens) and key_tokens <= query_tokens


def _read_section_text(
    root: Path,
    index: dict[str, Any],
    section: dict[str, Any],
    cache: dict[str, str],
) -> str:
    try:
        relpath = safe_artifact_relpath(str(index.get("raw_output_relpath") or ""), default_dir="")
        if relpath not in cache:
            cache[relpath] = (root / relpath).read_text(encoding="utf-8", errors="replace")
        start = max(0, int(section.get("start_char") or 0))
        end = max(start, int(section.get("end_char") or start))
        return cache[relpath][start:end]
    except Exception:
        return ""


def _clip_text(text: str, limit: int) -> tuple[str, bool]:
    if len(text) <= limit:
        return text, False
    cut = text.rfind("\n", 0, max(1, limit))
    if cut < limit // 2:
        cut = limit
    return text[:cut], True


def _semantic_title_scores(root: Path, queries: list[str]) -> dict[tuple[int, str], float]:
    vector_path = root / "parsed" / "orca_outputs" / "title_vectors.json"
    if not vector_path.is_file():
        return {}
    try:
        payload = json.loads(vector_path.read_text(encoding="utf-8"))
        model_name = str(payload.get("model") or "")
        titles = [str(item or "") for item in payload.get("titles") or []]
        vectors = payload.get("vectors") or []
        settings = _embedding_settings()
        title_index_path = root / "parsed" / "orca_outputs" / "title_index.json"
        title_index = json.loads(title_index_path.read_text(encoding="utf-8"))
        if (
            settings is None
            or settings[0] != model_name
            or str(payload.get("title_hash") or "") != str(title_index.get("title_hash") or "")
            or len(titles) != len(vectors)
        ):
            return {}
        model = _load_model(model_name, device=settings[1], local_files_only=settings[2])
        cache_key = (model_name, tuple(queries))
        query_vectors = _QUERY_VECTOR_CACHE.get(cache_key)
        if query_vectors is None:
            encoded = model.encode(
                queries,
                batch_size=min(settings[3], max(1, len(queries))),
                show_progress_bar=False,
                normalize_embeddings=True,
            )
            query_vectors = encoded.tolist() if hasattr(encoded, "tolist") else [list(row) for row in encoded]
            query_vectors = [[float(value) for value in row] for row in query_vectors]
            _QUERY_VECTOR_CACHE[cache_key] = query_vectors
    except Exception:
        return {}

    scores: dict[tuple[int, str], float] = {}
    for query_index, query_vector in enumerate(query_vectors):
        for title, title_vector in zip(titles, vectors):
            try:
                value = sum(float(left) * float(right) for left, right in zip(query_vector, title_vector))
            except Exception:
                continue
            if value > 0:
                scores[(query_index, title)] = value
    return scores


def _embedding_settings() -> tuple[str, str, bool, int] | None:
    path = project_root() / "configs" / "orca_output_reader.default.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        embedding = data.get("embedding") or {}
        mode = str(embedding.get("mode") or "").strip().lower().replace("-", "_")
        model_name = str(embedding.get("model") or "").strip()
        if mode not in {"sentence_transformer", "sentence_transformers", "local"} or not model_name:
            return None
        if model_name.startswith("st-"):
            model_name = model_name[3:]
        model_path = Path(model_name).expanduser()
        if model_path.is_absolute() and not model_path.exists():
            return None
        return (
            model_name,
            str(embedding.get("device") or "cpu"),
            bool(embedding.get("local_files_only", True)),
            max(1, int(embedding.get("batch_size") or 64)),
        )
    except Exception:
        return None


def _load_model(model_name: str, *, device: str, local_files_only: bool):
    cache_key = f"{model_name}|{device}|{int(local_files_only)}"
    if cache_key in _MODEL_CACHE:
        return _MODEL_CACHE[cache_key]
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(
        model_name,
        device=device,
        local_files_only=local_files_only,
    )
    _MODEL_CACHE[cache_key] = model
    return model
