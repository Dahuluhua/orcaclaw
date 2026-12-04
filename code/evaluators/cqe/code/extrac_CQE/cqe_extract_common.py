from __future__ import annotations

"""Common CQE extractor wrapper.

This file intentionally reuses cqe_extract.py almost entirely.  The only
extension is raw ORCA discovery: the original OC-oriented extractor looks for
ORCA.out in fallback locations, while CQE-EI stores many valid ORCA outputs as
<job_name>.out.  We add deterministic generic *.out discovery with ORCA-content
checks and SHA-256 de-duplication, then call the original main().
"""

from pathlib import Path
import re

import cqe_extract as base

ORIGINAL_CANONICAL = base.canonical_calculations
# Version metadata describes a future 15x10 extraction run.  Existing frozen
# common_extract files retain their original historical version identifiers.
COMMON_VERSION = "extrac_cqe_15x10_common"
COMMON_RELEASE = "extrac_cqe_15x10_common"


def looks_like_orca_output(path: Path) -> bool:
    if path.suffix.lower() != ".out" or path.name.lower().startswith("slurm-"):
        return False
    try:
        text = base.read_text(path, 350_000)
    except OSError:
        return False
    upper = text.upper()
    markers = (
        "O   R   C   A",
        "ORCA TERMINATED NORMALLY",
        "FINAL SINGLE POINT ENERGY",
        "VIBRATIONAL FREQUENCIES",
        "ORBITAL ENERGIES",
        "CARTESIAN COORDINATES",
        "CHEMICAL SHIELDING SUMMARY",
    )
    return any(marker in upper for marker in markers)


def matching_input(output_path: Path) -> Path | None:
    same_stem = output_path.with_suffix(".inp")
    if same_stem.is_file():
        return same_stem
    orca = output_path.with_name("ORCA.inp")
    if orca.is_file():
        return orca
    return None


def common_canonical_calculations(task_root: Path, task_id: str):
    rows, documents = ORIGINAL_CANONICAL(task_root, task_id)
    known_outputs = {str(row.get("output_sha256", "")) for row in rows if row.get("output_sha256")}

    for output_path in sorted(task_root.rglob("*.out"), key=lambda p: p.as_posix().lower()):
        relative = base.rel(output_path, task_root)
        low = "/" + relative.lower()
        if (
            output_path.stat().st_size == 0
            or output_path.name.lower().startswith("slurm-")
            or "/parsed/orca_outputs/" in low
            or "/remote/submissions/" in low
            or not looks_like_orca_output(output_path)
        ):
            continue
        output_hash = base.digest_file(output_path)
        if output_hash in known_outputs:
            continue
        known_outputs.add(output_hash)

        input_path = matching_input(output_path)
        input_text = base.read_text(input_path) if input_path else ""
        output_text = base.read_text(output_path)
        job_label = output_path.parent.name
        row = {
            "record_id": f"common_{output_hash[:10]}",
            "job_label": job_label,
            "source_submission_id": "",
            "submission_created_at": "",
            "source_job_id": "",
            "input_path": base.rel(input_path, task_root) if input_path else "",
            "input_sha256": base.digest_file(input_path) if input_path else "",
            "output_path": relative,
            "output_sha256": output_hash,
            **base.parse_input(input_text),
            **base.output_facts(output_text, ""),
            "sidecar_count": 0,
            "sidecars": "",
        }
        rows.append(row)
        normal = bool(row["normal_termination"])
        record_id = str(row["record_id"])
        documents.append(
            base.Document(
                "orca_output",
                relative,
                base.output_projection(output_text, task_id),
                job_label,
                record_id,
                normal,
            )
        )
        documents.extend(
            base.result_section_documents(output_text, relative, job_label, record_id, normal, task_id, input_text)
        )
        if input_text:
            documents.append(
                base.Document(
                    "orca_input",
                    str(row["input_path"]),
                    input_text,
                    job_label,
                    record_id,
                    normal,
                )
            )
    return rows, documents


def main() -> int:
    base.VERSION = COMMON_VERSION
    base.RELEASE = COMMON_RELEASE
    base.canonical_calculations = common_canonical_calculations
    return base.main()


if __name__ == "__main__":
    raise SystemExit(main())
