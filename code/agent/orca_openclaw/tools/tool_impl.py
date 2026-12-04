"""Small Python-callable wrappers around the OpenClaw MCP tool implementations.

These wrappers are for local smoke tests and development scripts only. OpenClaw sees
and calls the tools registered in ``orca_openclaw.tools.server``.
"""

from __future__ import annotations

from typing import Optional, Sequence

from orca_openclaw.tools.evidence_tools import retrieve_orca_evidence_notes_tool
from orca_openclaw.tools.geometry_tools import add_xyz_geometry_to_run_tool, ensure_xyz_geometry_tool, import_xyz_geometry_file_to_run_tool, search_local_geometry_files_tool
from orca_openclaw.tools.molecular_tools import molecular_prepare_geometries_tool, molecular_edit_geometries_tool
from orca_openclaw.tools.input_tools import write_orca_input_artifact_tool
from orca_openclaw.tools.literature_tools import (
    ingest_literature_papers_tool_sync,
    list_literature_libraries_tool,
    query_literature_guidance_tool_sync,
)
from orca_openclaw.tools.wikipedia_tools import query_wikipedia_background_tool
from orca_openclaw.tools.parse_tools import (
    inspect_orca_electronic_structure_tool,
    read_orca_output_pages_tool,
    retrieve_orca_output_evidence_tool,
)
from orca_openclaw.tools.run_tools import create_orca_run_tool, inspect_orca_run_tool
from orca_openclaw.tools.task_tools import load_orca_benchmark_brief_tool


def orca_create_run(qa_id: Optional[str] = None, molecule: Optional[str] = None, user_goal: Optional[str] = None) -> dict:
    return create_orca_run_tool(qa_id=qa_id, molecule=molecule, user_goal=user_goal)


def orca_inspect_run(
    run_id: str,
    limit: int = 10,
    artifact_kind: Optional[str] = None,
) -> dict:
    return inspect_orca_run_tool(
        run_id=run_id,
        limit=limit,
        artifact_kind=artifact_kind,
    )


def orca_load_benchmark_brief(run_id: str, qa_id: Optional[str] = None, molecule: Optional[str] = None) -> dict:
    return load_orca_benchmark_brief_tool(qa_id=qa_id, molecule=molecule, run_id=run_id)





def orca_retrieve_notes(query: str, molecule: Optional[str] = None, qa_id: Optional[str] = None, run_id: Optional[str] = None) -> dict:
    return retrieve_orca_evidence_notes_tool(query=query, molecule=molecule, qa_id=qa_id, run_id=run_id)


def orca_query_literature_guidance(run_id: str, question: Optional[str] = None, library: Optional[str] = None, literature_query_id: Optional[str] = None) -> dict:
    return query_literature_guidance_tool_sync(question=question, run_id=run_id, library=library, literature_query_id=literature_query_id)


def orca_query_wikipedia_background(
    run_id: str,
    topics: list[str],
    language: str = "en",
) -> dict:
    return query_wikipedia_background_tool(run_id=run_id, topics=topics, language=language)




def orca_list_literature_libraries() -> dict:
    return list_literature_libraries_tool()


def orca_ingest_literature_papers(
    run_id: str,
    search_queries: Sequence[str] | str,
    library: Optional[str] = None,
    target_papers: int = 10,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    venue: Optional[str] = None,
) -> dict:
    return ingest_literature_papers_tool_sync(
        search_queries=search_queries,
        run_id=run_id,
        library=library,
        target_papers=target_papers,
        year_from=year_from,
        year_to=year_to,
        venue=venue,
    )

def orca_search_geometry(query: Optional[str] = None, limit: int = 20) -> dict:
    return search_local_geometry_files_tool(query=query, limit=limit)


def orca_ensure_xyz_geometry(run_id: str, query: str, search_terms: Optional[list[str]] = None, molecule: Optional[str] = None, smiles: Optional[str] = None, cid: Optional[str] = None, inchikey: Optional[str] = None, allow_online: bool = True, import_to_run: bool = True, overwrite: bool = False, provider: str = "auto") -> dict:
    return ensure_xyz_geometry_tool(query=query, search_terms=search_terms, run_id=run_id, molecule=molecule, smiles=smiles, cid=cid, inchikey=inchikey, allow_online=allow_online, import_to_run=import_to_run, overwrite=overwrite, provider=provider)


def orca_molecular_prepare_geometries(run_id: str, candidates: list[dict]) -> dict:
    return molecular_prepare_geometries_tool(candidates=candidates, run_id=run_id)


def orca_molecular_edit_geometries(run_id: str, parent: dict, edits: list[dict]) -> dict:
    return molecular_edit_geometries_tool(parent=parent, edits=edits, run_id=run_id)


def orca_add_xyz(run_id: str, molecule: str, xyz_text: str) -> dict:
    return add_xyz_geometry_to_run_tool(run_id=run_id, molecule=molecule, xyz_text=xyz_text)


def orca_import_xyz(run_id: str, molecule: str, source_relpath: str) -> dict:
    return import_xyz_geometry_file_to_run_tool(run_id=run_id, molecule=molecule, source_relpath=source_relpath)


def orca_write_input(run_id: str, input_text: str, molecule: Optional[str] = None, relpath: Optional[str] = None, overwrite: bool = False) -> dict:
    return write_orca_input_artifact_tool(input_text=input_text, run_id=run_id, molecule=molecule, relpath=relpath, overwrite=overwrite)



def orca_retrieve_output_evidence(
    run_id: str,
    queries: list[str],
    source_run_ids: Optional[list[str]] = None,
    record_ids: Optional[list[str]] = None,
    view: str = "groups",
    section_title: Optional[str] = None,
) -> dict:
    return retrieve_orca_output_evidence_tool(
        run_id=run_id,
        queries=queries,
        source_run_ids=source_run_ids,
        record_ids=record_ids,
        view=view,
        section_title=section_title,
    )


def orca_inspect_electronic_structure(
    run_id: str,
    record_id: Optional[str] = None,
    job_id: Optional[str] = None,
    job_block_id: Optional[str] = None,
    atom_indices: Optional[list[int]] = None,
    orbital_indices: Optional[list[int]] = None,
    ao_labels: Optional[list[str]] = None,
    top_mos: int = 8,
    frontier_window: int = 2,
) -> dict:
    return inspect_orca_electronic_structure_tool(
        run_id=run_id,
        record_id=record_id,
        job_id=job_id,
        job_block_id=job_block_id,
        atom_indices=atom_indices,
        orbital_indices=orbital_indices,
        ao_labels=ao_labels,
        top_mos=top_mos,
        frontier_window=frontier_window,
    )


def orca_read_pages(
    run_id: str,
    record_id: Optional[str] = None,
    job_id: Optional[str] = None,
    page_id: Optional[str] = None,
    catalog_offset: int = 0,
    source_run_id: Optional[str] = None,
    catalog_query: Optional[str] = None,
) -> dict:
    return read_orca_output_pages_tool(
        run_id=run_id,
        record_id=record_id,
        job_id=job_id,
        page_id=page_id,
        catalog_offset=catalog_offset,
        source_run_id=source_run_id,
        catalog_query=catalog_query,
    )
