from __future__ import annotations

import hashlib
import re
from pathlib import Path
from typing import Any, Dict

from orca_openclaw.core.json_io import read_json
from orca_openclaw.core.run_store import artifact_root, read_manifest, run_dir
from orca_openclaw.remote.job_index import ACTIVE_STATES
from orca_openclaw.remote.job_store import iter_job_states
from orca_openclaw.remote.submission_store import iter_submission_states


_ROUTE_LINE_RE = re.compile(r"^\s*!\s*(?P<body>.*?)\s*$", re.MULTILINE)
_XYZFILE_RE = re.compile(
    r"^\s*\*\s+xyzfile\s+(?P<charge>[-+]?\d+)\s+(?P<multiplicity>\d+)\s+(?P<filename>\S+)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
_INLINE_XYZ_RE = re.compile(
    r"^\s*\*\s+xyz\s+(?P<charge>[-+]?\d+)\s+(?P<multiplicity>\d+)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
_BASIS_DECLARATION_RE = re.compile(
    r"^\s*(?P<keyword>NewGTO|NewAuxGTO|NewAuxJGTO|NewAuxCGTO|NewAuxJKGTO)"
    r"\s+(?P<target>\S+)\s+(?P<basis>\"[^\"]+\"|'[^']+'|\S+)",
    re.IGNORECASE | re.MULTILINE,
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _input_signature(root: Path, job: dict[str, Any]) -> dict[str, Any]:
    """Describe the immutable staged input without assigning scientific meaning."""

    submission_id = str(job.get("submission_id") or "")
    job_id = str(job.get("job_id") or "")
    base = root / "remote" / "submissions" / submission_id / "jobs" / job_id
    input_path = base / "bundle" / "ORCA.inp"
    if not input_path.is_file():
        input_path = base / "downloaded" / "ORCA.inp"
    if not input_path.is_file():
        return {}

    text = input_path.read_text(encoding="utf-8", errors="replace")
    signature: dict[str, Any] = {
        "sha256": _sha256(input_path),
        "snapshot_relpath": input_path.relative_to(root).as_posix(),
    }
    simple_input_lines = [
        match.group("body").strip()
        for match in _ROUTE_LINE_RE.finditer(text)
        if match.group("body").strip()
    ]
    if simple_input_lines:
        signature["simple_input_lines"] = simple_input_lines[:8]

    basis_declarations = [
        {
            "keyword": match.group("keyword"),
            "target": match.group("target"),
            "basis": match.group("basis").strip("\"'"),
        }
        for match in _BASIS_DECLARATION_RE.finditer(text)
    ]
    if basis_declarations:
        signature["basis_declarations"] = basis_declarations[:20]

    xyzfile = _XYZFILE_RE.search(text)
    inline = _INLINE_XYZ_RE.search(text)
    if xyzfile:
        filename = xyzfile.group("filename").strip("\"'")
        coordinate: dict[str, Any] = {
            "mode": "xyzfile",
            "charge": int(xyzfile.group("charge")),
            "multiplicity": int(xyzfile.group("multiplicity")),
            "filename": filename,
        }
        sidecar = base / "bundle" / Path(filename).name
        if sidecar.is_file():
            coordinate["sha256"] = _sha256(sidecar)
        signature["coordinate"] = coordinate
    elif inline:
        signature["coordinate"] = {
            "mode": "inline_xyz",
            "charge": int(inline.group("charge")),
            "multiplicity": int(inline.group("multiplicity")),
        }
    return signature


def _effective_active_space(facts: dict[str, Any]) -> dict[str, Any]:
    active = facts.get("casscf_active_space")
    effective = active.get("effective") if isinstance(active, dict) else None
    if not isinstance(effective, dict):
        return {}
    return {
        key: effective.get(key)
        for key in ("active_electrons", "active_orbitals", "active_orbital_range")
        if effective.get(key) not in (None, "", [], {})
    }


def _state_spaces(facts: dict[str, Any]) -> list[dict[str, Any]]:
    casscf = facts.get("casscf")
    sections = casscf.get("state_sections") if isinstance(casscf, dict) else None
    spaces: list[dict[str, Any]] = []
    observed: set[tuple[int, int]] = set()
    for section in sections if isinstance(sections, list) else []:
        if not isinstance(section, dict):
            continue
        multiplicity = section.get("multiplicity")
        roots = section.get("declared_nroots")
        if not isinstance(multiplicity, int) or not isinstance(roots, int):
            continue
        key = (multiplicity, roots)
        if key in observed:
            continue
        observed.add(key)
        spaces.append({"multiplicity": multiplicity, "declared_nroots": roots})
    return spaces[:16]


def _electronic_facts_summary(root: Path, record_id: str) -> dict[str, Any]:
    relpath = f"parsed/orca_outputs/{record_id}/electronic_structure_facts.json"
    path = root / relpath
    if not path.is_file():
        return {}
    payload = read_json(path)
    if not isinstance(payload, dict):
        return {}

    blocks: list[dict[str, Any]] = []
    for block in payload.get("job_blocks") or []:
        if not isinstance(block, dict) or not isinstance(block.get("facts"), dict):
            continue
        facts = block["facts"]
        item: dict[str, Any] = {
            "job_block_id": str(block.get("job_block_id") or ""),
        }
        available = [str(value) for value in facts.get("available_fields") or [] if value]
        if available:
            item["available_fields"] = available[:20]
        if facts.get("final_single_point_energy_hartree") is not None:
            item["final_energy"] = {
                "hartree": facts["final_single_point_energy_hartree"],
                **(
                    {"scope": facts["final_single_point_energy_scope"]}
                    if facts.get("final_single_point_energy_scope")
                    else {}
                ),
            }
        active_space = _effective_active_space(facts)
        if active_space:
            item["effective_active_space"] = active_space
        state_spaces = _state_spaces(facts)
        if state_spaces:
            item["state_spaces"] = state_spaces
        ailft = facts.get("ailft")
        if isinstance(ailft, dict):
            methods = list(
                dict.fromkeys(
                    str(section.get("method") or "")
                    for section in ailft.get("sections") or []
                    if isinstance(section, dict) and section.get("method")
                )
            )
            if methods:
                item["ailft_methods"] = methods
        blocks.append({key: value for key, value in item.items() if value not in (None, "", [], {})})
    return {
        "facts_relpath": relpath,
        **({"job_blocks": blocks[:8]} if blocks else {}),
    }


def _result_index(root: Path, record_paths: list[Path]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for path in record_paths:
        record = read_json(path)
        if not isinstance(record, dict):
            continue
        record_id = str(record.get("record_id") or path.parent.name)
        item: dict[str, Any] = {
            "record_id": record_id,
            "job_id": str(record.get("source_job_id") or ""),
            "program_version": str(record.get("program_version") or ""),
            "termination": record.get("termination"),
            "output_record_relpath": path.relative_to(root).as_posix(),
            "section_index_relpath": str(record.get("section_index_relpath") or ""),
        }
        failure_excerpts = record.get("failure_excerpts")
        if isinstance(failure_excerpts, list) and failure_excerpts:
            item["failure_excerpts"] = failure_excerpts[:2]
        item.update(_electronic_facts_summary(root, record_id))
        results.append(
            {key: value for key, value in item.items() if value not in (None, "", [], {})}
        )
    return results


def _calculation_index(root: Path, jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    calculations: list[dict[str, Any]] = []
    for job in jobs:
        records = [
            str(item.get("record_id") or "")
            for item in job.get("parsed_output_records") or []
            if isinstance(item, dict) and item.get("record_id")
        ]
        item: dict[str, Any] = {
            "job_id": str(job.get("job_id") or ""),
            "submission_id": str(job.get("submission_id") or ""),
            "state": str(job.get("job_state") or ""),
            "input_relpath": str(job.get("input_relpath") or ""),
            "exit_code": job.get("exit_code"),
            "normal_termination": job.get("orca_terminated_normally"),
            "record_ids": records,
        }
        signature = _input_signature(root, job)
        if signature:
            item["input_signature"] = signature
        elif job.get("input_hash"):
            item["staged_input_hash"] = str(job["input_hash"])
        calculations.append(
            {key: value for key, value in item.items() if value not in (None, "", [], {})}
        )
    return calculations


def inspect_workflow_state(run_id: str, *, offset: int = 0, limit: int = 8) -> Dict[str, Any]:
    rd = run_dir(run_id, create=False)
    if not rd.exists():
        return {"status": "missing", "summary": "No local run workspace exists.", "run_id": run_id}
    manifest = read_manifest(run_id)
    artifacts = manifest.get("artifacts") or []
    jobs = iter_job_states(run_id)
    submissions = iter_submission_states(run_id)
    active_submissions = [s for s in submissions if s.get("submission_state") not in {"completed", "failed", "cancelled"}]
    completed_submissions = [s for s in submissions if s.get("submission_state") == "completed"]
    latest_submission = submissions[-1] if submissions else {}
    latest_job = jobs[-1] if jobs else {}
    parsed_root = artifact_root(run_id, create=False) / "parsed" / "orca_outputs"
    parsed_records = sorted(parsed_root.glob("*/output_record.json")) if parsed_root.exists() else []
    index_offset = max(0, int(offset))
    index_limit = max(1, min(int(limit), 12))
    selected_jobs = jobs[index_offset : index_offset + index_limit]
    selected_job_ids = {str(job.get("job_id") or "") for job in selected_jobs}
    selected_records = [
        path
        for path in parsed_records
        if not jobs
        or str((read_json(path) or {}).get("source_job_id") or "") in selected_job_ids
    ][:index_limit]
    input_relpaths = list(
        dict.fromkeys(
            str(item.get("relpath") or "")
            for item in artifacts
            if item.get("kind") == "orca_input" and item.get("relpath")
        )
    )
    next_offset = index_offset + len(selected_jobs)
    return {
        "status": "observed",
        "summary": "Inspected ORCA workflow state.",
        "run_id": run_id,
        "has_input": any(a.get("kind") == "orca_input" for a in artifacts),
        "has_geometry": any(a.get("kind") == "xyz_geometry" for a in artifacts),
        "active_submission_count": len(active_submissions),
        "completed_submission_count": len(completed_submissions),
        "latest_submission_id": str(latest_submission.get("submission_id") or ""),
        "latest_submission_state": str(latest_submission.get("submission_state") or ""),
        "latest_job_id": str(latest_job.get("job_id") or ""),
        "latest_job_state": str(latest_job.get("job_state") or ""),
        "has_active_job": any(str(job.get("job_state") or "") in ACTIVE_STATES for job in jobs),
        "has_application_failure": any(str(job.get("job_state") or "") == "application_failed" for job in jobs),
        "has_infrastructure_failure": any(str(job.get("job_state") or "") in {"failed", "missing_output", "transfer_failed"} for job in jobs),
        "has_parsed_output": bool(parsed_records),
        "input_relpaths": input_relpaths[:30],
        "calculation_count": len(jobs),
        "result_count": len(parsed_records),
        "index_offset": index_offset,
        "calculation_index": _calculation_index(artifact_root(run_id, create=False), selected_jobs),
        "result_index": _result_index(artifact_root(run_id, create=False), selected_records),
        **({"next_offset": next_offset} if next_offset < len(jobs) else {}),
    }
