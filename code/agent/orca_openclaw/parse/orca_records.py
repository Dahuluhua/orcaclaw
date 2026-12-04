from __future__ import annotations

import hashlib
import json
import re
import shutil
from bisect import bisect_left, bisect_right
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, Iterator, List, Optional

from orca_openclaw.core.json_io import write_json
from orca_openclaw.core.run_store import (
    artifact_root,
    read_manifest,
    record_artifact,
    update_manifest,
    write_registered_artifact_json,
)
from orca_openclaw.results.paged_text import PagedTextConfig, load_paged_text_config, paginate_text
from orca_openclaw.results.section_retrieval import build_title_index, build_title_vectors, normalize_text

_SUCCESS_MARKERS = [
    "ORCA TERMINATED NORMALLY",
    "****ORCA TERMINATED NORMALLY****",
]
_JOB_NUMBER_RE = re.compile(
    r"^\s*\${5,}\s*JOB\s+NUMBER\s+(?P<number>\d+)\s*\${5,}\s*$",
    re.IGNORECASE | re.MULTILINE,
)
_PROGRAM_VERSION_RE = re.compile(r"\bProgram\s+Version\s+(?P<version>[^\s]+)", re.IGNORECASE)
_MPI_PROCESS_SIGNAL_RE = re.compile(
    r"^\s*mpirun noticed that process rank\s+(?P<rank>\d+)\s+with PID\s+(?P<pid>\d+)\s+"
    r"on node\s+(?P<host>\S+)\s+exited on signal\s+(?P<signal>\d+)"
    r"(?:\s+\((?P<signal_name>[^)]+)\))?\.?\s*$",
    re.IGNORECASE,
)
_SCANNER_LOCATION_RE = re.compile(
    r"^\s*\[file\s+(?P<file>.+?),\s*line\s+(?P<line>\d+)\]:\s*$",
    re.IGNORECASE,
)
_SCANNER_UNKNOWN_IDENTIFIER_RE = re.compile(
    r"^\s*Unknown identifier in\s+(?P<block>.+?)\s+block line\s+(?P<input_line>\d+)\s*:\s*$",
    re.IGNORECASE,
)
_SCANNER_LAST_TOKEN_RE = re.compile(r"^\s*Last token\s*:\s*(?P<token>.*?)\s*$", re.IGNORECASE)
_MAX_STRUCTURED_DIAGNOSTICS = 4

_OUTPUT_ERROR_MARKERS = [
    "INPUT ERROR",
    "UNRECOGNIZED OR DUPLICATED KEYWORD",
    "ORCA finished by error termination",
    "ORCA TERMINATED ABNORMALLY",
    "aborting the run",
    "FATAL ERROR",
    "ERROR:",
    "Unknown identifier in",
]
_MAX_FAILURE_MARKERS_PER_PAGE = 4
_MAX_FAILURE_EVIDENCE_PAGES = 4
_MAX_FAILURE_EXCERPTS = 2
_MAX_FAILURE_EXCERPT_LINES = 8
_MAX_FAILURE_EXCERPT_CHARS = 1200

try:
    import fcntl
except ImportError:  # pragma: no cover - Windows fallback
    fcntl = None


@contextmanager
def _run_parse_lock(run_id: str) -> Iterator[None]:
    """Serialize parsed-record and run-manifest writes for one run."""

    lock_path = artifact_root(run_id, create=True) / "parsed" / ".lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as handle:
        if fcntl is not None:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)



@dataclass(frozen=True)
class OutputFileGroup:
    out_path: Path
    err_path: Optional[Path]
    exit_code_path: Optional[Path]
    inp_path: Optional[Path]
    job_log_path: Optional[Path]


def parse_run_orca_outputs(run_id: str, job_id: Optional[str] = None) -> Dict[str, Any]:
    """Turn original ORCA output files into ordered, bounded raw-text pages.

    Parsing is serialized per run because record regeneration updates the shared
    run manifest. Remote submission monitors may finish concurrently.
    """

    with _run_parse_lock(run_id):
        return _parse_run_orca_outputs_unlocked(run_id, job_id=job_id)


def _parse_run_orca_outputs_unlocked(run_id: str, job_id: Optional[str] = None) -> Dict[str, Any]:
    """Turn original ORCA output files into ordered, bounded raw-text pages.

    ORCA-specific work is limited to discovering output files and recording run
    status markers. Paging itself is delegated to the generic paged-text reader,
    which uses only configured page sizes and separator shapes. It does not
    extract, classify, summarize, or otherwise interpret scientific content.
    """

    root = artifact_root(run_id, create=False)
    if not root.exists():
        return {"status": "missing", "summary": "No artifact root exists for this run.", "records": []}
    groups = _discover_output_groups(root, job_id=job_id)
    if not groups:
        scope = f" for job {job_id}" if job_id else ""
        return {
            "status": "missing_input",
            "summary": f"No original ORCA .out files were found in this run workspace{scope}.",
            "records": [],
        }

    reader_config = load_paged_text_config()
    _remove_stale_record_outputs(run_id, root, groups, job_id=job_id)
    records: List[Dict[str, Any]] = []
    all_artifacts: List[Dict[str, str]] = []
    for group in groups:
        written = _write_output_record(run_id, root, group, reader_config)
        records.append(written["record"])
        all_artifacts.extend(written["artifacts"])

    title_index = build_title_index(run_id, root)
    all_artifacts.append({"kind": "parsed_output_title_index", "relpath": str(title_index["relpath"])})
    # Lexical title retrieval is available immediately.  Embeddings are an
    # explicit metadata-repair option because loading a local transformer can
    # dominate parsing time and memory for a result the caller may never use.

    page_count = sum(int(record.get("page_count") or 0) for record in records)
    normal_count = sum(1 for record in records if record.get("orca_terminated_normally"))
    nonzero_exit_count = sum(1 for record in records if record.get("has_nonzero_exit_code"))
    stderr_count = sum(1 for record in records if record.get("has_stderr"))
    scheduler_log_count = sum(1 for record in records if record.get("has_scheduler_log"))
    summary = (
        f"Paged {len(records)} ORCA output record(s) into {page_count} ordered raw-text page(s): "
        f"{normal_count} normal termination marker(s), {nonzero_exit_count} nonzero exit code record(s), "
        f"{stderr_count} stderr file(s), {scheduler_log_count} scheduler log file(s)."
    )
    return {"status": "completed", "summary": summary, "records": records, "artifacts": all_artifacts}



def repair_existing_orca_record_metadata(
    run_id: str,
    *,
    rebuild_title_vectors: bool = False,
) -> Dict[str, Any]:
    """Upgrade existing parser records without repaging downloaded outputs.

    Historical 0.7.0 runs already contain raw copies, page indexes and section
    indexes.  Rebuilding every page and title embedding is unnecessary merely
    to add record roles and ORCA job-block membership.  This repair path updates
    only derived JSON and the global title index; it falls back to a full parse
    when no usable existing records are present.
    """

    with _run_parse_lock(run_id):
        root = artifact_root(run_id, create=False)
        parsed_root = root / "parsed" / "orca_outputs"
        record_paths = sorted(parsed_root.glob("*/output_record.json")) if parsed_root.exists() else []
        if not record_paths:
            return _parse_run_orca_outputs_unlocked(run_id)

        repaired: list[dict[str, Any]] = []
        errors: list[dict[str, str]] = []
        for record_path in record_paths:
            try:
                record = _read_json_dict(record_path)
                record_dir = record_path.parent
                raw_relpath = str((record.get("raw_files") or {}).get("output") or "")
                raw_path = root / raw_relpath if raw_relpath else Path()
                if not raw_relpath or not raw_path.is_file():
                    raise FileNotFoundError("record raw output is missing")
                text = _read_text_exact(raw_path)
                lines = text.splitlines()
                error_relpath = str((record.get("raw_files") or {}).get("error") or "")
                error_path = root / error_relpath if error_relpath else Path()
                error_text = _read_text_exact(error_path) if error_relpath and error_path.is_file() else ""
                source_filename = str(
                    record.get("source_filename")
                    or Path(str(record.get("source_output_relpath") or "")).name
                    or raw_path.name
                )

                page_index_path = record_dir / "page_index.json"
                page_index = _read_json_dict(page_index_path)
                page_items = [item for item in (page_index.get("pages") or []) if isinstance(item, dict)]
                _annotate_failure_pages(text, page_items)
                last_page_id = str(page_items[-1].get("page_id") or "") if page_items else ""
                failure_evidence_page_ids = _failure_evidence_page_ids(page_items)
                page_index.update(
                    {
                        "last_page_id": last_page_id,
                        "failure_evidence_page_ids": failure_evidence_page_ids,
                        "pages": page_items,
                    }
                )
                write_json(page_index_path, page_index)
                job_blocks = _build_job_blocks(text, page_items)

                section_index_path = record_dir / "section_index.json"
                section_index = _read_json_dict(section_index_path)
                sections = [dict(item) for item in (section_index.get("sections") or []) if isinstance(item, dict)]
                for section in sections:
                    section["normalized_title"] = str(
                        section.get("normalized_title") or normalize_text(str(section.get("title") or ""))
                    )
                    section["job_block_id"] = _job_block_for_position(
                        job_blocks,
                        int(section.get("start_char") or 0),
                    )
                for position, section in enumerate(sections):
                    section.pop("previous_section_id", None)
                    section.pop("next_section_id", None)
                    if position > 0:
                        section["previous_section_id"] = str(sections[position - 1].get("section_id") or "")
                    if position + 1 < len(sections):
                        section["next_section_id"] = str(sections[position + 1].get("section_id") or "")
                for block in job_blocks:
                    block["section_ids"] = [
                        str(section.get("section_id") or "")
                        for section in sections
                        if str(section.get("job_block_id") or "") == str(block.get("job_block_id") or "")
                    ]

                source_submission_id = str(record.get("source_submission_id") or "")
                source_job_id = str(record.get("source_job_id") or "")
                record_key = str(record.get("record_key") or _source_record_key(root, source_submission_id, source_job_id))
                section_index.update(
                    {
                        "version": 2,
                        "record_id": str(record.get("record_id") or record_dir.name),
                        "record_key": record_key,
                        "source_filename": source_filename,
                        "source_submission_id": source_submission_id,
                        "source_job_id": source_job_id,
                        "raw_output_relpath": raw_relpath,
                        "job_block_count": len(job_blocks),
                        "job_blocks": job_blocks,
                        "section_count": len(sections),
                        "sections": sections,
                    }
                )
                write_json(section_index_path, section_index)

                normal = _contains_any(lines, _SUCCESS_MARKERS)
                error_termination = _contains_any(
                    lines,
                    ["ORCA finished by error termination", "ORCA TERMINATED ABNORMALLY", "aborting the run"],
                )
                started = _contains_any(lines, ["O   R   C   A", "Program Version"])
                diagnostics = _structured_diagnostics(text, error_text)
                failure_excerpts = _failure_excerpts(text, error_text)
                has_orca_error = error_termination or _contains_any(lines, _OUTPUT_ERROR_MARKERS) or any(
                    item.get("kind") == "scanner_unknown_identifier" for item in diagnostics
                )
                record.update(
                    {
                        "source_filename": source_filename,
                        "output_role_hint": _output_role_hint(source_filename, started, normal, error_termination),
                        "record_key": record_key,
                        "section_index_relpath": str(
                            section_index_path.relative_to(root).as_posix()
                        ),
                        "orca_started": started,
                        "program_version": _program_version(text),
                        "orca_terminated_normally": normal,
                        "orca_error_termination": error_termination,
                        "has_orca_error": has_orca_error,
                        "has_stderr": bool(error_text.strip()),
                        "marker_inventory": _marker_inventory(text),
                        "job_block_count": len(job_blocks),
                        "last_page_id": last_page_id,
                        "failure_evidence_page_ids": failure_evidence_page_ids,
                        "termination": {
                            "reported_exit_code": record.get("exit_code"),
                            "normal_termination_marker_present": normal,
                            "error_termination_marker_present": error_termination,
                        },
                    }
                )
                if diagnostics:
                    record["diagnostics"] = diagnostics
                else:
                    record.pop("diagnostics", None)
                if failure_excerpts:
                    record["failure_excerpts"] = failure_excerpts
                else:
                    record.pop("failure_excerpts", None)
                write_json(record_path, record)
                repaired.append(
                    {
                        "record_id": str(record.get("record_id") or record_dir.name),
                        "source_job_id": source_job_id,
                        "source_filename": source_filename,
                        "output_role_hint": record.get("output_role_hint"),
                        "job_block_count": len(job_blocks),
                    }
                )
            except Exception as exc:
                errors.append(
                    {
                        "record_id": record_path.parent.name,
                        "error": f"{type(exc).__name__}: {exc}",
                    }
                )

        title_index = build_title_index(run_id, root)
        title_vectors = None
        if rebuild_title_vectors:
            title_vectors = build_title_vectors(run_id, root, title_index)
        return {
            "status": "completed" if not errors else "completed_with_errors",
            "summary": (
                f"Upgraded {len(repaired)} existing parser record(s) without repaging; "
                f"{len(errors)} record error(s)."
            ),
            "mode": "metadata_only",
            "records": repaired,
            "errors": errors,
            "title_index_relpath": str(title_index.get("relpath") or ""),
            "title_vectors_rebuilt": bool(title_vectors is not None),
        }


def _read_json_dict(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    return value if isinstance(value, dict) else {}


def _discover_output_groups(root: Path, job_id: Optional[str] = None) -> List[OutputFileGroup]:
    candidate_roots: List[Path] = []
    remote_submissions = root / "remote" / "submissions"
    if remote_submissions.exists():
        if job_id:
            matches = [path for path in remote_submissions.glob(f"*/jobs/{job_id}/downloaded") if path.is_dir()]
            candidate_roots.extend(matches)
        else:
            candidate_roots.extend(
                sorted(
                    (path for path in remote_submissions.glob("*/jobs/*/downloaded") if path.is_dir()),
                    key=lambda path: path.stat().st_mtime,
                    reverse=True,
                )
            )
    for local_dir in [root / "inputs", root / "outputs"]:
        if local_dir.exists():
            candidate_roots.append(local_dir)

    seen_paths: set[str] = set()
    seen_content: set[str] = set()
    groups: List[OutputFileGroup] = []
    for base in candidate_roots:
        for out in sorted(base.glob("*.out")):
            if not out.is_file() or _is_excluded_output_path(root, out):
                continue
            resolved = str(out.resolve())
            if resolved in seen_paths:
                continue
            digest = _file_digest(out)
            if digest in seen_content:
                continue
            seen_paths.add(resolved)
            seen_content.add(digest)
            stem = out.stem
            parent = out.parent
            err = _first_existing(parent / f"{stem}.err", parent / "orca.err")
            exit_code = _first_existing(parent / f"{stem}.exit_code", parent / ".exit_code")
            inp = _first_existing(parent / f"{stem}.inp") or _find_nearby_input(root, out, stem)
            job_log = _first_existing(parent / "job.log") or _find_parent_file(out, "job.log")
            groups.append(
                OutputFileGroup(
                    out_path=out,
                    err_path=err,
                    exit_code_path=exit_code,
                    inp_path=inp,
                    job_log_path=job_log,
                )
            )
    return groups


def _is_excluded_output_path(root: Path, path: Path) -> bool:
    try:
        rel = path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return True
    return rel.startswith("parsed/") or "/bundle/" in rel


def _file_digest(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _first_existing(*paths: Optional[Path]) -> Optional[Path]:
    for path in paths:
        if path and path.exists() and path.is_file():
            return path
    return None


def _find_parent_file(path: Path, name: str) -> Optional[Path]:
    for parent in [path.parent, *path.parents]:
        candidate = parent / name
        if candidate.exists() and candidate.is_file():
            return candidate
    return None


def _find_nearby_input(root: Path, out: Path, stem: str) -> Optional[Path]:
    candidates = list(out.parent.glob("*.inp"))
    if len(candidates) == 1:
        return candidates[0]
    exact = root / "inputs" / f"{stem}.inp"
    if exact.exists():
        return exact
    inputs = sorted((root / "inputs").glob("*.inp")) if (root / "inputs").exists() else []
    if len(inputs) == 1:
        return inputs[0]
    return None


def _write_output_record(
    run_id: str,
    root: Path,
    group: OutputFileGroup,
    reader_config: PagedTextConfig,
) -> Dict[str, Any]:
    rel_out = group.out_path.relative_to(root).as_posix()
    record_id = _record_id(rel_out, group.out_path)
    base_rel = f"parsed/orca_outputs/{record_id}"
    _reset_record_output(run_id, root, base_rel)

    raw_dir = root / base_rel / "raw"
    pages_dir = root / base_rel / "pages"
    raw_dir.mkdir(parents=True, exist_ok=True)
    pages_dir.mkdir(parents=True, exist_ok=True)

    artifacts: List[Dict[str, str]] = []
    raw_files: Dict[str, str] = {}
    for label, source in [
        ("output", group.out_path),
        ("error", group.err_path),
        ("exit_code", group.exit_code_path),
        ("input", group.inp_path),
        ("scheduler_log", group.job_log_path),
    ]:
        if not source or not source.exists():
            continue
        destination = raw_dir / source.name
        if source.resolve() != destination.resolve():
            shutil.copy2(source, destination)
        relpath = f"{base_rel}/raw/{source.name}"
        raw_files[label] = relpath
        record_artifact(run_id, kind="parsed_raw_output", relpath=relpath, name=source.name)
        artifacts.append({"kind": "parsed_raw_output", "relpath": relpath})

    output_text = _read_text_exact(group.out_path)
    error_text = _read_text_exact(group.err_path) if group.err_path else ""
    scheduler_text = _read_text_exact(group.job_log_path) if group.job_log_path else ""
    lines = output_text.splitlines()

    pages, headings = paginate_text(output_text, reader_config)
    page_items: list[dict[str, Any]] = []
    for page in pages:
        filename = f"{page.page_id}.txt"
        page_path = pages_dir / filename
        _write_text_exact(page_path, page.text)
        relpath = f"{base_rel}/pages/{filename}"
        item: dict[str, Any] = {
            "page_id": page.page_id,
            "label": page.label,
            "path": relpath,
            "chars": len(page.text),
            "start_char": page.start_char,
            "end_char": page.end_char,
            "part": page.part,
            "part_count": page.part_count,
            "landmark_count": page.landmark_count,
        }
        if page.landmarks:
            item["landmarks"] = list(page.landmarks)
        search_landmarks = [
            heading.text
            for heading in headings
            if page.start_char <= heading.start_char < page.end_char
        ]
        if search_landmarks:
            item["search_landmarks"] = search_landmarks
        page_items.append(item)
    _annotate_failure_pages(output_text, page_items)
    last_page_id = str(page_items[-1].get("page_id") or "") if page_items else ""
    failure_evidence_page_ids = _failure_evidence_page_ids(page_items)

    source_submission_id = _source_submission_id(root, group.out_path)
    source_job_id = _source_job_id(root, group.out_path)
    record_key = _source_record_key(root, source_submission_id, source_job_id)

    page_starts = [page.start_char for page in pages]
    page_ends = [page.end_char for page in pages]
    section_items: list[dict[str, Any]] = []
    for position, heading in enumerate(headings):
        section_id = f"S{position + 1:04d}"
        end_char = headings[position + 1].start_char if position + 1 < len(headings) else len(output_text)
        first_page = bisect_right(page_ends, heading.start_char)
        after_last_page = bisect_left(page_starts, end_char)
        page_ids = [page.page_id for page in pages[first_page:after_last_page]]
        section_items.append(
            {
                "section_id": section_id,
                "title": heading.text,
                "normalized_title": normalize_text(heading.text),
                "kind": heading.kind,
                "start_char": heading.start_char,
                "end_char": end_char,
                "page_ids": page_ids,
            }
        )

    job_blocks = _build_job_blocks(output_text, pages)
    for section in section_items:
        section["job_block_id"] = _job_block_for_position(job_blocks, int(section.get("start_char") or 0))
    for position, section in enumerate(section_items):
        if position > 0:
            section["previous_section_id"] = section_items[position - 1]["section_id"]
        if position + 1 < len(section_items):
            section["next_section_id"] = section_items[position + 1]["section_id"]
    for block in job_blocks:
        block["section_ids"] = [
            str(section.get("section_id") or "")
            for section in section_items
            if str(section.get("job_block_id") or "") == str(block.get("job_block_id") or "")
        ]

    section_index_rel = f"{base_rel}/section_index.json"
    section_index = {
        "version": 2,
        "record_id": record_id,
        "record_key": record_key,
        "source_filename": group.out_path.name,
        "source_submission_id": source_submission_id,
        "source_job_id": source_job_id,
        "raw_output_relpath": raw_files.get("output"),
        "job_block_count": len(job_blocks),
        "job_blocks": job_blocks,
        "section_count": len(section_items),
        "sections": section_items,
    }
    # Page metadata belongs in page_index.json. Registering every physical page
    # rewrites run_manifest.json once per page and makes large ORCA outputs
    # quadratic to parse; callers resolve exact pages through this index.
    write_registered_artifact_json(
        run_id,
        kind="parsed_output_section_index",
        relpath=section_index_rel,
        data=section_index,
        name="section_index.json",
    )
    artifacts.append({"kind": "parsed_output_section_index", "relpath": section_index_rel})

    index_rel = f"{base_rel}/page_index.json"
    page_index = {
        "version": 2,
        "source": group.out_path.name,
        "record_key": record_key,
        "source_submission_id": source_submission_id,
        "source_job_id": source_job_id,
        "page_chars": reader_config.page_chars,
        "minimum_page_chars": reader_config.minimum_page_chars,
        "page_count": len(page_items),
        "detected_heading_count": len(headings),
        "last_page_id": last_page_id,
        "failure_evidence_page_ids": failure_evidence_page_ids,
        "pages": page_items,
    }
    write_registered_artifact_json(
        run_id,
        kind="parsed_output_page_index",
        relpath=index_rel,
        data=page_index,
        name="page_index.json",
    )
    artifacts.append({"kind": "parsed_output_page_index", "relpath": index_rel})

    exit_code = _read_exit_code(group.exit_code_path)
    has_nonzero_exit_code = bool(exit_code not in (0, None))
    has_stderr = bool(error_text.strip())
    has_scheduler_log = bool(scheduler_text.strip())
    diagnostics = _structured_diagnostics(output_text, error_text)
    failure_excerpts = _failure_excerpts(output_text, error_text)
    orca_error_termination = _contains_any(
        lines,
        ["ORCA finished by error termination", "ORCA TERMINATED ABNORMALLY", "aborting the run"],
    )
    record_rel = f"{base_rel}/output_record.json"

    normal_termination = _contains_any(lines, _SUCCESS_MARKERS)
    orca_started = _contains_any(lines, ["O   R   C   A", "Program Version"])
    has_orca_error = orca_error_termination or _contains_any(lines, _OUTPUT_ERROR_MARKERS) or any(
        item.get("kind") == "scanner_unknown_identifier" for item in diagnostics
    )
    record: Dict[str, Any] = {
        "record_id": record_id,
        "source_submission_id": source_submission_id,
        "source_job_id": source_job_id,
        "source_filename": group.out_path.name,
        "source_output_relpath": rel_out,
        "output_role_hint": _output_role_hint(group.out_path.name, orca_started, normal_termination, orca_error_termination),
        "raw_files": raw_files,
        "record_key": record_key,
        "page_index_relpath": index_rel,
        "section_index_relpath": section_index_rel,
        "output_record_relpath": record_rel,
        "page_count": len(page_items),
        "last_page_id": last_page_id,
        "failure_evidence_page_ids": failure_evidence_page_ids,
        "pages": page_items,
        "page_chars": reader_config.page_chars,
        "exit_code": exit_code,
        "has_nonzero_exit_code": has_nonzero_exit_code,
        "has_stderr": has_stderr,
        "has_scheduler_log": has_scheduler_log,
        "orca_started": orca_started,
        "program_version": _program_version(output_text),
        "orca_terminated_normally": normal_termination,
        "marker_inventory": _marker_inventory(output_text),
        "job_block_count": len(job_blocks),
        "orca_error_termination": orca_error_termination,
        "has_orca_error": has_orca_error,
        "termination": {
            "reported_exit_code": exit_code,
            "normal_termination_marker_present": normal_termination,
            "error_termination_marker_present": orca_error_termination,
        },
    }
    if diagnostics:
        record["diagnostics"] = diagnostics
    if failure_excerpts:
        record["failure_excerpts"] = failure_excerpts

    persisted_record = dict(record)
    # page_index.json is the single source of truth for the page catalog. Keep
    # the in-memory pages for the immediate compact tool response, but do not
    # duplicate thousands of page entries in output_record.json.
    persisted_record.pop("pages", None)
    write_registered_artifact_json(
        run_id,
        kind="parsed_output_record",
        relpath=record_rel,
        data=persisted_record,
        name="output_record.json",
    )
    artifacts.append({"kind": "parsed_output_record", "relpath": record_rel})
    return {"record": record, "artifacts": artifacts}



def _build_job_blocks(output_text: str, pages: list[Any]) -> list[dict[str, Any]]:
    matches = list(_JOB_NUMBER_RE.finditer(output_text))
    blocks: list[dict[str, Any]] = []
    if not matches:
        return [
            {
                "job_block_id": "J0001",
                "ordinal": 1,
                "orca_job_number": 1,
                "start_char": 0,
                "end_char": len(output_text),
                "page_ids": [_page_value(page, "page_id") for page in pages if _page_value(page, "page_id")],
            }
        ]
    for position, match in enumerate(matches):
        start_char = 0 if position == 0 else match.start()
        end_char = matches[position + 1].start() if position + 1 < len(matches) else len(output_text)
        blocks.append(
            {
                "job_block_id": f"J{position + 1:04d}",
                "ordinal": position + 1,
                "orca_job_number": int(match.group("number")),
                "marker_start_char": match.start(),
                "start_char": start_char,
                "end_char": end_char,
                "page_ids": [
                    _page_value(page, "page_id")
                    for page in pages
                    if _page_int(page, "start_char") < end_char and _page_int(page, "end_char") > start_char
                    and _page_value(page, "page_id")
                ],
            }
        )
    return blocks


def _page_value(page: Any, key: str) -> str:
    value = page.get(key) if isinstance(page, dict) else getattr(page, key, "")
    return str(value or "")


def _page_int(page: Any, key: str) -> int:
    value = page.get(key) if isinstance(page, dict) else getattr(page, key, 0)
    try:
        return int(value or 0)
    except Exception:
        return 0


def _job_block_for_position(blocks: list[dict[str, Any]], position: int) -> str:
    for block in blocks:
        if int(block.get("start_char") or 0) <= position < int(block.get("end_char") or 0):
            return str(block.get("job_block_id") or "")
    return str(blocks[-1].get("job_block_id") or "") if blocks else ""


def _structured_diagnostics(output_text: str, error_text: str) -> list[dict[str, Any]]:
    """Return a small set of exact diagnostics without assigning a cause."""

    diagnostics: list[dict[str, Any]] = []
    seen: set[tuple[Any, ...]] = set()
    # Prefer stderr provenance when ORCA duplicates the same scanner diagnostic
    # in both streams.
    for stream, text in (("stderr", error_text), ("stdout", output_text)):
        lines = str(text or "").splitlines()
        for position, line in enumerate(lines):
            signal = _MPI_PROCESS_SIGNAL_RE.match(line)
            if signal is not None:
                key = (
                    "process_signal",
                    int(signal.group("rank")),
                    int(signal.group("pid")),
                    signal.group("host"),
                    int(signal.group("signal")),
                    signal.group("signal_name") or "",
                )
                if key not in seen:
                    item: dict[str, Any] = {
                        "stream": stream,
                        "source_line": position + 1,
                        "kind": "process_signal",
                        "process_rank": int(signal.group("rank")),
                        "process_id": int(signal.group("pid")),
                        "host": signal.group("host"),
                        "signal_number": int(signal.group("signal")),
                    }
                    if signal.group("signal_name"):
                        item["signal_name_as_printed"] = signal.group("signal_name")
                    diagnostics.append(item)
                    seen.add(key)

            location = _SCANNER_LOCATION_RE.match(line)
            if location is None:
                continue
            unknown = None
            last_token = None
            unknown_line = None
            for lookahead in range(position + 1, min(position + 5, len(lines))):
                if unknown is None:
                    unknown = _SCANNER_UNKNOWN_IDENTIFIER_RE.match(lines[lookahead])
                    if unknown is not None:
                        unknown_line = lookahead + 1
                        continue
                token_match = _SCANNER_LAST_TOKEN_RE.match(lines[lookahead])
                if token_match is not None:
                    last_token = token_match.group("token")
            if unknown is None:
                continue
            key = (
                "scanner_unknown_identifier",
                location.group("file"),
                int(location.group("line")),
                unknown.group("block"),
                int(unknown.group("input_line")),
                last_token or "",
            )
            if key in seen:
                continue
            item = {
                "stream": stream,
                "source_line": unknown_line,
                "kind": "scanner_unknown_identifier",
                "emitter_file": location.group("file"),
                "emitter_line": int(location.group("line")),
                "block": unknown.group("block"),
                "input_line": int(unknown.group("input_line")),
            }
            if last_token:
                item["last_token"] = last_token
            diagnostics.append(item)
            seen.add(key)
        if len(diagnostics) >= _MAX_STRUCTURED_DIAGNOSTICS:
            break
    return diagnostics[:_MAX_STRUCTURED_DIAGNOSTICS]


def _failure_excerpts(output_text: str, error_text: str) -> list[dict[str, Any]]:
    """Return bounded exact text around ORCA error markers without interpreting it."""

    excerpts: list[dict[str, Any]] = []
    seen: set[str] = set()
    for stream, text in (("stderr", error_text), ("stdout", output_text)):
        lines = str(text or "").splitlines()
        covered_until = 0
        for position, line in enumerate(lines):
            if position < covered_until or not any(
                marker.casefold() in line.casefold()
                for marker in _OUTPUT_ERROR_MARKERS
            ):
                continue
            end = min(len(lines), position + _MAX_FAILURE_EXCERPT_LINES)
            excerpt = "\n".join(lines[position:end]).strip()
            if not excerpt:
                continue
            if len(excerpt) > _MAX_FAILURE_EXCERPT_CHARS:
                excerpt = excerpt[:_MAX_FAILURE_EXCERPT_CHARS].rstrip()
            if excerpt not in seen:
                excerpts.append(
                    {
                        "stream": stream,
                        "source_line": position + 1,
                        "text": excerpt,
                    }
                )
                seen.add(excerpt)
            covered_until = end
            if len(excerpts) >= _MAX_FAILURE_EXCERPTS:
                return excerpts
    return excerpts


def _output_role_hint(filename: str, orca_started: bool, normal: bool, error: bool) -> str:
    normalized = str(filename or "").casefold()
    # Known sidecar formats remain auxiliary even when their header happens to
    # mention ORCA.  A role hint is structural evidence, not a final selector.
    if normalized.endswith(".smd.out"):
        return "orca_auxiliary_output"
    if orca_started or normal or error:
        return "orca_program_output"
    return "unclassified_output"


def _marker_inventory(text: str) -> list[str]:
    markers = [
        *_SUCCESS_MARKERS,
        *_OUTPUT_ERROR_MARKERS,
        "TD-DFT/TDA EXCITED STATES",
        "JOB NUMBER",
        "FINAL SINGLE POINT ENERGY",
    ]
    return [marker for marker in dict.fromkeys(markers) if marker.casefold() in text.casefold()]


def _annotate_failure_pages(text: str, pages: list[dict[str, Any]]) -> None:
    """Attach exact ORCA error markers to the pages that contain them."""

    for page in pages:
        start = max(0, int(page.get("start_char") or 0))
        end = max(start, min(int(page.get("end_char") or start), len(text)))
        page_text = text[start:end].casefold()
        markers = [
            marker
            for marker in dict.fromkeys(_OUTPUT_ERROR_MARKERS)
            if marker.casefold() in page_text
        ][:_MAX_FAILURE_MARKERS_PER_PAGE]
        if not markers:
            page.pop("failure_markers", None)
            continue
        page["failure_markers"] = markers
        search_landmarks = [
            str(item)
            for item in page.get("search_landmarks") or []
            if str(item)
        ]
        page["search_landmarks"] = list(dict.fromkeys([*search_landmarks, *markers]))


def _failure_evidence_page_ids(pages: list[dict[str, Any]]) -> list[str]:
    page_ids = [
        str(page.get("page_id") or "")
        for page in pages
        if page.get("failure_markers") and str(page.get("page_id") or "")
    ]
    return page_ids[-_MAX_FAILURE_EVIDENCE_PAGES:]


def _program_version(text: str) -> str:
    match = _PROGRAM_VERSION_RE.search(text or "")
    return str(match.group("version") if match else "")[:40]


def _remove_stale_record_outputs(
    run_id: str,
    root: Path,
    groups: list[OutputFileGroup],
    *,
    job_id: Optional[str] = None,
) -> None:
    """Remove records that are stale within the current parse scope.

    A full-run parse may reconcile the entire ``parsed/orca_outputs`` tree.  A
    job-scoped parse must only reconcile records that already belong to that
    same job.  Remote monitoring parses downloaded jobs one at a time; treating
    every other job's record as stale causes the parser directory to retain only
    the final job in a submission.

    Records with missing or unreadable ownership metadata are deliberately kept
    during a scoped parse.  Deleting an unowned directory would be unsafe; a
    later full-run repair can reconcile it explicitly.
    """

    parsed_root = root / "parsed" / "orca_outputs"
    if not parsed_root.exists():
        return

    expected = {
        _record_id(group.out_path.relative_to(root).as_posix(), group.out_path)
        for group in groups
    }
    scoped_job_id = str(job_id or "").strip()
    stale_prefixes: list[str] = []

    for record_dir in parsed_root.iterdir():
        if not record_dir.is_dir() or record_dir.name in expected:
            continue

        if scoped_job_id:
            record = _read_json_dict(record_dir / "output_record.json")
            record_job_id = str(record.get("source_job_id") or "").strip()
            if record_job_id != scoped_job_id:
                continue

        stale_prefixes.append(f"parsed/orca_outputs/{record_dir.name}/")
        shutil.rmtree(record_dir)

    if not stale_prefixes:
        return

    manifest = read_manifest(run_id)
    artifacts = [
        item
        for item in manifest.get("artifacts", [])
        if not any(str(item.get("relpath") or "").startswith(prefix) for prefix in stale_prefixes)
    ]
    if artifacts != manifest.get("artifacts", []):
        update_manifest(run_id, artifacts=artifacts)

def _reset_record_output(run_id: str, root: Path, base_rel: str) -> None:
    target = root / base_rel
    if target.exists():
        shutil.rmtree(target)
    prefix = base_rel.rstrip("/") + "/"
    manifest = read_manifest(run_id)
    artifacts = [
        item
        for item in manifest.get("artifacts", [])
        if not str(item.get("relpath") or "").startswith(prefix)
    ]
    if artifacts != manifest.get("artifacts", []):
        update_manifest(run_id, artifacts=artifacts)


def compact_record_for_tool(
    record: Dict[str, Any],
    *,
    catalog_page_size: int | None = None,
) -> Dict[str, Any]:
    pages = record.get("pages") if isinstance(record.get("pages"), list) else []
    if catalog_page_size is None:
        catalog_page_size = load_paged_text_config().catalog_page_size
    preview: list[dict[str, Any]] = []
    for page in pages[:catalog_page_size]:
        if not isinstance(page, dict):
            continue
        item: dict[str, Any] = {
            "page_id": page.get("page_id"),
            "label": page.get("label"),
        }
        if int(page.get("part_count") or 1) > 1:
            item["part"] = page.get("part")
            item["part_count"] = page.get("part_count")
        landmarks = page.get("landmarks")
        if isinstance(landmarks, list) and landmarks:
            item["landmarks"] = landmarks
        if int(page.get("landmark_count") or 0) > len(landmarks or []):
            item["more_landmarks"] = True
        failure_markers = page.get("failure_markers")
        if isinstance(failure_markers, list) and failure_markers:
            item["failure_markers"] = failure_markers
        preview.append(item)

    out: Dict[str, Any] = {
        "record_id": record.get("record_id"),
        "record_key": record.get("record_key"),
        "submission_id": record.get("source_submission_id"),
        "job_id": record.get("source_job_id"),
        "source_filename": record.get("source_filename"),
        "output_role_hint": record.get("output_role_hint"),
        "job_block_count": record.get("job_block_count"),
        "page_count": record.get("page_count"),
        "last_page_id": record.get("last_page_id"),
        "failure_evidence_page_ids": record.get("failure_evidence_page_ids"),
        "failure_excerpts": record.get("failure_excerpts"),
        "termination": record.get("termination"),
        "output_record_relpath": record.get("output_record_relpath"),
        "page_index_relpath": record.get("page_index_relpath"),
        "section_index_relpath": record.get("section_index_relpath"),
        "catalog": preview,
    }
    if record.get("exit_code") not in (None, 0, "0"):
        out["exit_code"] = record.get("exit_code")
    if record.get("orca_terminated_normally"):
        out["normal_termination"] = True
    if record.get("program_version"):
        out["program_version"] = record.get("program_version")
    if record.get("has_stderr"):
        out["has_stderr"] = True
    if record.get("has_orca_error"):
        out["has_orca_error"] = True
    if len(pages) > len(preview):
        out["next_catalog_offset"] = len(preview)
    return {key: value for key, value in out.items() if value not in (None, "", [], {})}



def _read_text_exact(path: Path) -> str:
    with path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
        return handle.read()


def _write_text_exact(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)

def _source_submission_id(root: Path, path: Path) -> str:
    try:
        parts = path.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return ""
    if len(parts) >= 7 and parts[0] == "remote" and parts[1] == "submissions" and parts[3] == "jobs" and parts[5] == "downloaded":
        return parts[2]
    return ""


def _source_job_id(root: Path, path: Path) -> str:
    try:
        parts = path.resolve().relative_to(root.resolve()).parts
    except ValueError:
        return ""
    if len(parts) >= 7 and parts[0] == "remote" and parts[1] == "submissions" and parts[3] == "jobs" and parts[5] == "downloaded":
        return parts[4]
    return ""


def _source_record_key(root: Path, submission_id: str, job_id: str) -> str:
    match = re.search(r"_(\d+)$", str(job_id or ""))
    if not submission_id or not match:
        return ""
    job_position = int(match.group(1)) - 1
    for batch_path in sorted((root / "batches").glob("*/batch.json")):
        try:
            batch = json.loads(batch_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        chunks = sorted(
            [item for item in batch.get("submitted_chunks") or [] if isinstance(item, dict)],
            key=lambda item: int(item.get("chunk_index") or 0),
        )
        offset = 0
        for chunk in chunks:
            count = int(chunk.get("job_count") or 0)
            if str(chunk.get("submission_id") or "") == submission_id:
                entries = batch.get("entries") or []
                index = offset + job_position
                if 0 <= index < len(entries) and isinstance(entries[index], dict):
                    return str(entries[index].get("molecule_id") or "")
                return ""
            offset += count
    return ""


def _record_id(relpath: str, path: Path) -> str:
    stem = Path(relpath).stem
    digest = hashlib.sha1((relpath + ":" + _file_digest(path)).encode("utf-8")).hexdigest()[:10]
    safe_stem = re.sub(r"[^A-Za-z0-9_.-]+", "_", stem).strip("._-") or "orca_output"
    return f"{safe_stem}_{digest}"


def _contains_any(lines: Iterable[str], markers: Iterable[str]) -> bool:
    marker_list = [marker.lower() for marker in markers]
    return any(any(marker in line.lower() for marker in marker_list) for line in lines)


def _read_exit_code(path: Optional[Path]) -> Optional[int]:
    if not path or not path.exists():
        return None
    try:
        return int(path.read_text(encoding="utf-8", errors="replace").strip().split()[0])
    except Exception:
        return None
