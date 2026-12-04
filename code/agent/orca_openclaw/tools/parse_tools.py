from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from pathlib import Path
from typing import Any, Iterable

from orca_openclaw.core.run_store import append_event, artifact_root, run_exists, safe_artifact_relpath, update_manifest, write_registered_artifact_json
from orca_openclaw.core.tool_result import artifact, result
from orca_openclaw.parse.electronic_structure import (
    compact_electronic_structure_facts,
    extract_electronic_structure_facts,
)
from orca_openclaw.parse.orca_records import compact_record_for_tool, parse_run_orca_outputs
from orca_openclaw.results.paged_text import load_paged_text_config
from orca_openclaw.results.section_retrieval import load_section_indexes, packet_id, query_record_targets, retrieve_sections


ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS = 16_000


def parse_orca_results_tool(run_id: str, job_id: str | None = None) -> dict:
    """Pre-page original ORCA outputs and return a compact page catalog."""

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    payload = parse_run_orca_outputs(run_id, job_id=job_id)
    status = str(payload.get("status") or "observed")
    if status == "missing_input":
        append_event(run_id, {"tool": "parse_orca_results", "status": "missing_input", "job_id": job_id or ""})
        return result(
            "missing_input",
            str(payload.get("summary") or "No original ORCA output files were found."),
            run_id=run_id,
        )
    if status == "missing":
        append_event(run_id, {"tool": "parse_orca_results", "status": "missing", "job_id": job_id or ""})
        return result(
            "missing",
            str(payload.get("summary") or "No ORCA output files were found."),
            run_id=run_id,
        )

    records = payload.get("records") or []
    config = load_paged_text_config()
    compact_records = [
        compact_record_for_tool(record, catalog_page_size=config.catalog_page_size)
        for record in records
    ]
    append_event(
        run_id,
        {
            "tool": "parse_orca_results",
            "status": "completed",
            "job_id": job_id or "",
            "record_count": len(records),
            "page_count": sum(int(record.get("page_count") or 0) for record in records),
        },
    )
    update_manifest(run_id, last_parse_artifact="parsed/orca_outputs")
    data: dict[str, Any] = {"records": compact_records}
    if job_id:
        data["job_id"] = job_id
    return result(
        "completed",
        "Pre-paged ORCA output and built a section-title index. Use retrieve_orca_output_evidence for batch evidence or read_orca_output_pages for an exact-page audit.",
        run_id=run_id,
        **data,
    )


def inspect_orca_electronic_structure_tool(
    run_id: str,
    record_id: str | None = None,
    job_id: str | None = None,
    job_block_id: str | None = None,
    atom_indices: list[int] | None = None,
    orbital_indices: list[int] | None = None,
    ao_labels: list[str] | None = None,
    top_mos: int = 8,
    frontier_window: int = 2,
) -> dict:
    """Return compact deterministic orbital, state, and labelled spectrum facts from one ORCA output."""

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    try:
        selected_atoms = _requested_nonnegative_indices(atom_indices, "atom_indices")
        selected_orbitals = _requested_nonnegative_indices(orbital_indices, "orbital_indices")
        selected_ao_labels = _requested_ao_labels(ao_labels)
        selected_top_mos = int(top_mos)
        if not 1 <= selected_top_mos <= 12:
            raise ValueError("top_mos must be between 1 and 12.")
        if selected_ao_labels and selected_atoms is None:
            raise ValueError("ao_labels requires atom_indices.")
        selected_window = max(1, min(int(frontier_window), 6))
    except (TypeError, ValueError) as exc:
        return result("missing_input", str(exc), run_id=run_id)

    root = artifact_root(run_id, create=False)
    try:
        records = _electronic_structure_record_candidates(root, record_id=record_id, job_id=job_id)
        if not records:
            parsed = parse_run_orca_outputs(run_id, job_id=job_id)
            if str(parsed.get("status") or "") == "completed":
                records = _electronic_structure_record_candidates(root, record_id=record_id, job_id=job_id)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return result(
            "failed",
            f"Could not read parsed ORCA record metadata: {type(exc).__name__}: {exc}",
            run_id=run_id,
        )
    if not records:
        return result(
            "missing_input",
            "No parsed ORCA program output matched the requested record_id/job_id.",
            run_id=run_id,
        )
    if len(records) > 1:
        return result(
            "missing_input",
            "More than one ORCA program output matched; choose one record_id or job_id.",
            run_id=run_id,
            records=[
                {
                    "record_id": row.get("record_id"),
                    "job_id": row.get("source_job_id"),
                    "source_filename": row.get("source_filename"),
                }
                for row in records[:12]
            ],
        )

    record = records[0]
    raw_relpath = str((record.get("raw_files") or {}).get("output") or "")
    try:
        clean_raw_relpath = safe_artifact_relpath(raw_relpath, default_dir="")
        raw_path = root / clean_raw_relpath
        output_text = raw_path.read_text(encoding="utf-8", errors="replace")
    except (OSError, ValueError) as exc:
        return result(
            "failed",
            f"Could not read the parsed ORCA output: {type(exc).__name__}: {exc}",
            run_id=run_id,
        )

    section_relpath = str(record.get("section_index_relpath") or "")
    try:
        section_index = (
            _read_json_object(root / safe_artifact_relpath(section_relpath, default_dir=""))
            if section_relpath
            else {}
        )
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        return result(
            "failed",
            f"Could not read parsed ORCA section metadata: {type(exc).__name__}: {exc}",
            run_id=run_id,
        )
    source_blocks = [row for row in section_index.get("job_blocks") or [] if isinstance(row, dict)]
    if not source_blocks:
        source_blocks = [
            {
                "job_block_id": "J0001",
                "ordinal": 1,
                "orca_job_number": 1,
                "start_char": 0,
                "end_char": len(output_text),
            }
        ]

    full_blocks: list[dict[str, Any]] = []
    for block in source_blocks:
        start = max(0, int(block.get("start_char") or 0))
        end = max(start, min(int(block.get("end_char") or len(output_text)), len(output_text)))
        facts = extract_electronic_structure_facts(output_text[start:end])
        full_blocks.append(
            {
                "job_block_id": str(block.get("job_block_id") or ""),
                "ordinal": int(block.get("ordinal") or len(full_blocks) + 1),
                "orca_job_number": int(block.get("orca_job_number") or len(full_blocks) + 1),
                "facts": facts,
            }
        )

    requested_block = str(job_block_id or "").strip()
    selected_blocks = [
        block
        for block in full_blocks
        if not requested_block or block["job_block_id"] == requested_block
    ]
    if not selected_blocks:
        return result(
            "missing_input",
            f"Unknown job_block_id {requested_block!r} for record {record.get('record_id')!r}.",
            run_id=run_id,
            job_block_ids=[block["job_block_id"] for block in full_blocks],
        )
    if not requested_block and len(selected_blocks) > 8:
        return result(
            "missing_input",
            "This output contains more than 8 ORCA job blocks; choose one job_block_id for a bounded result.",
            run_id=run_id,
            job_block_count=len(selected_blocks),
            job_block_ids=[block["job_block_id"] for block in selected_blocks[:12]],
        )

    source = _electronic_structure_source_files(root, record)
    source_job_termination = _source_job_termination(root, record)
    reported_generated_files: list[dict[str, str]] = []
    reported_keys: set[tuple[str, str]] = set()
    for block in selected_blocks:
        representations = block["facts"].get("orbital_representations")
        if not isinstance(representations, dict):
            continue
        for item in representations.get("reported_generated_files") or []:
            if not isinstance(item, dict) or not item.get("kind") or not item.get("filename"):
                continue
            reported = {
                "kind": str(item["kind"]),
                "filename": str(item["filename"]),
            }
            key = (reported["kind"], reported["filename"].casefold())
            if key not in reported_keys:
                reported_generated_files.append(reported)
                reported_keys.add(key)

    retained_by_filename = {
        Path(relpath).name.casefold(): relpath
        for relpath in source.get("retained_orbital_file_relpaths") or []
    }
    orbital_files: dict[str, Any] = {}
    if reported_generated_files:
        retained_generated_files: list[dict[str, str]] = []
        reported_but_not_retained: list[dict[str, str]] = []
        for reported in reported_generated_files:
            relpath = retained_by_filename.get(Path(reported["filename"]).name.casefold())
            if relpath:
                retained_generated_files.append({**reported, "relpath": relpath})
            else:
                reported_but_not_retained.append(reported)
        orbital_files = {
            "reported_generated_files": reported_generated_files,
            "retained_generated_files": retained_generated_files,
            "reported_but_not_retained": reported_but_not_retained,
        }
    fact_relpath = f"parsed/orca_outputs/{record['record_id']}/electronic_structure_facts.json"
    full_payload = {
        "schema_version": "orca.electronic-structure-facts.v1",
        "record_id": record.get("record_id"),
        "source_submission_id": record.get("source_submission_id"),
        "source_job_id": record.get("source_job_id"),
        "source": {
            "output_relpath": clean_raw_relpath,
            "output_sha256": _sha256_file(raw_path),
            **source,
        },
        "job_blocks": full_blocks,
    }
    written = write_registered_artifact_json(
        run_id,
        kind="parsed_electronic_structure_facts",
        relpath=fact_relpath,
        data=full_payload,
        name="electronic_structure_facts.json",
    )

    composition_available_in_artifact = any(
        _facts_have_orbital_composition(block["facts"])
        for block in selected_blocks
    )
    compact_blocks = [
        {
            "job_block_id": block["job_block_id"],
            "orca_job_number": block["orca_job_number"],
            "facts": compact_electronic_structure_facts(
                block["facts"],
                atom_indices=selected_atoms,
                orbital_indices=selected_orbitals,
                ao_labels=selected_ao_labels,
                top_mos=selected_top_mos,
                frontier_window=selected_window,
            ),
        }
        for block in selected_blocks
    ]
    composition_in_response = _prompt_blocks_include_orbital_composition(compact_blocks)
    unrestricted_candidates = any(
        (
            (block.get("facts") or {})
            .get("top_mos_for_selected_atoms", {})
            .get("orbital_index_semantics", {})
            .get("representation")
            == "unrestricted_spin_orbitals"
        )
        for block in compact_blocks
    )
    response_summary = (
        "Parsed facts; parsing succeeded, not necessarily the ORCA job "
        "(see source_job_termination)."
    )
    if any(
        isinstance((block.get("facts") or {}).get("excited_states"), dict)
        for block in compact_blocks
    ):
        response_summary = (
            "Parsed labelled excited-state spectra, including separate spin-free/scalar and "
            "SOC-corrected tables when printed. Use brightest_transitions for navigation, "
            "then verify assignments from state/orbital evidence. Parsing succeeded, not "
            "necessarily the ORCA job (see source_job_termination)."
        )
    orbital_character: dict[str, Any] = {
        # Keep the original field for callers, but make its source and the
        # independently bounded response view explicit.
        "composition_available": composition_available_in_artifact,
        "composition_available_in_artifact": composition_available_in_artifact,
        "composition_in_response": composition_in_response,
    }
    if unrestricted_candidates:
        orbital_character["usable_for_spatial_active_selection"] = False
        response_summary = (
            "Warning: alpha/beta MO indices are channel-local, not a CASSCF spatial "
            "active-space selection. "
            + response_summary
        )
    if not composition_available_in_artifact:
        orbital_character.update(
            {
                "reason": "No Loewdin per-MO composition table was present; MO number, energy, and occupation do not establish orbital character.",
                "next_input": "%output\n  Print[P_ReducedOrbPopMO_L] 1\nend",
                "frontier_only_keyword": "FMOPop",
            }
        )
        if selected_atoms is not None or selected_ao_labels is not None:
            response_summary = (
                "No per-MO atom/AO composition was printed for this targeted query. "
                "Atomic populations, orbital energies/occupations, and alpha/beta indices "
                "cannot identify or verify spatial active orbitals; "
                "orbital_character.next_input gives the ORCA setting for per-MO composition."
            )
    retained_gbw = list(source.get("retained_gbw_relpaths") or [])[:8]
    if retained_gbw:
        orbital_character["retained_gbw_relpaths"] = retained_gbw
        orbital_character["reuse_note"] = (
            "One explicit reuse path is to stage a retained GBW relpath with input_sidecars, "
            "then declare MOREAD and a matching %moinp filename. Reusing orbitals does not by "
            "itself select or verify an active space."
        )

    facts_found = any(bool(block["facts"].get("available_fields")) for block in selected_blocks)
    append_event(
        run_id,
        {
            "tool": "inspect_orca_electronic_structure",
            "status": "completed",
            "record_id": record.get("record_id"),
            "job_id": record.get("source_job_id"),
            "job_block_count": len(selected_blocks),
            "facts_found": facts_found,
            "orbital_composition_available": composition_available_in_artifact,
            "artifact_relpath": fact_relpath,
        },
    )
    response = result(
        "completed",
        response_summary,
        run_id=run_id,
        artifacts=[artifact(written["kind"], written["relpath"], written.get("name"))],
        record_id=record.get("record_id"),
        job_id=record.get("source_job_id"),
        facts_found=facts_found,
        status_scope={
            "tool_status_completed_means": "fact_extraction_completed",
            "does_not_establish": "source_calculation_completed_normally",
            "source_calculation_status_field": "source_job_termination",
        },
        source_job_termination=source_job_termination,
        job_blocks=compact_blocks,
        orbital_character=orbital_character,
        **({"orbital_files": orbital_files} if orbital_files else {}),
        **({"property_relpaths": source["property_relpaths"][:8]} if source.get("property_relpaths") else {}),
    )
    return _bound_electronic_structure_response(
        response,
        composition_available_in_artifact=composition_available_in_artifact,
    )


def extract_orca_output_values_tool(
    run_id: str,
    record_id: str,
    fields: list[dict[str, Any]],
) -> dict:
    """Run one bounded, caller-defined extraction over one exact ORCA record."""

    if not run_exists(run_id):
        return result(
            "missing",
            "No local run workspace exists for the requested run_id.",
            run_id=run_id,
        )
    try:
        from orca_openclaw.results.output_extraction import (
            OutputExtractionError,
            extract_output_fields,
        )
    except ImportError as exc:
        return result(
            "failed",
            f"ORCA output extraction dependency is unavailable: {exc}",
            run_id=run_id,
        )
    try:
        extracted = extract_output_fields(
            run_id=run_id,
            record_id=record_id,
            fields=fields,
        )
    except OutputExtractionError as exc:
        return result("missing_input", str(exc), run_id=run_id)
    except (OSError, json.JSONDecodeError) as exc:
        return result(
            "failed",
            f"Could not extract ORCA output values: {type(exc).__name__}: {exc}",
            run_id=run_id,
        )

    digest = hashlib.sha256(
        json.dumps(
            {"record_id": record_id, "fields": fields},
            ensure_ascii=False,
            sort_keys=True,
            default=str,
        ).encode("utf-8")
    ).hexdigest()[:12]
    relpath = (
        f"parsed/orca_outputs/{record_id}/extractions/"
        f"output_values_{digest}.json"
    )
    written = write_registered_artifact_json(
        run_id,
        kind="orca_output_values",
        relpath=relpath,
        data=extracted,
        name=f"output_values_{digest}.json",
    )
    status = str(extracted.get("status") or "observed")
    found = int(extracted.get("found_field_count") or 0)
    requested = int(extracted.get("requested_field_count") or 0)
    summary = (
        f"Extracted all {found} requested values from the exact ORCA record."
        if status == "completed"
        else f"Extracted {found} of {requested} requested values; inspect each missing field reason."
        if status == "observed"
        else "None of the requested patterns matched the selected ORCA output scopes."
    )
    append_event(
        run_id,
        {
            "tool": "extract_orca_output_values",
            "status": status,
            "record_id": record_id,
            "requested_field_count": requested,
            "found_field_count": found,
            "artifact_relpath": relpath,
        },
    )
    return result(
        status,
        summary,
        run_id=run_id,
        artifacts=[artifact(written["kind"], written["relpath"], written.get("name"))],
        **extracted,
    )


def _bound_electronic_structure_prompt_blocks(
    blocks: list[dict[str, Any]],
    *,
    max_chars: int = ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS,
) -> tuple[list[dict[str, Any]], dict[str, Any] | None]:
    if _serialized_chars(blocks) <= max_chars:
        return blocks, None

    priority_fields = {
        "final_single_point_energy_hartree",
        "final_single_point_energy_scope",
        "spin_contamination",
        "available_fields",
        "atomic_populations",
        "orbital_energies",
        "casscf_active_space",
        "active_orbitals",
        "natural_occupations",
        "orbital_compositions",
        "top_mos_for_selected_atoms",
        "orbital_representations",
        "excited_states",
        "casscf",
        "nevpt2",
        "ailft",
        "multireference_tables",
        "orbital_composition_available",
    }
    reduced = [
        {
            "job_block_id": block.get("job_block_id"),
            "orca_job_number": block.get("orca_job_number"),
            "facts": {
                key: value
                for key, value in (block.get("facts") or {}).items()
                if key in priority_fields
            },
        }
        for block in blocks
    ]
    for block in reduced:
        facts = block["facts"]
        active_orbitals = facts.get("active_orbitals")
        compositions = facts.get("orbital_compositions")
        if (
            isinstance(active_orbitals, dict)
            and active_orbitals.get("selection_scope")
            == "complete_effective_active_range"
            and isinstance(compositions, dict)
            and compositions.get("default_selection")
            == "effective_active_orbital_range"
        ):
            # The joined rows already retain the active indices, occupations,
            # units, scheme, and leading composition. Avoid spending prompt
            # budget on a second copy of the same full-range table.
            facts.pop("orbital_compositions", None)
            active_orbitals["duplicate_full_composition_table_omitted"] = True
    selected = reduced
    nested_list_limit: int | None = None
    if _serialized_chars(selected) > max_chars:
        for candidate_limit in (12, 8, 4, 2, 1):
            # Preserve every selected ORCA job block.  The limit applies to
            # tables inside each block, not to the outer block list.
            candidate = [
                {
                    "job_block_id": block.get("job_block_id"),
                    "orca_job_number": block.get("orca_job_number"),
                    "facts": _truncate_nested_prompt_lists(
                        block.get("facts") or {}, candidate_limit
                    ),
                }
                for block in reduced
            ]
            if _serialized_chars(candidate) <= max_chars:
                selected = candidate
                nested_list_limit = candidate_limit
                break
        else:
            selected = _minimal_electronic_structure_prompt_blocks(blocks)

    if _serialized_chars(selected) > max_chars:
        selected = [
            {
                "job_block_id": block.get("job_block_id"),
                "orca_job_number": block.get("orca_job_number"),
                "facts": {
                    "fact_fields_in_artifact": sorted((block.get("facts") or {}).keys())[:16],
                    "facts_omitted_from_response": True,
                },
            }
            for block in blocks
        ]

    prompt_limit: dict[str, Any] = {
        "applied": True,
        "facts_max_chars": max_chars,
        "full_facts_are_in_artifact": True,
        "narrowing_recommendation": (
            "Repeat with one job_block_id and narrower orbital_indices or "
            "atom_indices to bring the needed rows into the response."
        ),
    }
    if nested_list_limit is not None:
        prompt_limit["nested_list_item_limit"] = nested_list_limit
    return selected, prompt_limit


def _bound_electronic_structure_response(
    response: dict[str, Any],
    *,
    composition_available_in_artifact: bool,
) -> dict[str, Any]:
    """Apply the prompt cap to the final serialized tool result.

    The complete facts have already been saved as an artifact.  This function
    only bounds the prompt-facing copy and never uses that bounded copy to
    decide whether a fact existed in the source output.
    """

    original = deepcopy(response)
    _set_composition_response_scope(
        original,
        composition_available_in_artifact=composition_available_in_artifact,
        response_limited=False,
    )
    if _serialized_chars(original) <= ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS:
        return original

    original_blocks = list((original.get("data") or {}).get("job_blocks") or [])
    without_blocks = deepcopy(original)
    without_blocks.setdefault("data", {})["job_blocks"] = []
    without_blocks["data"]["prompt_limit"] = _electronic_structure_prompt_limit(0)
    _set_composition_response_scope(
        without_blocks,
        composition_available_in_artifact=composition_available_in_artifact,
        response_limited=True,
    )
    block_budget = max(
        256,
        ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS
        - _serialized_chars(without_blocks)
        - 128,
    )

    candidate = without_blocks
    for _ in range(6):
        bounded_blocks, prompt_limit = _bound_electronic_structure_prompt_blocks(
            original_blocks,
            max_chars=block_budget,
        )
        candidate = deepcopy(original)
        candidate.setdefault("data", {})["job_blocks"] = bounded_blocks
        candidate["data"]["prompt_limit"] = prompt_limit or _electronic_structure_prompt_limit(
            block_budget
        )
        candidate["data"]["prompt_limit"]["response_max_chars"] = (
            ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS
        )
        _set_composition_response_scope(
            candidate,
            composition_available_in_artifact=composition_available_in_artifact,
            response_limited=True,
        )
        overflow = _serialized_chars(candidate) - ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS
        if overflow <= 0:
            return candidate
        block_budget = max(256, block_budget - overflow - 128)

    # Optional retained-file catalogs can be recovered from the artifact and
    # are less important than keeping one clear fact summary for every block.
    data = candidate.setdefault("data", {})
    data.pop("orbital_files", None)
    data.pop("property_relpaths", None)
    orbital_character = data.get("orbital_character")
    if isinstance(orbital_character, dict):
        orbital_character.pop("retained_gbw_relpaths", None)
        orbital_character.pop("reuse_note", None)
    if _serialized_chars(candidate) <= ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS:
        return candidate

    data["job_blocks"] = [
        {
            "job_block_id": block.get("job_block_id"),
            "orca_job_number": block.get("orca_job_number"),
            "facts": {
                "fact_fields_in_artifact": sorted((block.get("facts") or {}).keys())[:16],
                "facts_omitted_from_response": True,
            },
        }
        for block in original_blocks
    ]
    data["prompt_limit"] = _electronic_structure_prompt_limit(0)
    _set_composition_response_scope(
        candidate,
        composition_available_in_artifact=composition_available_in_artifact,
        response_limited=True,
    )
    if _serialized_chars(candidate) > ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS:
        data["job_blocks"] = [
            {
                "job_block_id": block.get("job_block_id"),
                "orca_job_number": block.get("orca_job_number"),
                "facts_omitted_from_response": True,
            }
            for block in original_blocks
        ]
        data["prompt_limit"]["job_block_fact_summaries_omitted"] = True
    return candidate


def _electronic_structure_prompt_limit(facts_max_chars: int) -> dict[str, Any]:
    return {
        "applied": True,
        "facts_max_chars": facts_max_chars,
        "response_max_chars": ELECTRONIC_STRUCTURE_PROMPT_FACTS_MAX_CHARS,
        "full_facts_are_in_artifact": True,
        "narrowing_recommendation": (
            "Repeat with one job_block_id and narrower orbital_indices or "
            "atom_indices to bring the needed rows into the response."
        ),
    }


def _set_composition_response_scope(
    response: dict[str, Any],
    *,
    composition_available_in_artifact: bool,
    response_limited: bool,
) -> None:
    data = response.setdefault("data", {})
    composition_in_response = _prompt_blocks_include_orbital_composition(
        list(data.get("job_blocks") or [])
    )
    orbital_character = data.setdefault("orbital_character", {})
    orbital_character["composition_available"] = composition_available_in_artifact
    orbital_character["composition_available_in_artifact"] = composition_available_in_artifact
    orbital_character["composition_in_response"] = composition_in_response
    if composition_available_in_artifact and response_limited and not composition_in_response:
        orbital_character["response_limit_note"] = (
            "Per-MO composition exists in the saved facts artifact but was not included "
            "in this capped response."
        )
        orbital_character["narrowing_recommendation"] = (
            "Repeat with one job_block_id and narrower orbital_indices or atom_indices."
        )
        note = (
            " Per-MO composition exists in the saved facts artifact but was omitted "
            "from this capped response; narrow job_block_id, orbital_indices, or atom_indices."
        )
        if note.strip() not in str(response.get("summary") or ""):
            response["summary"] = str(response.get("summary") or "").rstrip() + note
    else:
        orbital_character.pop("response_limit_note", None)
        orbital_character.pop("narrowing_recommendation", None)


def _facts_have_orbital_composition(facts: dict[str, Any]) -> bool:
    compositions = facts.get("orbital_compositions")
    if not isinstance(compositions, dict):
        return False
    return any(
        isinstance(rows, list) and bool(rows)
        for rows in (compositions.get("channels") or {}).values()
    )


def _prompt_blocks_include_orbital_composition(blocks: list[dict[str, Any]]) -> bool:
    for block in blocks:
        facts = block.get("facts") or {}
        active_orbitals = facts.get("active_orbitals")
        if isinstance(active_orbitals, dict):
            for row in active_orbitals.get("rows") or []:
                if isinstance(row, dict) and row.get("channels"):
                    return True
        compositions = facts.get("orbital_compositions")
        if isinstance(compositions, dict):
            for channel in (compositions.get("channels") or {}).values():
                if isinstance(channel, dict) and channel.get("selected"):
                    return True
        selected_atoms = facts.get("top_mos_for_selected_atoms")
        if isinstance(selected_atoms, dict):
            for channel in (selected_atoms.get("channels") or {}).values():
                if not isinstance(channel, dict):
                    continue
                if channel.get("occupied_by_selected_character") or channel.get("low_energy_virtual"):
                    return True
    return False


def _truncate_nested_prompt_lists(
    value: Any,
    limit: int,
    *,
    path: tuple[str, ...] = (),
) -> Any:
    if isinstance(value, list):
        # Active-space rows are already capped at 24 and are the compact,
        # authoritative identity summary. Hiding their tail invites callers
        # to infer the unseen orbitals from the first few rows.
        keep_complete_active_range = path[-2:] == ("active_orbitals", "rows")
        selected = value if keep_complete_active_range else value[:limit]
        return [
            _truncate_nested_prompt_lists(item, limit, path=path)
            for item in selected
        ]
    if not isinstance(value, dict):
        return value
    compact: dict[str, Any] = {}
    for key, item in value.items():
        if isinstance(item, list):
            child_path = (*path, key)
            keep_complete_active_range = child_path[-2:] == (
                "active_orbitals",
                "rows",
            )
            selected = item if keep_complete_active_range else item[:limit]
            compact[key] = [
                _truncate_nested_prompt_lists(child, limit, path=child_path)
                for child in selected
            ]
            if len(item) > limit and not keep_complete_active_range:
                compact.setdefault(f"{key}_truncated", True)
                compact.setdefault(f"{key}_total_count", len(item))
        else:
            compact[key] = _truncate_nested_prompt_lists(
                item,
                limit,
                path=(*path, key),
            )
    return compact


def _minimal_electronic_structure_prompt_blocks(
    blocks: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    table_fields = (
        "active_orbitals",
        "natural_occupations",
        "orbital_compositions",
        "top_mos_for_selected_atoms",
        "orbital_representations",
        "casscf",
        "nevpt2",
        "ailft",
    )
    minimal: list[dict[str, Any]] = []
    for block in blocks:
        source_facts = block.get("facts") or {}
        facts = {
            key: deepcopy(source_facts[key])
            for key in (
                "final_single_point_energy_hartree",
                "spin_contamination",
                "casscf_active_space",
                "multireference_tables",
                "orbital_composition_available",
            )
            if key in source_facts
        }
        available_fields = list(source_facts.get("available_fields") or [])
        if available_fields:
            facts["available_fields"] = available_fields[:12]
            if len(available_fields) > 12:
                facts["available_fields_truncated"] = True
                facts["available_fields_total_count"] = len(available_fields)
        omitted_tables = [key for key in table_fields if key in source_facts]
        if omitted_tables:
            facts["tables_in_artifact_omitted_from_response"] = omitted_tables
        minimal.append(
            {
                "job_block_id": block.get("job_block_id"),
                "orca_job_number": block.get("orca_job_number"),
                "facts": facts,
            }
        )
    return minimal


def _serialized_chars(value: Any) -> int:
    # OpenClaw renders structured MCP results as indented JSON before adding
    # them to the model context. Budget the representation the model receives,
    # including indentation on nested orbital/configuration tables.
    return len(json.dumps(value, ensure_ascii=False, indent=2, default=str))


def _requested_nonnegative_indices(values: list[int] | None, field: str) -> list[int] | None:
    if values is None:
        return None
    if len(values) > 24:
        raise ValueError(f"{field} accepts at most 24 indices.")
    selected: list[int] = []
    for value in values:
        number = int(value)
        if number < 0:
            raise ValueError(f"{field} must contain non-negative integers.")
        if number not in selected:
            selected.append(number)
    return selected


def _requested_ao_labels(values: list[str] | None) -> list[str] | None:
    if values is None:
        return None
    if len(values) > 8:
        raise ValueError("ao_labels accepts at most 8 labels.")
    selected: list[str] = []
    for value in values:
        label = "".join(str(value or "").casefold().split())
        if not label or len(label) > 16:
            raise ValueError("ao_labels must contain non-empty labels of at most 16 characters.")
        if label not in selected:
            selected.append(label)
    return selected


def _read_json_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path.name}.")
    return value


def _electronic_structure_record_candidates(
    root: Path,
    *,
    record_id: str | None,
    job_id: str | None,
) -> list[dict[str, Any]]:
    parsed_root = root / "parsed" / "orca_outputs"
    paths = sorted(parsed_root.glob("*/output_record.json"))
    records = [_read_json_object(path) for path in paths if path.is_file()]
    records = [record for record in records if record.get("record_id")]
    if record_id:
        records = [record for record in records if str(record.get("record_id")) == str(record_id)]
    if job_id:
        records = [record for record in records if str(record.get("source_job_id") or "") == str(job_id)]
    return [
        record
        for record in records
        if str(record.get("output_role_hint") or "") in {"", "orca_program_output"}
    ]


def _electronic_structure_source_files(root: Path, record: dict[str, Any]) -> dict[str, Any]:
    submission_id = str(record.get("source_submission_id") or "")
    job_id = str(record.get("source_job_id") or "")
    if not submission_id or not job_id:
        return {}
    downloaded = root / "remote" / "submissions" / submission_id / "jobs" / job_id / "downloaded"
    if not downloaded.is_dir():
        return {}
    payload: dict[str, Any] = {}
    property_files = sorted(downloaded.glob("*.property.txt"))
    if property_files:
        payload["property_relpaths"] = [path.relative_to(root).as_posix() for path in property_files]
    gbw_files = sorted(downloaded.glob("*.gbw"))
    if gbw_files:
        payload["retained_gbw_relpaths"] = [path.relative_to(root).as_posix() for path in gbw_files]
    retained_orbital_files = sorted(
        path
        for path in downloaded.iterdir()
        if path.is_file() and path.suffix.casefold() in {".uno", ".unso", ".qro"}
    )
    if retained_orbital_files:
        payload["retained_orbital_file_relpaths"] = [
            path.relative_to(root).as_posix() for path in retained_orbital_files
        ]
    return payload


def _source_job_termination(root: Path, record: dict[str, Any]) -> dict[str, Any]:
    """Expose authoritative job facts and bounded parser diagnostics separately."""

    submission_id = str(record.get("source_submission_id") or "")
    job_id = str(record.get("source_job_id") or "")
    receipt: dict[str, Any] = {}
    receipt_read_error = ""
    if submission_id and job_id:
        receipt_path = (
            root
            / "remote"
            / "submissions"
            / submission_id
            / "jobs"
            / job_id
            / "execution_receipt.json"
        )
        if receipt_path.is_file():
            try:
                receipt = _read_json_object(receipt_path)
            except (OSError, json.JSONDecodeError, ValueError) as exc:
                receipt_read_error = f"{type(exc).__name__}: {exc}"[:300]

    termination = record.get("termination") if isinstance(record.get("termination"), dict) else {}
    payload: dict[str, Any] = {"source": "execution_receipt" if receipt else "parsed_output_record"}
    reported_exit_code = receipt.get(
        "exit_code",
        termination.get("reported_exit_code", record.get("exit_code")),
    )
    if reported_exit_code is not None:
        payload["reported_exit_code"] = reported_exit_code
    if "normal_termination_marker_present" in termination or "orca_terminated_normally" in record:
        payload["normal_termination_marker_present"] = bool(
            termination.get("normal_termination_marker_present", record.get("orca_terminated_normally"))
        )
    if "error_termination_marker_present" in termination or "orca_error_termination" in record:
        payload["error_termination_marker_present"] = bool(
            termination.get("error_termination_marker_present", record.get("orca_error_termination"))
        )
    if receipt_read_error:
        payload["receipt_read_error"] = receipt_read_error
    if receipt:
        for key in ("job_state", "execution_state"):
            if receipt.get(key) not in (None, ""):
                payload[key] = receipt[key]
        if "orca_terminated_normally" in receipt:
            payload["receipt_orca_terminated_normally"] = bool(receipt["orca_terminated_normally"])
    diagnostics = [
        dict(item)
        for item in record.get("diagnostics") or []
        if isinstance(item, dict)
    ][:4]
    if diagnostics:
        payload["diagnostics"] = diagnostics
    failure_excerpts = [
        dict(item)
        for item in record.get("failure_excerpts") or []
        if isinstance(item, dict)
    ][:2]
    if failure_excerpts:
        payload["failure_excerpts"] = failure_excerpts
    return payload


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def retrieve_orca_output_evidence_tool(
    run_id: str,
    queries: list[str],
    source_run_ids: list[str] | None = None,
    record_ids: list[str] | None = None,
    view: str = "groups",
    section_title: str | None = None,
    include_text: bool = False,
    offset: int = 0,
    limit: int = 6,
) -> dict:
    """Search indexed sections through a hierarchy: groups, then occurrences.

    Raw text is intentionally delegated to
    ``read_orca_output_section`` after an exact occurrence has been selected.
    """

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    if include_text:
        return result(
            "missing_input",
            "retrieve_orca_output_evidence is a catalog tool. Select one occurrence and call read_orca_output_section for complete raw text.",
            run_id=run_id,
        )

    mode = str(view or "groups").strip().lower()
    if mode not in {"groups", "occurrences"}:
        return result("missing_input", "view must be groups or occurrences.", run_id=run_id)

    clean_queries = [" ".join(str(item or "").split())[:500] for item in (queries or [])]
    clean_queries = [item for item in clean_queries if item]
    if not clean_queries:
        return result("missing_input", "queries must contain at least one non-empty search phrase.", run_id=run_id)
    if len(clean_queries) > 8:
        return result("missing_input", "At most 8 evidence queries are accepted per call.", run_id=run_id)

    selected_offset = max(0, int(offset or 0))
    selected_limit = max(1, min(int(limit or 6), 50))

    sources = [str(item or "").strip() for item in (source_run_ids or [run_id])]
    sources = list(dict.fromkeys(item for item in sources if item))
    requested_records = {str(item or "").strip() for item in (record_ids or []) if str(item or "").strip()} or None
    contexts: list[tuple[str, Path, list[dict[str, Any]]]] = []
    for source_id in sources:
        if source_id != run_id:
            return result(
                "missing_input",
                "source_run_ids may contain only the current session-bound run_id.",
                run_id=run_id,
            )
        root = artifact_root(source_id, create=False)
        indexes = load_section_indexes(
            root,
            record_ids=requested_records,
        )
        if indexes:
            contexts.append((source_id, root, indexes))

    if not contexts:
        return result(
            "missing",
            "No parsed ORCA section index is available for the selected record(s).",
            run_id=run_id,
            queries=clean_queries,
            source_run_ids=sources,
        )

    global_targets = query_record_targets(
        [index for _, _, indexes in contexts for index in indexes],
        clean_queries,
    )
    occurrences: list[dict[str, Any]] = []
    semantic_used = False
    for source_id, root, indexes in contexts:
        records, diagnostics = retrieve_sections(
            root,
            indexes,
            clean_queries,
            sections_per_record=None,
            max_total_chars=None,
            include_text=False,
            targeted_record_ids_by_query=global_targets,
        )
        semantic_used = semantic_used or bool(diagnostics.get("semantic"))
        for row in records:
            for match in row.get("matches") or []:
                occurrences.append(
                    {
                        "source_run_id": source_id,
                        "record_id": row.get("record_id"),
                        "record_key": row.get("record_key"),
                        "source_submission_id": row.get("source_submission_id"),
                        "source_job_id": row.get("source_job_id"),
                        "section_id": match.get("section_id"),
                        "job_block_id": match.get("job_block_id"),
                        "title": match.get("title"),
                        "page_ids": match.get("page_ids") or [],
                        "score": match.get("score"),
                        "matched_title_queries": (
                            match.get("matched_title_queries") or match.get("queries") or []
                        ),
                    }
                )

    if section_title:
        wanted = " ".join(str(section_title).casefold().split())
        occurrences = [
            row
            for row in occurrences
            if " ".join(str(row.get("title") or "").casefold().split()) == wanted
        ]

    if not occurrences:
        return result(
            "missing",
            "The parsed section index is available, but no section title matched. Try an exact printed heading or use read_orca_output_pages for a raw-page audit.",
            run_id=run_id,
            queries=clean_queries,
            source_run_ids=sources,
            indexed_record_count=sum(len(indexes) for _, _, indexes in contexts),
        )

    groups = _group_section_occurrences(occurrences)
    packet_name = packet_id(sources, clean_queries, requested_records or ())
    relpath = f"retrieval_packets/{packet_name}.json"
    packet = {
        "version": 3,
        "queries": clean_queries,
        "semantic_title_matching": semantic_used,
        "groups": groups,
        "occurrences": occurrences,
    }
    write_registered_artifact_json(
        run_id,
        kind="orca_evidence_packet",
        relpath=relpath,
        data=packet,
        name=f"{packet_name}.json",
    )
    append_event(
        run_id,
        {
            "tool": "retrieve_orca_output_evidence",
            "status": "completed",
            "source_run_ids": sources,
            "query_count": len(clean_queries),
            "group_count": len(groups),
            "occurrence_count": len(occurrences),
            "semantic_title_matching": semantic_used,
            "packet_relpath": relpath,
        },
    )

    payload: dict[str, Any] = {
        "packet_relpath": relpath,
        "queries": clean_queries,
        "source_run_ids": sources,
        "semantic_title_matching": semantic_used,
        "group_count": len(groups),
        "occurrence_count": len(occurrences),
        "offset": selected_offset,
        "limit": selected_limit,
    }
    if mode == "groups":
        rows = groups
        prompt_rows = []
        for row in rows[selected_offset : selected_offset + selected_limit]:
            compact = dict(row)
            compact.pop("source_run_count", None)
            representative = dict(compact.get("representative") or {})
            representative.pop("source_run_id", None)
            if not representative.get("record_key"):
                representative.pop("record_key", None)
            compact["representative"] = representative
            prompt_rows.append(compact)
        payload["groups"] = prompt_rows
        summary = "Returned one page of grouped section candidates without raw text."
    else:
        rows = occurrences
        prompt_rows = []
        for row in rows[selected_offset : selected_offset + selected_limit]:
            compact = dict(row)
            compact.pop("source_run_id", None)
            if not compact.get("record_key"):
                compact.pop("record_key", None)
            prompt_rows.append(compact)
        payload["occurrences"] = prompt_rows
        summary = "Returned one page of matching section occurrences without raw text."

    next_offset = selected_offset + len(rows[selected_offset : selected_offset + selected_limit])
    if next_offset < len(rows):
        payload["next_offset"] = next_offset

    return result(
        "completed",
        summary,
        run_id=run_id,
        **payload,
    )


def _group_section_occurrences(occurrences: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, dict[str, Any]] = {}
    for item in occurrences:
        title = " ".join(str(item.get("title") or "").split())
        key = title.casefold()
        row = grouped.setdefault(
            key,
            {
                "title": title,
                "occurrence_count": 0,
                "record_ids": set(),
                "source_run_ids": set(),
                "matched_title_queries": set(),
                "best_score": None,
                "representative": None,
            },
        )
        row["occurrence_count"] += 1
        row["record_ids"].add(str(item.get("record_id") or ""))
        row["source_run_ids"].add(str(item.get("source_run_id") or ""))
        row["matched_title_queries"].update(
            str(query) for query in (item.get("matched_title_queries") or [])
        )
        score = item.get("score")
        if row["best_score"] is None or (isinstance(score, (int, float)) and score > row["best_score"]):
            row["best_score"] = score
            row["representative"] = {
                "source_run_id": item.get("source_run_id"),
                "record_id": item.get("record_id"),
                "record_key": item.get("record_key"),
                "source_job_id": item.get("source_job_id"),
                "section_id": item.get("section_id"),
                "job_block_id": item.get("job_block_id"),
                "page_ids": item.get("page_ids") or [],
            }

    rows: list[dict[str, Any]] = []
    for item in grouped.values():
        rows.append(
            {
                "title": item["title"],
                "occurrence_count": item["occurrence_count"],
                "record_count": len(item["record_ids"]),
                "source_run_count": len(item["source_run_ids"]),
                "best_score": item["best_score"],
                "matched_title_queries": sorted(item["matched_title_queries"]),
                "representative": item["representative"],
            }
        )
    return sorted(rows, key=lambda row: (-float(row.get("best_score") or 0), str(row.get("title") or "")))

def read_orca_output_section_tool(
    run_id: str,
    source_run_id: str,
    record_id: str,
    section_id: str,
    offset: int | None = None,
    max_chars: int | None = None,
) -> dict:
    """Read one exact indexed section.

    The default returns the complete selected section.  Public tool callers
    apply a bounded default and can request subsequent slices with ``offset``.
    """

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    source_id = str(source_run_id or run_id).strip()
    selected_record_id = str(record_id or "").strip()
    selected_section_id = str(section_id or "").strip()
    if not selected_record_id or not selected_section_id:
        return result("missing_input", "record_id and section_id are required.", run_id=run_id)

    if source_id != run_id:
        return result(
            "missing_input",
            "source_run_id must be the current session-bound run_id.",
            run_id=run_id,
        )

    root = artifact_root(source_id, create=False)
    indexes = load_section_indexes(
        root,
        record_ids={selected_record_id},
    )
    if not indexes:
        return result("missing_input", "The requested parsed ORCA record is unavailable.", run_id=run_id)
    index = indexes[0]
    section = next(
        (
            item
            for item in (index.get("sections") or [])
            if isinstance(item, dict)
            and str(item.get("section_id") or "") == selected_section_id
        ),
        None,
    )
    if not isinstance(section, dict):
        return result(
            "missing_input",
            f"Unknown section_id {selected_section_id!r} for record {selected_record_id!r}.",
            run_id=run_id,
        )

    try:
        raw_relpath = safe_artifact_relpath(str(index.get("raw_output_relpath") or ""), default_dir="")
        raw_text = (root / raw_relpath).read_text(encoding="utf-8", errors="replace")
        start = max(0, int(section.get("start_char") or 0))
        end = max(start, int(section.get("end_char") or start))
        section_text = raw_text[start:end]
    except Exception as exc:
        return result(
            "failed",
            f"Could not read the indexed ORCA section: {type(exc).__name__}: {exc}",
            run_id=run_id,
        )

    explicit_slice = offset is not None or max_chars is not None
    if explicit_slice:
        selected_offset = max(0, min(int(offset or 0), len(section_text)))
        if max_chars is None:
            selected_text = section_text[selected_offset:]
        else:
            # Keep one model-facing read bounded even when a caller requests an
            # excessive slice.  `has_more` and `end_offset` make continuation
            # explicit without placing a full ORCA section in one tool result.
            selected_limit = max(0, min(int(max_chars), 12_000))
            selected_text = section_text[selected_offset : selected_offset + selected_limit]
        end_offset = selected_offset + len(selected_text)
    else:
        selected_offset = 0
        selected_text = section_text
        end_offset = len(section_text)

    payload: dict[str, Any] = {
        "source_run_id": source_id,
        "record_id": selected_record_id,
        "section_id": selected_section_id,
        "job_block_id": section.get("job_block_id"),
        "title": section.get("title"),
        "page_ids": list(section.get("page_ids") or []),
        "text": selected_text,
        "complete_section": not explicit_slice or (selected_offset == 0 and end_offset >= len(section_text)),
    }
    if explicit_slice:
        payload["offset"] = selected_offset
        payload["end_offset"] = end_offset
        payload["section_length"] = len(section_text)
        payload["has_more"] = end_offset < len(section_text)

    append_event(
        run_id,
        {
            "tool": "read_orca_output_section",
            "status": "completed",
            "source_run_id": source_id,
            "record_id": selected_record_id,
            "section_id": selected_section_id,
            "returned_chars": len(selected_text),
            "complete_section": payload["complete_section"],
        },
    )
    return result(
        "completed",
        "Read the complete exact ORCA section." if payload["complete_section"] else "Read the explicitly requested section slice.",
        run_id=run_id,
        section=payload,
    )

def read_orca_output_pages_tool(
    run_id: str,
    record_id: str | None = None,
    job_id: str | None = None,
    page_id: str | None = None,
    catalog_offset: int = 0,
    source_run_id: str | None = None,
    catalog_query: str | None = None,
) -> dict:
    """List an ordered page catalog or open one exact raw-text page."""

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    source_id = str(source_run_id or run_id).strip()
    if source_id != run_id:
        return result(
            "missing_input",
            "source_run_id must be the current session-bound run_id.",
            run_id=run_id,
        )
    root = artifact_root(source_id, create=False)
    indexes = _load_page_indexes(root, record_id=record_id)
    if not indexes:
        return result(
            "missing_input",
            "No parsed ORCA output exists yet. Use the complete planning view returned by create_orca_run for contracts and inputs; use this tool only after remote result parsing.",
            run_id=run_id,
            **({"source_run_id": source_id} if source_id != run_id else {}),
        )

    requested_job_id = str(job_id or "").strip()
    if requested_job_id:
        indexes = [item for item in indexes if str(item.get("job_id") or "") == requested_job_id]
        if not indexes:
            return result(
                "missing_input",
                f"No parsed ORCA output record belongs to job_id: {requested_job_id}",
                run_id=run_id,
                **({"source_run_id": source_id} if source_id != run_id else {}),
            )

    if record_id is None and len(indexes) > 1:
        return result(
            "missing_input",
            "More than one matching ORCA output record is available. Choose one record_id.",
            run_id=run_id,
            **({"source_run_id": source_id} if source_id != run_id else {}),
            records=[
                {
                    "record_id": item["record_id"],
                    "record_key": item.get("record_key"),
                    "submission_id": item.get("submission_id"),
                    "job_id": item.get("job_id"),
                    "page_count": len(item.get("pages") or []),
                }
                for item in indexes
            ],
        )

    index = indexes[0]
    selected_record_id = str(index["record_id"])
    pages = index.get("pages") if isinstance(index.get("pages"), list) else []
    record_context = {
        key: index.get(key)
        for key in ("last_page_id", "failure_evidence_page_ids")
        if index.get(key) not in (None, "", [])
    }
    if isinstance(index.get("termination"), dict):
        record_context["source_termination"] = index["termination"]
    config = load_paged_text_config()

    requested_page_id = str(page_id or "").strip()
    if not requested_page_id:
        query = " ".join(str(catalog_query or "").split())[:200]
        candidates = [item for item in pages if isinstance(item, dict)]
        if query:
            candidates = [item for item in candidates if _page_matches_query(item, query)]
        offset = _bounded_int(catalog_offset, 0, 0, 2_000_000_000)
        page_size = config.catalog_page_size
        catalog = [_compact_page_item(item) for item in candidates[offset : offset + page_size]]
        data: dict[str, Any] = {
            "record_id": selected_record_id,
            "record_key": index.get("record_key"),
            **({"source_run_id": source_id} if source_id != run_id else {}),
            "page_count": len(pages),
            "catalog_offset": offset,
            "catalog": catalog,
            **record_context,
        }
        if query:
            data["catalog_query"] = query
            data["matched_page_count"] = len(candidates)
        next_offset = offset + len(catalog)
        if next_offset < len(candidates):
            data["next_catalog_offset"] = next_offset
        append_event(
            run_id,
            {
                "tool": "read_orca_output_pages",
                "status": "catalog",
                "record_id": selected_record_id,
                "source_run_id": source_id if source_id != run_id else "",
                "catalog_offset": offset,
                "catalog_query": query,
                "returned": len(catalog),
            },
        )
        return result(
            "completed",
            "Listed matching ORCA output pages. Open one page_id; use next_catalog_offset when more matches remain.",
            run_id=run_id,
            **data,
        )

    position = _find_page_position(pages, requested_page_id)
    if position is None:
        return result(
            "missing_input",
            f"Unknown page_id: {requested_page_id}",
            run_id=run_id,
            record_id=selected_record_id,
            **({"source_run_id": source_id} if source_id != run_id else {}),
            catalog=[_compact_page_item(item) for item in pages[: config.catalog_page_size] if isinstance(item, dict)],
        )

    item = pages[position]
    relpath = safe_artifact_relpath(str(item.get("path") or ""), default_dir="")
    page_path = root / relpath
    try:
        with page_path.open("r", encoding="utf-8", errors="replace", newline="") as handle:
            text = handle.read()
    except Exception as exc:
        return result(
            "failed",
            f"Could not read ORCA output page {requested_page_id}: {type(exc).__name__}: {exc}",
            run_id=run_id,
            record_id=selected_record_id,
            page_id=requested_page_id,
            **({"source_run_id": source_id} if source_id != run_id else {}),
        )

    page: dict[str, Any] = {
        "page_id": item.get("page_id"),
        "label": item.get("label"),
        "text": text,
    }
    if int(item.get("part_count") or 1) > 1:
        page["part"] = item.get("part")
        page["part_count"] = item.get("part_count")
    landmarks = item.get("landmarks")
    if isinstance(landmarks, list) and landmarks:
        page["landmarks"] = landmarks
    if int(item.get("landmark_count") or 0) > len(landmarks or []):
        page["more_landmarks"] = True
    failure_markers = item.get("failure_markers")
    if isinstance(failure_markers, list) and failure_markers:
        page["failure_markers"] = failure_markers
    if position > 0:
        page["previous_page_id"] = pages[position - 1].get("page_id")
    if position + 1 < len(pages):
        page["next_page_id"] = pages[position + 1].get("page_id")

    append_event(
        run_id,
        {
            "tool": "read_orca_output_pages",
            "status": "completed",
            "record_id": selected_record_id,
            "source_run_id": source_id if source_id != run_id else "",
            "page_id": item.get("page_id"),
            "page_number": position + 1,
            "page_count": len(pages),
        },
    )
    return result(
        "completed",
        f"Read ORCA output page {item.get('page_id')} ({position + 1}/{len(pages)}) as exact ordered raw text.",
        run_id=run_id,
        record_id=selected_record_id,
        **({"source_run_id": source_id} if source_id != run_id else {}),
        **record_context,
        page=page,
    )


def _page_matches_query(item: dict[str, Any], query: str) -> bool:
    needle = " ".join(str(query or "").casefold().split())
    tokens = [token for token in needle.split() if token]
    catalog_text = " ".join(
        [
            str(item.get("label") or ""),
            *[str(value) for value in (item.get("landmarks") or [])],
            *[str(value) for value in (item.get("search_landmarks") or [])],
            *[str(value) for value in (item.get("failure_markers") or [])],
        ]
    ).casefold()
    return needle in catalog_text or bool(tokens and all(token in catalog_text for token in tokens))


def _load_page_indexes(
    root: Path,
    record_id: str | None = None,
    allowed_submission_ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    base = root / "parsed" / "orca_outputs"
    if not base.exists():
        return []
    paths: Iterable[Path]
    if record_id:
        paths = [base / record_id / "page_index.json"]
    else:
        paths = sorted(base.glob("*/page_index.json"), key=lambda path: path.stat().st_mtime, reverse=True)
    indexes: list[dict[str, Any]] = []
    for index_path in paths:
        if not index_path.exists():
            continue
        try:
            data = json.loads(index_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        pages = data.get("pages")
        if not isinstance(pages, list):
            continue
        submission_id = str(data.get("source_submission_id") or "")
        if allowed_submission_ids is not None and submission_id not in allowed_submission_ids:
            continue
        try:
            record = _read_json_object(index_path.parent / "output_record.json")
        except (OSError, json.JSONDecodeError, ValueError):
            record = {}
        indexes.append(
            {
                "record_id": index_path.parent.name,
                "submission_id": data.get("source_submission_id"),
                "job_id": data.get("source_job_id"),
                "record_key": data.get("record_key"),
                "last_page_id": data.get("last_page_id") or record.get("last_page_id"),
                "failure_evidence_page_ids": (
                    data.get("failure_evidence_page_ids")
                    or record.get("failure_evidence_page_ids")
                ),
                "termination": record.get("termination"),
                "pages": pages,
            }
        )
    return indexes


def _compact_page_item(item: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {
        "page_id": item.get("page_id"),
        "label": item.get("label"),
    }
    if int(item.get("part_count") or 1) > 1:
        out["part"] = item.get("part")
        out["part_count"] = item.get("part_count")
    landmarks = item.get("landmarks")
    if isinstance(landmarks, list) and landmarks:
        out["landmarks"] = landmarks
    if int(item.get("landmark_count") or 0) > len(landmarks or []):
        out["more_landmarks"] = True
    failure_markers = item.get("failure_markers")
    if isinstance(failure_markers, list) and failure_markers:
        out["failure_markers"] = failure_markers
    return out


def _find_page_position(pages: list[Any], page_id: str) -> int | None:
    normalized = page_id.strip().upper()
    for position, item in enumerate(pages):
        if not isinstance(item, dict):
            continue
        if str(item.get("page_id") or "").strip().upper() == normalized:
            return position
    return None


def _bounded_int(value: Any, default: int, minimum: int, maximum: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        number = default
    return max(minimum, min(number, maximum))
