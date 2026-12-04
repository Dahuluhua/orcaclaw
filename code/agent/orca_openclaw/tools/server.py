# orca_openclaw/tools/server.py
from __future__ import annotations

from typing import Annotated, Literal, Optional

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from mcp.server.fastmcp import FastMCP
from pathlib import Path
import os
import sys
import time
import json


class InputSidecar(TypedDict):
    relpath: Annotated[
        str,
        Field(description="Retained source artifact path relative to this run's artifact root."),
    ]
    filename: NotRequired[
        Annotated[
            str,
            Field(description="Destination basename referenced by the consumer ORCA input."),
        ]
    ]


InputSidecar.__pydantic_config__ = ConfigDict(extra="forbid")


class OutputExtractionField(TypedDict):
    name: Annotated[
        str,
        Field(description="Stable name for the extracted value."),
    ]
    pattern: Annotated[
        str,
        Field(
            description=(
                "Bounded regular expression with a named capture group called 'value' "
                "unless value_group is supplied. Matching is case-insensitive and multiline."
            )
        ),
    ]
    value_group: NotRequired[
        Annotated[str, Field(description="Named regex capture containing the value.")]
    ]
    value_type: NotRequired[Literal["number", "integer", "string", "boolean"]]
    match: NotRequired[Literal["first", "last", "minimum", "maximum"]]
    unit: NotRequired[str]
    section_id: NotRequired[
        Annotated[str, Field(description="Exact indexed section identifier, preferred when known.")]
    ]
    section_title: NotRequired[
        Annotated[
            str,
            Field(description="Exact normalized indexed title; ambiguous titles must use section_id."),
        ]
    ]
    job_block_id: NotRequired[str]


OutputExtractionField.__pydantic_config__ = ConfigDict(extra="forbid")

def _server_fingerprint() -> None:
    # Import-time code has no session/run context.  Only write when an operator
    # explicitly supplies a diagnostic path; never invent a global /tmp file.
    configured = str(os.getenv("ORCA_OPENCLAW_MCP_DEBUG_LOG") or "").strip()
    if not configured:
        return
    path = Path(configured).expanduser()
    payload = {
        "event": "server_imported",
        "ts": time.time(),
        "pid": os.getpid(),
        "cwd": os.getcwd(),
        "python": sys.executable,
        "server_file": __file__,
        "project_root": os.getcwd(),
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")
        f.flush()

_server_fingerprint()


mcp = FastMCP("orca-openclaw-remote-execution-service")


@mcp.tool()
def create_orca_run(
    qa_id: Optional[str] = None,
    molecule: Optional[str] = None,
    user_goal: Optional[str] = None,
) -> dict:
    """Create the one durable ORCA run for this Session. Call this alone, wait for its returned run_id, then use that exact identifier in run-scoped tools; never guess a placeholder."""
    from orca_openclaw.tools.run_tools import create_orca_run_tool

    return create_orca_run_tool(
        qa_id=qa_id,
        molecule=molecule,
        user_goal=user_goal,
    )


@mcp.tool()
def inspect_avogadro_status(executable: Optional[str] = None) -> dict:
    """Inspect local Avogadro 2 availability and WSL/GUI display readiness without opening a molecule."""
    from orca_openclaw.tools.visualization_tools import inspect_avogadro_status_tool

    return inspect_avogadro_status_tool(executable=executable)


@mcp.tool()
def resolve_orca_result_artifacts(
    run_id: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
) -> dict:
    """Resolve the accepted ORCA output/geometry for one logical task across failed or superseded retry jobs."""
    from orca_openclaw.tools.visualization_tools import resolve_orca_result_artifacts_tool

    return resolve_orca_result_artifacts_tool(
        run_id=run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
    )


@mcp.tool()
def save_structure_image(
    source_path: Optional[str] = None,
    run_id: Optional[str] = None,
    source_relpath: Optional[str] = None,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
    image_name: Optional[str] = None,
    rotation: str = "20x,25y,0z",
    dpi: int = 220,
) -> dict:
    """Save one explicit or retry-aware resolved XYZ as a PNG under outputs/runs/<run_id>/artifacts/images."""
    from orca_openclaw.tools.visualization_tools import save_structure_image_tool

    return save_structure_image_tool(
        source_path=source_path,
        run_id=run_id,
        source_relpath=source_relpath,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
        image_name=image_name,
        rotation=rotation,
        dpi=dpi,
    )


@mcp.tool()
def save_structure_image_avogadro(
    source_path: Optional[str] = None,
    run_id: Optional[str] = None,
    source_relpath: Optional[str] = None,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
    image_name: Optional[str] = None,
    executable: Optional[str] = None,
    scene_wait_seconds: float = 1.5,
    fallback_to_headless: bool = True,
) -> dict:
    """Save one accepted XYZ as a native Avogadro 2 PNG through JSON-RPC, with optional headless fallback."""
    from orca_openclaw.tools.visualization_tools import save_structure_image_avogadro_tool

    return save_structure_image_avogadro_tool(
        source_path=source_path,
        run_id=run_id,
        source_relpath=source_relpath,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
        image_name=image_name,
        executable=executable,
        scene_wait_seconds=scene_wait_seconds,
        fallback_to_headless=fallback_to_headless,
    )


@mcp.tool()
def save_structure_images_batch(
    run_id: str,
    items: list[dict],
    renderer: str = "avogadro",
    fallback_to_headless: bool = True,
    scene_wait_seconds: float = 1.2,
) -> dict:
    """Save 1-50 accepted structure images sequentially in one MCP call; prefer this for multi-molecule reports."""
    from orca_openclaw.tools.visualization_tools import save_structure_images_batch_tool

    return save_structure_images_batch_tool(
        run_id=run_id,
        items=items,
        renderer=renderer,
        fallback_to_headless=fallback_to_headless,
        scene_wait_seconds=scene_wait_seconds,
    )


@mcp.tool()
def prepare_orca_cube_plots(
    run_id: str,
    input_relpath: str,
    requests: Optional[list[str]] = None,
    grid: int = 60,
) -> dict:
    """Add a safe ORCA 6.0 %plots Gaussian-cube block to one run-local input before remote submission."""
    from orca_openclaw.tools.visualization_tools import prepare_orca_cube_plots_tool

    return prepare_orca_cube_plots_tool(
        run_id=run_id,
        input_relpath=input_relpath,
        requests=requests,
        grid=grid,
    )


@mcp.tool()
def resolve_orca_cube_artifacts(
    run_id: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    cube_kind: Optional[str] = None,
) -> dict:
    """Resolve downloaded Gaussian cube files from the accepted ORCA job, never from a failed/superseded retry."""
    from orca_openclaw.tools.visualization_tools import resolve_orca_cube_artifacts_tool

    return resolve_orca_cube_artifacts_tool(
        run_id=run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        cube_kind=cube_kind,
    )


@mcp.tool()
def save_cube_image_standardized(
    run_id: str,
    cube_kind: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    image_name: Optional[str] = None,
    profile_name: str = "benchmark_v1",
    isovalue: Optional[float] = None,
    dpi: Optional[int] = None,
) -> dict:
    """Render one accepted ORCA cube with fixed sign colors/isovalue and save an auditable PNG under artifacts/images."""
    from orca_openclaw.tools.visualization_tools import save_cube_image_standardized_tool

    return save_cube_image_standardized_tool(
        run_id=run_id,
        cube_kind=cube_kind,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        image_name=image_name,
        profile_name=profile_name,
        isovalue=isovalue,
        dpi=dpi,
    )


@mcp.tool()
def save_cube_images_standardized_batch(
    run_id: str,
    items: list[dict],
    profile_name: str = "benchmark_v1",
    dpi: Optional[int] = None,
) -> dict:
    """Render 1-80 accepted cube images sequentially with one standardized profile; prefer this for multi-system reports."""
    from orca_openclaw.tools.visualization_tools import save_cube_images_standardized_batch_tool

    return save_cube_images_standardized_batch_tool(
        run_id=run_id,
        items=items,
        profile_name=profile_name,
        dpi=dpi,
    )


@mcp.tool()
def save_cube_image_avogadro(
    run_id: str,
    cube_kind: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    image_name: Optional[str] = None,
    executable: Optional[str] = None,
    scene_wait_seconds: float = 5.0,
) -> dict:
    """Open one accepted job's Gaussian cube in Avogadro 2 and persist the rendered scene as PNG."""
    from orca_openclaw.tools.visualization_tools import save_cube_image_avogadro_tool

    return save_cube_image_avogadro_tool(
        run_id=run_id,
        cube_kind=cube_kind,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        image_name=image_name,
        executable=executable,
        scene_wait_seconds=scene_wait_seconds,
    )


@mcp.tool()
def open_structure_in_avogadro(
    source_path: Optional[str] = None,
    run_id: Optional[str] = None,
    source_relpath: Optional[str] = None,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
    executable: Optional[str] = None,
) -> dict:
    """Open one explicit file or one validated ORCA result geometry in local Avogadro 2. This is interactive visualization; use the dedicated image tools for persistent PNG export."""
    from orca_openclaw.tools.visualization_tools import open_structure_in_avogadro_tool

    return open_structure_in_avogadro_tool(
        source_path=source_path,
        run_id=run_id,
        source_relpath=source_relpath,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
        executable=executable,
    )


@mcp.tool()
def inspect_orca_run(run_id: str, limit: int = 10, artifact_kind: Optional[str] = None) -> dict:
    """List newest run evidence under one artifact_read_root; relpaths remain ORCA-tool inputs."""
    from orca_openclaw.tools.run_tools import inspect_orca_run_tool

    return inspect_orca_run_tool(run_id=run_id, limit=limit, artifact_kind=artifact_kind)


@mcp.tool()
def load_orca_benchmark_brief(run_id: str, qa_id: Optional[str] = None, molecule: Optional[str] = None, user_goal: Optional[str] = None) -> dict:
    """Load an optional benchmark brief. Ordinary ad-hoc ORCA requests do not need a qa_id or this tool."""
    from orca_openclaw.tools.task_tools import load_orca_benchmark_brief_tool

    return load_orca_benchmark_brief_tool(qa_id=qa_id, molecule=molecule, user_goal=user_goal, run_id=run_id)






@mcp.tool()
def inspect_orca_kg_status() -> dict:
    """Inspect ORCA manual KG connectivity and configured retrieval backend. This does not initialize indexes."""
    from orca_openclaw.tools.kg_tools import inspect_orca_kg_status_tool

    return inspect_orca_kg_status_tool()


@mcp.tool()
def query_orca_manual_kg(
    run_id: str,
    question: Optional[str] = None,
    kg_query_id: Optional[str] = None,
) -> dict:
    """Query ORCA syntax/version guidance.

    Use answer_read_path if the inline answer is truncated. Partial related
    fragments are leads, not proof of scientific applicability. A manual
    source edition is provenance, not a feature's minimum version; require
    explicit version evidence or verify uncertain behavior on the installed
    runtime before declaring a version incompatibility.
    """
    from orca_openclaw.tools.kg_tools import query_orca_manual_kg_tool

    return query_orca_manual_kg_tool(question=question, run_id=run_id, kg_query_id=kg_query_id)


@mcp.tool()
def query_wikipedia_background(
    run_id: str,
    topics: list[str],
    language: str = "en",
) -> dict:
    """Look up 1–3 focused chemistry concepts before relying on remembered terminology or qualitative relationships; use papers for methods/quantities and ORCA output for current results."""
    from orca_openclaw.tools.wikipedia_tools import query_wikipedia_background_tool

    return query_wikipedia_background_tool(
        run_id=run_id,
        topics=topics,
        language=language,
    )


@mcp.tool()
def list_literature_libraries() -> dict:
    """List available PaperQA literature library names. This does not expose filesystem paths."""
    from orca_openclaw.tools.literature_tools import list_literature_libraries_tool

    return list_literature_libraries_tool()


@mcp.tool()
async def query_literature_guidance(
    run_id: str,
    question: Optional[str] = None,
    library: Optional[str] = None,
    literature_query_id: Optional[str] = None,
) -> dict:
    """Query peer-reviewed evidence for one focused chemistry decision. Use early for method-sensitive work; if citations do not answer the decision, revise the query or ingest papers. This never downloads papers."""
    from orca_openclaw.tools.literature_tools import query_literature_guidance_tool

    return await query_literature_guidance_tool(
        question=question,
        run_id=run_id,
        library=library,
        literature_query_id=literature_query_id,
    )


@mcp.tool()
async def ingest_literature_papers(
    run_id: str,
    search_queries: Optional[list[str]] = None,
    library: Optional[str] = None,
    target_papers: int = 10,
    year_from: Optional[int] = None,
    year_to: Optional[int] = None,
    venue: Optional[str] = None,
    literature_ingest_id: Optional[str] = None,
) -> dict:
    """When the local library misses, review a broad metadata pool and acquire up to target_papers usable papers for PaperQA."""
    from orca_openclaw.tools.literature_tools import ingest_literature_papers_tool

    return await ingest_literature_papers_tool(
        search_queries=search_queries,
        run_id=run_id,
        library=library,
        target_papers=target_papers,
        year_from=year_from,
        year_to=year_to,
        venue=venue,
        literature_ingest_id=literature_ingest_id,
    )


@mcp.tool()
def list_local_geometries(limit: int = 100) -> dict:
    """List local XYZ geometries available for ORCA input artifact authoring."""
    from orca_openclaw.tools.geometry_tools import list_local_geometries_tool

    return list_local_geometries_tool(limit=limit)


@mcp.tool()
def search_local_geometry_files(query: Optional[str] = None, limit: int = 50, include_outputs: bool = False) -> dict:
    """Search curated project-local XYZ files by exact normalized molecule name. This does not use fuzzy substring matching."""
    from orca_openclaw.tools.geometry_tools import search_local_geometry_files_tool

    return search_local_geometry_files_tool(query=query, limit=limit, include_outputs=include_outputs)


@mcp.tool()
def ensure_xyz_geometry(
    run_id: str,
    query: str,
    search_terms: Optional[list[str]] = None,
    molecule: Optional[str] = None,
    smiles: Optional[str] = None,
    cid: Optional[str] = None,
    inchikey: Optional[str] = None,
    allow_online: bool = True,
    import_to_run: bool = True,
    overwrite: bool = False,
    provider: str = "auto",
) -> dict:
    """Resolve XYZ geometry. Pass SMILES/CID/InChIKey through structured fields; do not concatenate identifiers into query."""
    from orca_openclaw.tools.geometry_tools import ensure_xyz_geometry_tool

    return ensure_xyz_geometry_tool(
        query=query,
        search_terms=search_terms,
        run_id=run_id,
        molecule=molecule,
        smiles=smiles,
        cid=cid,
        inchikey=inchikey,
        allow_online=allow_online,
        import_to_run=import_to_run,
        overwrite=overwrite,
        provider=provider,
    )


@mcp.tool()
def molecular_prepare_geometries(
    run_id: str,
    candidates: list[dict],
) -> dict:
    """Prepare XYZ geometries from explicit candidate SMILES and store every generated geometry in the current run."""
    from orca_openclaw.tools.molecular_tools import molecular_prepare_geometries_tool

    return molecular_prepare_geometries_tool(candidates=candidates, run_id=run_id)


@mcp.tool()
def molecular_edit_geometries(
    run_id: str,
    parent: dict,
    edits: list[dict],
) -> dict:
    """Execute explicit atom-map edits and store every generated geometry in the current run."""
    from orca_openclaw.tools.molecular_tools import molecular_edit_geometries_tool

    return molecular_edit_geometries_tool(parent=parent, edits=edits, run_id=run_id)


@mcp.tool()
def add_xyz_geometry_to_run(run_id: str, molecule: str, xyz_text: str) -> dict:
    """Attach user-provided XYZ text; explicitly pass the created run_id and its molecule label."""
    from orca_openclaw.tools.geometry_tools import add_xyz_geometry_to_run_tool

    return add_xyz_geometry_to_run_tool(run_id=run_id, molecule=molecule, xyz_text=xyz_text)


@mcp.tool()
def import_xyz_geometry_file_to_run(run_id: str, molecule: str, source_relpath: str) -> dict:
    """Import a validated project-relative XYZ file from bounded local geometry roots into a run."""
    from orca_openclaw.tools.geometry_tools import import_xyz_geometry_file_to_run_tool

    return import_xyz_geometry_file_to_run_tool(run_id=run_id, molecule=molecule, source_relpath=source_relpath)


@mcp.tool()
def write_orca_input_artifact(
    run_id: str,
    input_text: str,
    molecule: Optional[str] = None,
    relpath: Optional[str] = None,
    overwrite: bool = False,
) -> dict:
    """Write ORCA input and report deterministic syntax-boundary and CASSCF orbital-handoff facts."""
    from orca_openclaw.tools.input_tools import write_orca_input_artifact_tool

    return write_orca_input_artifact_tool(
        input_text=input_text,
        run_id=run_id,
        molecule=molecule,
        relpath=relpath,
        overwrite=overwrite,
    )


@mcp.tool()
def inspect_remote_execution_status(profile: str = "default", config_path: Optional[str] = None) -> dict:
    """Inspect remote ORCA execution service configuration and local SSH session pool state."""
    from orca_openclaw.tools.remote_tools import inspect_remote_execution_status_tool

    return inspect_remote_execution_status_tool(profile=profile, config_path=config_path)


@mcp.tool()
def probe_remote_orca_resources(profile: str = "default", config_path: Optional[str] = None) -> dict:
    """Probe Slurm availability and the installed ORCA version. Capacity is a transient fit ceiling, not a suggested request; use the returned baseline and choose the smallest job-sufficient resources."""
    from orca_openclaw.tools.remote_tools import probe_remote_orca_resources_tool

    return probe_remote_orca_resources_tool(profile=profile, config_path=config_path)


@mcp.tool()
def submit_orca_remote_jobs(
    run_id: str,
    input_relpaths: list[str],
    mode: str = "single",
    profile: str = "default",
    wait_seconds: float = 0,
    config_path: Optional[str] = None,
    resources: Optional[dict] = None,
    slurm: Optional[dict] = None,
    array: Optional[dict] = None,
    pack: Optional[dict] = None,
    retain_output_files: Optional[list[str]] = None,
    input_sidecars: Optional[list[InputSidecar]] = None,
) -> dict:
    """Reserve ORCA jobs for detached upload and execution. Pass the smallest job-sufficient resources explicitly; availability reported by the probe is not a target. Normally resources needs only nprocs and per-process maxcore_mb: scheduler_cores defaults to nprocs. Omit mem_mb only when the probed scheduler default leaves headroom above nprocs*maxcore_mb; otherwise lower maxcore_mb or set a reasonable total-memory override with headroom. For single/array jobs mem_mb is total memory per job, not per process; pack mode treats it per member unless pack.total_mem_mb is set. Resources rewrite staged %pal/%maxcore directives. Retain producer files needed downstream, then map one into a consumer with input_sidecars=[{"relpath": artifact["relpath"], "filename": "seed.gbw"}]. filename is the basename referenced by the consumer input, not the producer artifact's name. Do not overwrite referenced artifacts after this call; write a new relpath and cancel/resubmit when revising a job."""
    from orca_openclaw.tools.remote_tools import submit_orca_remote_jobs_tool

    return submit_orca_remote_jobs_tool(
        run_id=run_id,
        input_relpaths=input_relpaths,
        mode=mode,
        profile=profile,
        wait_seconds=wait_seconds,
        config_path=config_path,
        resources=resources,
        slurm=slurm,
        array=array,
        pack=pack,
        retain_output_files=retain_output_files,
        input_sidecars=input_sidecars,
    )


@mcp.tool()
def inspect_orca_remote_submission(
    run_id: str,
    submission_id: Optional[str] = None,
    profile: str = "default",
    config_path: Optional[str] = None,
    job_offset: int = 0,
) -> dict:
    """Inspect one submission and return at most 20 compact job mappings. Use next_job_offset for larger array/pack submissions."""
    from orca_openclaw.tools.remote_tools import inspect_orca_remote_submission_tool

    return inspect_orca_remote_submission_tool(
        run_id=run_id,
        submission_id=submission_id,
        profile=profile,
        config_path=config_path,
        job_offset=job_offset,
    )


@mcp.tool()
def inspect_orca_remote_job(
    run_id: str,
    job_id: Optional[str] = None,
    profile: str = "default",
    config_path: Optional[str] = None,
) -> dict:
    """Inspect one immutable ORCA execution and its scheduler, execution, and transfer states."""
    from orca_openclaw.tools.remote_tools import inspect_orca_remote_job_tool

    return inspect_orca_remote_job_tool(run_id=run_id, job_id=job_id, profile=profile, config_path=config_path)


@mcp.tool()
def cancel_orca_remote_submission(run_id: str, submission_id: str, reason: str = "user requested cancellation", profile: str = "default", config_path: Optional[str] = None) -> dict:
    """Cancel a remote ORCA sbatch submission with scancel."""
    from orca_openclaw.tools.remote_tools import cancel_orca_remote_submission_tool

    return cancel_orca_remote_submission_tool(run_id=run_id, submission_id=submission_id, reason=reason, profile=profile, config_path=config_path)


@mcp.tool()
def list_orca_remote_jobs(run_id: str, profile: Optional[str] = None, state: Optional[str] = None, limit: int = 20) -> dict:
    """List durable ORCA remote jobs across sessions from the global registry."""
    from orca_openclaw.tools.remote_tools import list_orca_remote_jobs_tool

    return list_orca_remote_jobs_tool(run_id=run_id, profile=profile, state=state, limit=limit)


@mcp.tool()
def list_orca_remote_submissions(run_id: str, limit: int = 20) -> dict:
    """List durable remote sbatch submissions for one ORCA run."""
    from orca_openclaw.tools.remote_tools import list_orca_remote_submissions_tool

    return list_orca_remote_submissions_tool(run_id=run_id, limit=limit)



@mcp.tool()
def inspect_orca_workflow_state(run_id: str, offset: int = 0, limit: int = 8) -> dict:
    """Index existing run inputs, immutable attempts, parsed results, calculation signatures, and compact facts. Use after results accumulate and before dependent work or a multi-result conclusion; it exposes evidence but does not judge scientific sufficiency."""
    from orca_openclaw.tools.remote_tools import inspect_orca_workflow_state_tool

    return inspect_orca_workflow_state_tool(run_id=run_id, offset=offset, limit=limit)


@mcp.tool()
def inspect_orca_electronic_structure(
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
    """Extract bounded orbital/state facts and separately labelled spin-free or SOC-corrected absorption spectra. Strongest printed transitions are returned for navigation; state assignments still require method-specific orbital/state evidence."""
    from orca_openclaw.tools.parse_tools import inspect_orca_electronic_structure_tool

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


@mcp.tool()
def extract_orca_output_values(
    run_id: str,
    record_id: str,
    fields: list[OutputExtractionField],
) -> dict:
    """Extract up to 16 caller-defined values from one exact ORCA record with source spans. Use this for labelled output facts not covered by a structured parser; it does not infer scientific meaning."""
    from orca_openclaw.tools.parse_tools import extract_orca_output_values_tool

    return extract_orca_output_values_tool(
        run_id=run_id,
        record_id=record_id,
        fields=[dict(field) for field in fields],
    )



@mcp.tool()
def retrieve_orca_output_evidence(
    run_id: str,
    queries: list[str],
    source_run_ids: Optional[list[str]] = None,
    record_ids: Optional[list[str]] = None,
    view: str = "groups",
    section_title: Optional[str] = None,
    offset: int = 0,
    limit: int = 6,
) -> dict:
    """After parsing, search ORCA section headings (not arbitrary body text). Never use this for contracts, inputs, run metadata, or pre-submission planning."""
    from orca_openclaw.tools.parse_tools import retrieve_orca_output_evidence_tool

    return retrieve_orca_output_evidence_tool(
        run_id=run_id,
        queries=queries,
        source_run_ids=source_run_ids,
        record_ids=record_ids,
        view=view,
        section_title=section_title,
        offset=offset,
        limit=limit,
    )


@mcp.tool()
def read_orca_output_section(
    run_id: str,
    source_run_id: str,
    record_id: str,
    section_id: str,
    offset: int = 0,
    max_chars: int = 12000,
) -> dict:
    """After parsing, read one bounded slice of an exact ORCA output section selected from retrieve_orca_output_evidence."""
    from orca_openclaw.tools.parse_tools import read_orca_output_section_tool

    return read_orca_output_section_tool(
        run_id=run_id,
        source_run_id=source_run_id,
        record_id=record_id,
        section_id=section_id,
        offset=offset,
        max_chars=max_chars,
    )


@mcp.tool()
def read_orca_output_pages(
    run_id: str,
    record_id: Optional[str] = None,
    job_id: Optional[str] = None,
    page_id: Optional[str] = None,
    catalog_offset: int = 0,
    source_run_id: Optional[str] = None,
    catalog_query: Optional[str] = None,
) -> dict:
    """After parsing, list/open bounded raw ORCA pages. Catalog queries match labels/landmarks, including exact failure markers, not arbitrary body text."""
    from orca_openclaw.tools.parse_tools import read_orca_output_pages_tool

    return read_orca_output_pages_tool(
        run_id=run_id,
        record_id=record_id,
        job_id=job_id,
        page_id=page_id,
        catalog_offset=catalog_offset,
        source_run_id=source_run_id,
        catalog_query=catalog_query,
    )

if __name__ == "__main__":
    mcp.run()
