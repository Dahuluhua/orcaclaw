from __future__ import annotations

import csv
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

from .config import FROZEN_COMMON_CHAR_LIMIT


@dataclass(frozen=True)
class EvidenceBundle:
    task_id: str
    run_id: str
    source_root: str
    digest: str
    text: str
    file_count: int
    evidence_mode: str
    extra_digest: str
    extra_schema_version: str
    extra_release: str
    item_id_mapping: tuple[dict[str, str], ...] = ()
    evidence_index_layout: str = "unvalidated"
    schema_version: str = "cqe-evidence-v2"


@dataclass(frozen=True)
class DisplayEvidenceView:
    """A minimal publication-facing rendering of an unchanged source bundle."""

    task_id: str
    run_id: str
    source_bundle_digest: str
    source_index_digest: str
    display_digest: str
    source_root: str
    source_file_count: int
    source_evidence_mode: str
    source_evidence_index_layout: str
    source_index_schema_version: str
    source_index_release: str
    item_id_mapping: tuple[dict[str, str], ...]
    display_transform: str = "remove_heading_critical_suffix_and_source_title_v1"
    display_schema_version: str = "cqe-display-evidence-v1"
    text: str = ""


def sanitize(text: str) -> str:
    replacements = (
        (r"(?i)openclaw[_ -]*orca", "candidate_run"),
        (r"(?i)openclaw", "candidate"),
        (r"(?i)el agente quntur", "reference_system"),
        (r"(?i)deepseek[-_/a-z0-9.]*", "[model-redacted]"),
        (r"(?i)claude[-_/a-z0-9.]*", "[model-redacted]"),
        (r"(?i)https?://[^\s\"']*(?:api|chat)[^\s\"']*", "[api-endpoint-redacted]"),
        (r"(?i)sk-[A-Za-z0-9_-]{12,}", "[credential-redacted]"),
    )
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text)
    return text


_HEADING = re.compile(
    r"(?m)^###\s+(CQE\d{2}_\d{2})\s+\[[^\]]*\][^\n]*\nCriterion:[ \t]*(.*?)\r?$"
)


def _read_mapping(
    mapping_path: Path,
    task_id: str,
    expected_items: Sequence[tuple[str, str]],
) -> tuple[dict[str, str], ...]:
    """Load current rubric text and its source-Criterion hashes, without source IDs."""
    if not mapping_path.is_file():
        raise FileNotFoundError(f"Missing public CQE item mapping: {mapping_path}")
    with mapping_path.open(encoding="utf-8-sig", newline="") as handle:
        rows = [row for row in csv.DictReader(handle) if row.get("task_id") == task_id]
    required = {"task_id", "item_id", "criterion", "source_criterion_sha256"}
    if not rows or any(not required.issubset(row) for row in rows):
        raise ValueError(f"Invalid public CQE item mapping: {mapping_path}")
    expected = list(expected_items)
    expected_by_id = dict(expected)
    if len(expected) != 10 or len(expected_by_id) != 10:
        raise ValueError("Active CQE protocol must supply exactly 10 unique expected rubric items")
    if len(rows) != 10 or {row["item_id"] for row in rows} != set(expected_by_id):
        raise ValueError(f"Mapping must contain exactly the 10 current CQE items for {task_id}")
    by_current = {row["item_id"]: row for row in rows}
    ordered: list[dict[str, str]] = []
    for current_id, criterion in expected:
        row = by_current[current_id]
        digest = hashlib.sha256(criterion.encode("utf-8")).hexdigest()
        if row["criterion"] != criterion or row["source_criterion_sha256"] != digest:
            raise ValueError(f"Mapping Criterion/SHA mismatch for {task_id}/{current_id}")
        ordered.append({"item_id": current_id, "source_criterion_sha256": digest})
    return tuple(ordered)


def _validate_rubric_layout(
    extra_text: str,
    task_id: str,
    expected_items: Sequence[tuple[str, str]],
    mapping_path: Path | None,
) -> tuple[tuple[dict[str, str], ...], str]:
    if mapping_path is None:
        raise ValueError("Active CQE evidence validation requires --item-mapping")
    expected = list(expected_items)
    mapping = _read_mapping(mapping_path, task_id, expected)
    headings = [(match.group(1), match.group(2)) for match in _HEADING.finditer(extra_text)]
    if len({item_id for item_id, _ in headings}) != len(headings):
        raise ValueError(f"extrac_CQE index has duplicate criterion headings for {task_id}")
    if headings == expected and len(headings) == 10:
        return tuple({"item_id": item_id, "evidence_heading_id": item_id} for item_id, _ in expected), "current_10"
    if len(headings) != 30:
        raise ValueError(f"extrac_CQE index must contain either current 10 or complete 30 headings for {task_id}")
    source_by_sha: dict[str, list[tuple[str, str]]] = {}
    for source_id, criterion in headings:
        source_by_sha.setdefault(hashlib.sha256(criterion.encode("utf-8")).hexdigest(), []).append((source_id, criterion))
    resolved: list[dict[str, str]] = []
    for current_id, criterion in expected:
        digest = next(row["source_criterion_sha256"] for row in mapping if row["item_id"] == current_id)
        candidates = source_by_sha.get(digest, [])
        if len(candidates) != 1 or candidates[0][1] != criterion:
            raise ValueError(f"extrac_CQE Criterion/SHA mapping mismatch for {task_id}/{current_id}")
        resolved.append({"item_id": current_id, "evidence_heading_id": candidates[0][0]})
    if len({row["evidence_heading_id"] for row in resolved}) != 10:
        raise ValueError(f"extrac_CQE source Criterion mapping is not unique for {task_id}")
    return tuple(resolved), "complete_mapped"

def build_evidence(
    task_id: str,
    root: Path,
    extra_dir: Path,
    run_id: str = "1",
    char_limit: int = FROZEN_COMMON_CHAR_LIMIT,
    expected_items: Sequence[tuple[str, str]] | None = None,
    item_mapping_path: Path | None = None,
) -> EvidenceBundle:
    index_path = extra_dir / "evidence_index.md"
    meta_path = extra_dir / "extraction_meta.json"
    if not index_path.is_file() or not meta_path.is_file():
        raise FileNotFoundError(f"Missing extrac_CQE evidence index: {extra_dir}")
    extra_bytes = index_path.read_bytes()
    # Text-mode reading restores the extractor's newline-normalized character
    # budget on Windows; raw bytes still determine the audit digest.
    extra_text = index_path.read_text(encoding="utf-8", errors="ignore")
    extra_digest = hashlib.sha256(extra_bytes).hexdigest()
    meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    if str(meta.get("task_id")) != task_id or str(meta.get("run_id")) != str(run_id):
        raise ValueError(f"extrac_CQE metadata mismatch for {task_id}/run{run_id}")
    if extra_digest != meta.get("evidence_index_sha256"):
        raise ValueError(f"extrac_CQE digest mismatch: {index_path}")
    mapping: tuple[dict[str, str], ...] = ()
    layout = "unvalidated"
    if expected_items is not None:
        mapping, layout = _validate_rubric_layout(extra_text, task_id, expected_items, item_mapping_path)
    prefix = (
        "# Deterministic extrac_CQE evidence\n"
        "This score-free index was generated from frozen artifacts. Keyword retrieval only locates evidence and never implies PASS.\n\n"
    )
    # The complete frozen index is never truncated. The fixed prefix is evaluator
    # metadata and does not consume the extraction-character budget.
    if len(extra_text) > char_limit:
        raise ValueError(
            f"extrac_CQE index for {task_id}/run{run_id} is {len(extra_text)} characters, "
            f"exceeding evidence-index limit {char_limit}; increase --evidence-char-limit "
            "to preserve the complete frozen evidence index"
        )
    body = sanitize(prefix + extra_text)
    return EvidenceBundle(
        task_id=task_id,
        run_id=str(run_id),
        source_root=str(root),
        digest=hashlib.sha256(body.encode("utf-8")).hexdigest(),
        text=body,
        file_count=int(meta.get("source_file_count", 0) or 0),
        evidence_mode="with_extrac_cqe",
        extra_digest=extra_digest,
        extra_schema_version=str(meta.get("schema_version", "unknown")),
        extra_release=str(meta.get("extractor_release", meta.get("schema_version", "unknown"))),
        item_id_mapping=mapping,
        evidence_index_layout=layout,
    )


_SOURCE_BLOCK = re.compile(
    r"(?m)^###\s+(CQE\d{2}_\d{2})\s+\[[^\]]*\][^\n]*\nCriterion:[ \t]*(.*?)\r?\n"
)
_CATALOG_PATH = Path(__file__).resolve().parents[1] / "metadata" / "CQE15_450_declarative_catalog.json"


def _catalog_entries(task_id: str, catalog_path: Path | None = None) -> tuple[dict[str, object], ...]:
    """Load neutral display labels and source-Criterion hashes for one task."""
    catalog_path = catalog_path or _CATALOG_PATH
    data = json.loads(catalog_path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "cqe-declarative-evidence-catalog-v3":
        raise ValueError(f"Unsupported declarative catalog: {catalog_path}")
    rows = [row for row in data.get("entries", []) if row.get("task_id") == task_id]
    expected_refs = {f"E{i:03d}" for i in range(1, 31)}
    if len(rows) != 30 or {row.get("evidence_ref") for row in rows} != expected_refs:
        raise ValueError(f"Catalog must provide 30 unique E001..E030 entries for {task_id}")
    if {row.get("source_sequence") for row in rows} != set(range(1, 31)):
        raise ValueError(f"Catalog source sequence must be 1..30 for {task_id}")
    titles = [row.get("title") for row in rows]
    if any(not isinstance(title, str) or not title.strip() or "\n" in title for title in titles):
        raise ValueError(f"Catalog titles must be nonempty single-line topics for {task_id}")
    if len(set(titles)) != 30:
        raise ValueError(f"Catalog titles are duplicated for {task_id}")
    for row in rows:
        digest = row.get("source_criterion_sha256")
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"Catalog Criterion hash is invalid for {task_id}/{row.get('evidence_ref')}")
    return tuple(sorted(rows, key=lambda row: int(row["source_sequence"])))


def _validated_source_blocks(bundle: EvidenceBundle) -> tuple[tuple[re.Match[str], ...], tuple[dict[str, object], ...]]:
    matches = tuple(_SOURCE_BLOCK.finditer(bundle.text))
    catalog = _catalog_entries(bundle.task_id)
    expected_ids = {f"{bundle.task_id}_{index:02d}" for index in range(1, 31)}
    source_ids = {match.group(1) for match in matches}
    if len(matches) != 30 or source_ids != expected_ids:
        raise ValueError(f"Expected one complete 30-block source index for {bundle.task_id}/run{bundle.run_id}")
    for match, entry in zip(matches, catalog):
        criterion = match.group(2)
        actual = hashlib.sha256(criterion.encode("utf-8")).hexdigest()
        if actual != entry["source_criterion_sha256"]:
            raise ValueError(f"Catalog Criterion mismatch: {bundle.task_id}/{entry['evidence_ref']}")
    return matches, catalog


def _render_declarative_body(bundle: EvidenceBundle) -> tuple[str, tuple[dict[str, object], ...]]:
    matches, catalog = _validated_source_blocks(bundle)
    prelude = bundle.text[:matches[0].start()]
    title = f"# {bundle.extra_release} deterministic evidence index: {bundle.task_id}"
    if prelude.count(title) != 1:
        raise ValueError(f"Expected one metadata-declared source-index title for {bundle.task_id}")
    prelude = prelude.replace(title, f"# Scientific evidence index: {bundle.task_id}")
    prelude = prelude.replace("## Rubric-directed evidence", "## Scientific evidence sections")
    prelude = prelude.replace("Raw task root:", "Source artifact root recorded at extraction:")
    rendered = [prelude]
    neutral_lineage: list[dict[str, object]] = []
    for index, (match, entry) in enumerate(zip(matches, catalog)):
        payload_start = match.end()
        payload_end = matches[index + 1].start() if index + 1 < len(matches) else len(bundle.text)
        rendered.append(f"### {entry['evidence_ref']} — {entry['title']}\n")
        rendered.append(bundle.text[payload_start:payload_end])
        neutral_lineage.append({
            "evidence_ref": entry["evidence_ref"], "source_sequence": entry["source_sequence"],
            "source_criterion_sha256": entry["source_criterion_sha256"], "title": entry["title"],
        })
    return "".join(rendered), tuple(neutral_lineage)


def declarative_reference(bundle: EvidenceBundle, item_id: str) -> str:
    source = {row["item_id"]: row["evidence_heading_id"] for row in bundle.item_id_mapping}.get(item_id)
    if source is None:
        raise ValueError(f"Evidence mapping does not resolve {item_id} for {bundle.task_id}/run{bundle.run_id}")
    matches, catalog = _validated_source_blocks(bundle)
    for index, match in enumerate(matches):
        if match.group(1) == source:
            entry = catalog[index]
            return f"{entry['evidence_ref']} — {entry['title']}"
    raise ValueError(f"Evidence mapping points outside the validated source index for {bundle.task_id}/{item_id}")

def render_display_view(bundle: EvidenceBundle) -> DisplayEvidenceView:
    """Render a declaration-only view while retaining every source payload in order."""
    display_text, lineage = _render_declarative_body(bundle)
    return DisplayEvidenceView(
        task_id=bundle.task_id, run_id=bundle.run_id,
        source_bundle_digest=bundle.digest, source_index_digest=bundle.extra_digest,
        display_digest=hashlib.sha256(display_text.encode("utf-8")).hexdigest(),
        source_root=bundle.source_root, source_file_count=bundle.file_count,
        source_evidence_mode=bundle.evidence_mode, source_evidence_index_layout=bundle.evidence_index_layout,
        source_index_schema_version=bundle.extra_schema_version, source_index_release=bundle.extra_release,
        item_id_mapping=bundle.item_id_mapping, display_transform="declarative_catalog_v3", display_schema_version="cqe-declarative-evidence-v3", text=display_text,
    )


def display_digest(bundle: EvidenceBundle) -> str:
    return render_display_view(bundle).display_digest


def write_bundle(path: Path, bundle: EvidenceBundle) -> None:
    """Write a neutral display view without emitting source-lineage sidecars."""
    view = render_display_view(bundle)
    metadata = {
        "display_schema_version": view.display_schema_version, "display_transform": view.display_transform,
        "task_id": view.task_id, "run_id": view.run_id, "display_digest": view.display_digest,
        "source_bundle_digest": view.source_bundle_digest, "source_index_digest": view.source_index_digest,
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{json.dumps(metadata, ensure_ascii=False)}\n---\n\n{view.text}", encoding="utf-8")
