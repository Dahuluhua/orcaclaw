from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.run_store import append_event, artifact_root, record_artifact, run_exists, safe_slug
from orca_openclaw.core.tool_result import artifact, result
from orca_openclaw.results.result_resolver import resolve_orca_result_artifacts
from orca_openclaw.tools.input_tools import write_orca_input_artifact_tool
from orca_openclaw.visualization.avogadro import inspect_avogadro, open_file_in_avogadro
from orca_openclaw.visualization.avogadro_rpc import render_file_to_png
from orca_openclaw.visualization.image_export import export_structure_png
from orca_openclaw.visualization.cube_render import render_cube_standardized, resolve_profile
from orca_openclaw.visualization.orca_cubes import (
    build_plots_block,
    classify_cube_name,
    inject_plots_block,
    molecular_electron_metadata,
    normalize_plot_requests,
)


def inspect_avogadro_status_tool(executable: Optional[str] = None) -> dict:
    status = inspect_avogadro(executable)
    if not status.available:
        return result(
            "missing",
            "Avogadro 2 executable was not found.",
            avogadro=status.to_dict(),
        )
    if not status.display_available:
        return result(
            "blocked",
            "Avogadro 2 is installed but no GUI display is available to the MCP process.",
            avogadro=status.to_dict(),
        )
    return result(
        "completed",
        "Avogadro 2 executable and GUI display are available.",
        avogadro=status.to_dict(),
    )


def resolve_orca_result_artifacts_tool(
    run_id: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
) -> dict:
    payload = resolve_orca_result_artifacts(
        run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
    )
    status = str(payload.pop("status", "observed"))
    summary = str(payload.pop("summary", "Resolved ORCA result artifacts."))
    payload.pop("run_id", None)
    if run_exists(run_id):
        append_event(
            run_id,
            {
                "tool": "resolve_orca_result_artifacts",
                "status": status,
                "input_relpath": input_relpath or "",
                "job_id": job_id or "",
                "molecule": molecule or "",
                "intent": intent,
            },
        )
    refs = []
    selected = payload.get("result") if isinstance(payload.get("result"), dict) else {}
    geometry_relpath = str(selected.get("primary_geometry_relpath") or "")
    output_relpath = str(selected.get("primary_output_relpath") or "")
    if geometry_relpath:
        refs.append(artifact("orca_result_geometry", geometry_relpath, Path(geometry_relpath).name))
    if output_relpath:
        refs.append(artifact("orca_output", output_relpath, Path(output_relpath).name))
    return result(status, summary, run_id=run_id, artifacts=refs, **payload)


def _resolve_run_artifact_path(run_id: str, source_relpath: str) -> tuple[Optional[Path], str]:
    if not run_exists(run_id):
        return None, "No local run workspace exists for the requested run_id."
    raw = str(source_relpath or "").strip().replace("\\", "/")
    if not raw:
        return None, "source_relpath is required."
    candidate = Path(raw)
    if candidate.is_absolute() or any(part in {"", ".", ".."} for part in candidate.parts):
        return None, "source_relpath must be a safe path relative to the run artifact root."
    root = artifact_root(run_id, create=False).resolve()
    path = (root / candidate).resolve()
    try:
        path.relative_to(root)
    except Exception:
        return None, "source_relpath escapes the run artifact root."
    return path, ""



def _infer_run_id_from_source_path(source_path: Path) -> Optional[str]:
    """Infer an existing run only when the source is actually inside its artifacts tree."""

    path = source_path.expanduser().resolve()
    for parent in [path.parent, *path.parents]:
        if not parent.name.startswith("openclaw_orca_"):
            continue
        if not run_exists(parent.name):
            continue
        try:
            path.relative_to(artifact_root(parent.name, create=False).resolve())
        except Exception:
            continue
        return parent.name
    return None


def _normalize_visual_label(
    value: Any,
    fallback: str,
    *,
    strip_structure_suffixes: bool = False,
) -> str:
    """Normalize user/model image names before deterministic suffixes are added.

    Model calls sometimes pass an already suffixed filename such as
    ``caffeine_optimized.png`` or even a previous output filename. Without
    normalization the tool produced names like
    ``caffeine_optimized.png_optimized_structure.png``.
    """

    text = str(value or "").strip().replace("\\", "/")
    if text:
        text = Path(text).name
        image_suffixes = {".png", ".jpg", ".jpeg", ".webp", ".svg", ".json"}
        while Path(text).suffix.casefold() in image_suffixes:
            text = Path(text).stem

    if strip_structure_suffixes and text:
        suffixes = (
            "_optimized_structure_avogadro",
            "_optimized_structure",
            "_optimized",
            "_structure_avogadro",
            "_structure",
            "_avogadro",
        )
        changed = True
        while changed and text:
            changed = False
            lower = text.casefold()
            for suffix in suffixes:
                if lower.endswith(suffix):
                    text = text[: -len(suffix)].rstrip("_.- ")
                    changed = True
                    break

    return safe_slug(text, fallback)


def _resolve_structure_source(
    *,
    source_path: Optional[str] = None,
    run_id: Optional[str] = None,
    source_relpath: Optional[str] = None,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
) -> tuple[Optional[Path], Optional[str], str, dict, Optional[dict]]:
    """Resolve one exact XYZ source without guessing from run-level last-written fields.

    Returns ``(path, effective_run_id, source_relpath, resolved_meta, error_result)``.
    """

    resolved_meta: dict = {}
    relpath_for_artifact = ""
    effective_run_id = str(run_id or "").strip() or None

    if source_path:
        path = Path(source_path).expanduser().resolve()
        if effective_run_id is None:
            effective_run_id = _infer_run_id_from_source_path(path)
        if effective_run_id and run_exists(effective_run_id):
            root = artifact_root(effective_run_id, create=False).resolve()
            try:
                relpath_for_artifact = path.relative_to(root).as_posix()
            except Exception:
                # Explicit source paths are allowed, but persistent run images
                # still require an existing run workspace for their destination.
                relpath_for_artifact = ""
        return path, effective_run_id, relpath_for_artifact, resolved_meta, None

    if source_relpath:
        if not effective_run_id:
            return None, None, "", {}, result("missing_input", "run_id is required with source_relpath.")
        path, reason = _resolve_run_artifact_path(effective_run_id, source_relpath)
        if path is None:
            return None, effective_run_id, "", {}, result("blocked", reason, run_id=effective_run_id)
        return path, effective_run_id, str(source_relpath).replace("\\", "/"), resolved_meta, None

    if not effective_run_id:
        return None, None, "", {}, result(
            "missing_input",
            "Provide source_path, or provide run_id with a result selector (input_relpath, job_id, or molecule).",
        )

    payload = resolve_orca_result_artifacts(
        effective_run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
    )
    if str(payload.get("status") or "") != "completed":
        status = str(payload.get("status") or "missing")
        summary = str(payload.get("summary") or "Could not resolve an accepted ORCA result.")
        data = dict(payload)
        data.pop("status", None)
        data.pop("summary", None)
        data.pop("run_id", None)
        return None, effective_run_id, "", {}, result(status, summary, run_id=effective_run_id, **data)

    selected = payload.get("result") if isinstance(payload.get("result"), dict) else {}
    relpath_for_artifact = str(selected.get("primary_geometry_relpath") or "")
    if not relpath_for_artifact:
        return None, effective_run_id, "", {}, result(
            "missing",
            "The accepted ORCA result has no resolved geometry artifact.",
            run_id=effective_run_id,
        )
    path, reason = _resolve_run_artifact_path(effective_run_id, relpath_for_artifact)
    if path is None:
        return None, effective_run_id, "", {}, result("blocked", reason, run_id=effective_run_id)

    resolved_meta = {
        "submission_id": selected.get("submission_id"),
        "job_id": selected.get("job_id"),
        "input_relpath": selected.get("input_relpath"),
        "record_id": selected.get("record_id"),
        "primary_output_relpath": selected.get("primary_output_relpath"),
        "primary_geometry_relpath": selected.get("primary_geometry_relpath"),
        "attempt_count": payload.get("attempt_count"),
        "superseded_attempts": payload.get("superseded_attempts"),
    }
    resolved_meta = {k: v for k, v in resolved_meta.items() if v not in (None, "", [])}
    return path, effective_run_id, relpath_for_artifact, resolved_meta, None


def save_structure_image_tool(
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
    """Save one validated structure as a persistent PNG under run artifacts/images.

    The tool never picks the newest XYZ globally.  Run-driven calls use the
    retry-aware ORCA result resolver; direct source paths are honored exactly.
    """

    path, effective_run_id, source_rel, resolved_meta, error_result = _resolve_structure_source(
        source_path=source_path,
        run_id=run_id,
        source_relpath=source_relpath,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
    )
    if error_result is not None:
        return error_result
    assert path is not None

    if path.suffix.casefold() != ".xyz":
        return result(
            "missing_input",
            "Persistent structure PNG export currently requires an explicit/resolved XYZ geometry.",
            run_id=effective_run_id if effective_run_id and run_exists(effective_run_id) else None,
            source_path=str(path),
        )
    if not path.is_file() or path.stat().st_size <= 0:
        return result(
            "missing",
            "The selected XYZ geometry does not exist or is empty.",
            run_id=effective_run_id if effective_run_id and run_exists(effective_run_id) else None,
            source_path=str(path),
        )

    if not effective_run_id or not run_exists(effective_run_id):
        return result(
            "missing_input",
            "Saving a persistent structure image requires a source inside an existing ORCA run, or an explicit run_id.",
            source_path=str(path),
        )

    root = artifact_root(effective_run_id, create=True).resolve()
    if source_path and not source_rel:
        # A user may explicitly provide an external XYZ together with run_id,
        # but the destination still belongs to that run.  Record the absolute
        # source only in compact metadata, not as a run artifact reference.
        source_rel_for_meta = ""
    else:
        source_rel_for_meta = source_rel

    label = str(image_name or molecule or "").strip()
    if not label:
        selected_input = str(resolved_meta.get("input_relpath") or input_relpath or "").strip()
        if selected_input:
            label = Path(selected_input).stem
    if not label:
        label = str(resolved_meta.get("job_id") or job_id or path.stem or "structure")
    label = _normalize_visual_label(label, "structure", strip_structure_suffixes=True)

    # An explicitly supplied XYZ is evidence only of the provided geometry;
    # the resolver's default intent does not prove that it was optimized.
    geometry_intent = str(intent or "result_geometry") if resolved_meta else "provided_geometry"
    structure_suffix = "optimized_structure" if geometry_intent == "optimized_geometry" else "structure"
    image_relpath = f"images/{label}_{structure_suffix}.png"
    manifest_relpath = f"images/{label}_{structure_suffix}.json"
    image_path = (root / image_relpath).resolve()

    render_meta = {
        "run_id": effective_run_id,
        "intent": geometry_intent,
        "source_relpath": source_rel_for_meta or None,
        "submission_id": resolved_meta.get("submission_id"),
        "job_id": resolved_meta.get("job_id") or job_id,
        "input_relpath": resolved_meta.get("input_relpath") or input_relpath,
        "record_id": resolved_meta.get("record_id"),
    }
    try:
        rendered = export_structure_png(
            path,
            image_path,
            rotation=rotation,
            dpi=int(dpi),
            metadata=render_meta,
        )
    except Exception as exc:
        return result(
            "failed",
            f"Failed to render structure PNG: {exc}",
            run_id=effective_run_id,
            source_relpath=source_rel_for_meta or None,
        )

    renderer_name = str(rendered.get("renderer") or "ASE/matplotlib headless fallback")

    # export_structure_png writes the JSON next to the image; normalize its
    # filename to our deterministic run-relative manifest path.
    generated_manifest = Path(str(rendered.get("manifest_path") or ""))
    target_manifest = (root / manifest_relpath).resolve()
    if generated_manifest.is_file() and generated_manifest != target_manifest:
        target_manifest.parent.mkdir(parents=True, exist_ok=True)
        generated_manifest.replace(target_manifest)

    source_ref_kind = "orca_result_geometry" if resolved_meta else "xyz_geometry"
    refs = []
    if source_rel_for_meta:
        refs.append(artifact(source_ref_kind, source_rel_for_meta, Path(source_rel_for_meta).name))
    refs.extend(
        [
            artifact("molecular_visualization", image_relpath, Path(image_relpath).name),
            artifact("visualization_manifest", manifest_relpath, Path(manifest_relpath).name),
        ]
    )

    record_artifact(
        effective_run_id,
        kind="molecular_visualization",
        relpath=image_relpath,
        name=Path(image_relpath).name,
        metadata={
            "source_relpath": source_rel_for_meta,
            "job_id": str(resolved_meta.get("job_id") or job_id or ""),
            "input_relpath": str(resolved_meta.get("input_relpath") or input_relpath or ""),
            "renderer": renderer_name,
            "intent": geometry_intent,
        },
    )
    record_artifact(
        effective_run_id,
        kind="visualization_manifest",
        relpath=manifest_relpath,
        name=Path(manifest_relpath).name,
        metadata={"image_relpath": image_relpath},
    )
    append_event(
        effective_run_id,
        {
            "tool": "save_structure_image",
            "status": "completed",
            "source_relpath": source_rel_for_meta,
            "image_relpath": image_relpath,
            "job_id": str(resolved_meta.get("job_id") or job_id or ""),
            "intent": geometry_intent,
        },
    )

    return result(
        "completed",
        f"Saved structure image under run artifacts: {image_relpath}",
        run_id=effective_run_id,
        artifacts=refs,
        image_relpath=image_relpath,
        manifest_relpath=manifest_relpath,
        source_relpath=source_rel_for_meta or None,
        resolved_result=resolved_meta or None,
        renderer=renderer_name,
        interactive_viewer="Avogadro 2",
        n_atoms=rendered.get("n_atoms"),
        dpi=rendered.get("dpi"),
        rotation=rendered.get("rotation"),
    )


def open_structure_in_avogadro_tool(
    source_path: Optional[str] = None,
    run_id: Optional[str] = None,
    source_relpath: Optional[str] = None,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
    executable: Optional[str] = None,
) -> dict:
    """Open one explicit or resolved molecular artifact in Avogadro 2.

    Direct absolute paths are accepted only when the user/tool caller supplies
    source_path explicitly.  Run-driven use resolves a run artifact path and
    never guesses from run_manifest.last_xyz_artifact.
    """

    resolved_meta: dict = {}
    path: Optional[Path] = None
    relpath_for_artifact = ""

    if source_path:
        path = Path(source_path).expanduser().resolve()
    elif source_relpath:
        if not run_id:
            return result("missing_input", "run_id is required with source_relpath.")
        path, reason = _resolve_run_artifact_path(run_id, source_relpath)
        if path is None:
            return result("blocked", reason, run_id=run_id)
        relpath_for_artifact = str(source_relpath).replace("\\", "/")
    else:
        if not run_id:
            return result(
                "missing_input",
                "Provide source_path, or provide run_id with a result selector (input_relpath, job_id, or molecule).",
            )
        payload = resolve_orca_result_artifacts(
            run_id,
            input_relpath=input_relpath,
            job_id=job_id,
            molecule=molecule,
            intent=intent,
        )
        if str(payload.get("status") or "") != "completed":
            status = str(payload.get("status") or "missing")
            summary = str(payload.get("summary") or "Could not resolve an accepted ORCA result.")
            data = dict(payload)
            data.pop("status", None)
            data.pop("summary", None)
            data.pop("run_id", None)
            return result(status, summary, run_id=run_id, **data)
        selected = payload.get("result") if isinstance(payload.get("result"), dict) else {}
        relpath_for_artifact = str(selected.get("primary_geometry_relpath") or "")
        if not relpath_for_artifact:
            return result("missing", "The accepted ORCA result has no resolved geometry artifact.", run_id=run_id)
        path, reason = _resolve_run_artifact_path(run_id, relpath_for_artifact)
        if path is None:
            return result("blocked", reason, run_id=run_id)
        resolved_meta = {
            "submission_id": selected.get("submission_id"),
            "job_id": selected.get("job_id"),
            "input_relpath": selected.get("input_relpath"),
            "record_id": selected.get("record_id"),
            "primary_output_relpath": selected.get("primary_output_relpath"),
            "primary_geometry_relpath": selected.get("primary_geometry_relpath"),
            "attempt_count": payload.get("attempt_count"),
            "superseded_attempts": payload.get("superseded_attempts"),
        }
        resolved_meta = {k: v for k, v in resolved_meta.items() if v not in (None, "", [])}

    assert path is not None
    launched = open_file_in_avogadro(path, executable=executable)
    tool_status = str(launched.pop("status", "observed"))
    tool_summary = str(launched.pop("summary", "Opened molecular artifact in Avogadro 2."))
    launched_source_path = str(launched.pop("source_path", "") or "")

    refs = []
    if run_id and relpath_for_artifact:
        refs.append(artifact("orca_result_geometry", relpath_for_artifact, Path(relpath_for_artifact).name))
        append_event(
            run_id,
            {
                "tool": "open_structure_in_avogadro",
                "status": tool_status,
                "source_relpath": relpath_for_artifact,
                "job_id": str(resolved_meta.get("job_id") or job_id or ""),
                "intent": intent,
            },
        )

    source_data = (
        {"source_relpath": relpath_for_artifact}
        if run_id and relpath_for_artifact
        else {"source_path": launched_source_path or str(path)}
    )
    return result(
        tool_status,
        tool_summary,
        run_id=run_id if run_id and run_exists(run_id) else None,
        artifacts=refs,
        resolved_result=resolved_meta or None,
        **source_data,
        **launched,
    )


def _write_image_sidecar(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def save_structure_image_avogadro_tool(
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
    """Save an accepted XYZ as a native Avogadro 2 PNG via JSON-RPC.

    The existing ASE/matplotlib renderer remains a deterministic headless
    fallback.  Calls that are explicitly testing Avogadro RPC should set
    ``fallback_to_headless=false``.
    """

    path, effective_run_id, source_rel, resolved_meta, error_result = _resolve_structure_source(
        source_path=source_path,
        run_id=run_id,
        source_relpath=source_relpath,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent=intent,
    )
    if error_result is not None:
        return error_result
    assert path is not None

    if path.suffix.casefold() != ".xyz":
        return result(
            "missing_input",
            "Native structure PNG export currently requires an explicit/resolved XYZ geometry.",
            run_id=effective_run_id if effective_run_id and run_exists(effective_run_id) else None,
            source_path=str(path),
        )
    if not effective_run_id or not run_exists(effective_run_id):
        return result(
            "missing_input",
            "Saving a persistent Avogadro image requires an existing ORCA run destination.",
            source_path=str(path),
        )

    root = artifact_root(effective_run_id, create=True).resolve()
    source_rel_for_meta = source_rel if source_rel else ""
    label = str(image_name or molecule or "").strip()
    if not label:
        selected_input = str(resolved_meta.get("input_relpath") or input_relpath or "").strip()
        if selected_input:
            label = Path(selected_input).stem
    if not label:
        label = str(resolved_meta.get("job_id") or job_id or path.stem or "structure")
    label = _normalize_visual_label(label, "structure", strip_structure_suffixes=True)

    # Keep explicit sources neutral even though the resolver-facing API keeps
    # its backwards-compatible optimized_geometry default.
    geometry_intent = str(intent or "result_geometry") if resolved_meta else "provided_geometry"
    structure_suffix = "optimized_structure" if geometry_intent == "optimized_geometry" else "structure"
    image_relpath = f"images/{label}_{structure_suffix}_avogadro.png"
    manifest_relpath = f"images/{label}_{structure_suffix}_avogadro.json"
    image_path = (root / image_relpath).resolve()

    rendered = render_file_to_png(
        path,
        image_path,
        executable=executable,
        scene_wait_seconds=float(scene_wait_seconds),
    )
    if str(rendered.get("status") or "") != "completed":
        if fallback_to_headless:
            fallback = save_structure_image_tool(
                source_path=str(path),
                run_id=effective_run_id,
                input_relpath=input_relpath,
                job_id=job_id,
                molecule=molecule,
                intent=intent,
                image_name=image_name,
            )
            fallback.setdefault("data", {})["avogadro_rpc_failure"] = {
                "summary": rendered.get("summary"),
                "source_path": str(path),
            }
            fallback["summary"] = (
                "Avogadro RPC export did not complete; saved the requested structure with the headless fallback renderer."
            )
            return fallback
        return result(
            str(rendered.get("status") or "failed"),
            str(rendered.get("summary") or "Avogadro RPC export failed."),
            run_id=effective_run_id,
            source_relpath=source_rel_for_meta or None,
            avogadro_rpc=rendered,
        )

    sidecar = {
        "run_id": effective_run_id,
        "source_path": str(path),
        "source_relpath": source_rel_for_meta or None,
        "image_relpath": image_relpath,
        "renderer": "Avogadro 2 JSON-RPC",
        "intent": geometry_intent,
        "submission_id": resolved_meta.get("submission_id"),
        "job_id": resolved_meta.get("job_id") or job_id,
        "input_relpath": resolved_meta.get("input_relpath") or input_relpath,
        "record_id": resolved_meta.get("record_id"),
    }
    sidecar = {k: v for k, v in sidecar.items() if v not in (None, "")}
    _write_image_sidecar((root / manifest_relpath).resolve(), sidecar)

    refs = []
    if source_rel_for_meta:
        refs.append(artifact("orca_result_geometry", source_rel_for_meta, Path(source_rel_for_meta).name))
    refs.extend(
        [
            artifact("molecular_visualization", image_relpath, Path(image_relpath).name),
            artifact("visualization_manifest", manifest_relpath, Path(manifest_relpath).name),
        ]
    )
    record_artifact(
        effective_run_id,
        kind="molecular_visualization",
        relpath=image_relpath,
        name=Path(image_relpath).name,
        metadata={
            "source_relpath": source_rel_for_meta,
            "job_id": str(resolved_meta.get("job_id") or job_id or ""),
            "input_relpath": str(resolved_meta.get("input_relpath") or input_relpath or ""),
            "renderer": "Avogadro 2 JSON-RPC",
            "intent": geometry_intent,
        },
    )
    record_artifact(
        effective_run_id,
        kind="visualization_manifest",
        relpath=manifest_relpath,
        name=Path(manifest_relpath).name,
        metadata={"image_relpath": image_relpath, "renderer": "Avogadro 2 JSON-RPC"},
    )
    append_event(
        effective_run_id,
        {
            "tool": "save_structure_image_avogadro",
            "status": "completed",
            "source_relpath": source_rel_for_meta,
            "image_relpath": image_relpath,
            "job_id": str(resolved_meta.get("job_id") or job_id or ""),
            "intent": geometry_intent,
        },
    )
    return result(
        "completed",
        f"Saved a native Avogadro 2 structure image under run artifacts: {image_relpath}",
        run_id=effective_run_id,
        artifacts=refs,
        image_relpath=image_relpath,
        manifest_relpath=manifest_relpath,
        source_relpath=source_rel_for_meta or None,
        resolved_result=resolved_meta or None,
        renderer="Avogadro 2 JSON-RPC",
        rpc=rendered,
    )


def _collect_tool_artifacts(payloads: list[dict], allowed_kinds: Optional[set[str]] = None) -> list:
    """Collect deduplicated artifact refs from nested tool results.

    Batch tools intentionally return a compact surface to the LLM.  Detailed
    provenance is already persisted in run_manifest.json and image sidecars, so
    large batches do not need to echo every source cube/manifest back into the
    conversation context.
    """

    refs = []
    seen: set[tuple[str, str]] = set()
    for payload in payloads:
        for row in payload.get("artifacts") or []:
            if not isinstance(row, dict):
                continue
            kind = str(row.get("kind") or "").strip()
            relpath = str(row.get("relpath") or "").strip()
            if allowed_kinds is not None and kind not in allowed_kinds:
                continue
            if not kind or not relpath or (kind, relpath) in seen:
                continue
            seen.add((kind, relpath))
            refs.append(artifact(kind, relpath, str(row.get("name") or "") or None))
    return refs


def save_structure_images_batch_tool(
    run_id: str,
    items: list[dict],
    renderer: str = "avogadro",
    fallback_to_headless: bool = True,
    scene_wait_seconds: float = 1.2,
) -> dict:
    """Render several accepted structures sequentially in one bounded MCP call.

    This avoids asking the model to emit 3--20 parallel GUI/tool calls. Each
    item keeps the same retry-aware selectors as the single-image tools.
    """

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    if not isinstance(items, list) or not items:
        return result("missing_input", "items must contain at least one structure selector.", run_id=run_id)
    if len(items) > 50:
        return result("missing_input", "Structure image batches are limited to 50 items per call.", run_id=run_id)

    mode = str(renderer or "avogadro").strip().casefold().replace("-", "_")
    if mode not in {"avogadro", "headless", "ase"}:
        return result("missing_input", "renderer must be 'avogadro' or 'headless'.", run_id=run_id)

    outputs: list[dict] = []
    full_results: list[dict] = []
    completed_count = 0
    failed_count = 0

    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict):
            outputs.append({"index": index, "status": "failed", "summary": "Batch item must be an object."})
            failed_count += 1
            continue

        common = {
            "run_id": run_id,
            "source_path": item.get("source_path"),
            "source_relpath": item.get("source_relpath"),
            "input_relpath": item.get("input_relpath"),
            "job_id": item.get("job_id"),
            "molecule": item.get("molecule"),
            "intent": str(item.get("intent") or "optimized_geometry"),
            "image_name": item.get("image_name") or item.get("molecule"),
        }
        if mode == "avogadro":
            payload = save_structure_image_avogadro_tool(
                **common,
                executable=item.get("executable"),
                scene_wait_seconds=float(item.get("scene_wait_seconds") or scene_wait_seconds),
                fallback_to_headless=bool(item.get("fallback_to_headless", fallback_to_headless)),
            )
        else:
            payload = save_structure_image_tool(
                **common,
                rotation=str(item.get("rotation") or "20x,25y,0z"),
                dpi=int(item.get("dpi") or 220),
            )

        full_results.append(payload)
        status = str(payload.get("status") or "failed")
        data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
        outputs.append(
            {
                "index": index,
                "molecule": item.get("molecule"),
                "job_id": item.get("job_id"),
                "status": status,
                "summary": payload.get("summary") if status != "completed" else None,
                "image_relpath": data.get("image_relpath"),
                "manifest_relpath": data.get("manifest_relpath"),
                "renderer": data.get("renderer"),
            }
        )
        if status == "completed":
            completed_count += 1
        else:
            failed_count += 1

    overall = "completed" if failed_count == 0 else ("failed" if completed_count == 0 else "observed")
    append_event(
        run_id,
        {
            "tool": "save_structure_images_batch",
            "status": overall,
            "item_count": len(items),
            "completed_count": completed_count,
            "failed_count": failed_count,
            "renderer": mode,
        },
    )
    return result(
        overall,
        f"Structure image batch finished: {completed_count}/{len(items)} completed.",
        run_id=run_id,
        artifacts=_collect_tool_artifacts(full_results, {"molecular_visualization"}),
        completed_count=completed_count,
        failed_count=failed_count,
        renderer=mode,
        items=outputs,
    )


def prepare_orca_cube_plots_tool(
    run_id: str,
    input_relpath: str,
    requests: Optional[list[str]] = None,
    grid: int = 60,
) -> dict:
    """Inject an ORCA 6.0 %plots Gaussian-cube block before remote submit.

    This tool is opt-in: it modifies only the explicitly selected run-local ORCA
    input and refuses to merge an already existing %plots block.
    """

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    path, reason = _resolve_run_artifact_path(run_id, input_relpath)
    if path is None:
        return result("blocked", reason, run_id=run_id)
    if path.suffix.casefold() != ".inp" or not path.is_file():
        return result("missing_input", "input_relpath must point to an existing run-local .inp artifact.", run_id=run_id)

    text = path.read_text(encoding="utf-8", errors="replace")
    try:
        metadata = molecular_electron_metadata(text, artifact_root(run_id, create=False).resolve())
        plan = build_plots_block(metadata=metadata, requests=requests, grid=grid, input_text=text)
        updated = inject_plots_block(text, str(plan["plots_block"]))
    except Exception as exc:
        return result("blocked", f"Could not prepare ORCA cube plots safely: {exc}", run_id=run_id)

    write_result = write_orca_input_artifact_tool(
        input_text=updated,
        run_id=run_id,
        relpath=input_relpath,
        overwrite=True,
    )
    if str(write_result.get("status") or "") != "completed":
        return write_result

    append_event(
        run_id,
        {
            "tool": "prepare_orca_cube_plots",
            "status": "completed",
            "input_relpath": input_relpath,
            "requests": normalize_plot_requests(requests),
            "grid": int(plan["grid"]),
            "generated_files": [row.get("filename") for row in plan.get("generated_files", [])],
            "unsupported": plan.get("unsupported", []),
        },
    )
    refs = [artifact("orca_input", input_relpath, Path(input_relpath).name)]
    return result(
        "completed",
        "Added an ORCA Gaussian-cube plot block to the selected input. ESP was left explicit as unsupported when requested on ORCA 6.0.0.",
        run_id=run_id,
        artifacts=refs,
        input_relpath=input_relpath,
        cube_plan={
            "generated_files": plan.get("generated_files", []),
            "requested": plan.get("requested", []),
            "unsupported": plan.get("unsupported", []),
            "notes": plan.get("notes", []),
            "grid": plan.get("grid"),
            "electron_metadata": metadata,
        },
    )


def resolve_orca_cube_artifacts_tool(
    run_id: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    cube_kind: Optional[str] = None,
) -> dict:
    """List downloaded cube files from the accepted operational ORCA job."""

    payload = resolve_orca_result_artifacts(
        run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        intent="output",
    )
    if str(payload.get("status") or "") != "completed":
        status = str(payload.get("status") or "missing")
        summary = str(payload.get("summary") or "Could not resolve an accepted ORCA output.")
        data = dict(payload)
        data.pop("status", None)
        data.pop("summary", None)
        data.pop("run_id", None)
        return result(status, summary, run_id=run_id, **data)

    selected = payload.get("result") if isinstance(payload.get("result"), dict) else {}
    sid = str(selected.get("submission_id") or "")
    jid = str(selected.get("job_id") or "")
    if not sid or not jid:
        return result("missing", "Accepted ORCA output did not identify a submission/job pair.", run_id=run_id)

    root = artifact_root(run_id, create=False).resolve()
    downloaded_dir = root / "remote" / "submissions" / sid / "jobs" / jid / "downloaded"
    rows: list[dict] = []
    for path in sorted(downloaded_dir.glob("*")):
        if not path.is_file() or path.suffix.casefold() not in {".cube", ".cub"}:
            continue
        kind = classify_cube_name(path.name)
        relpath = path.relative_to(root).as_posix()
        rows.append({"cube_kind": kind or "cube", "name": path.name, "relpath": relpath, "bytes": path.stat().st_size})

    wanted = str(cube_kind or "").strip().casefold().replace("-", "_")
    if wanted:
        rows = [row for row in rows if str(row.get("cube_kind") or "") == wanted]
    if not rows:
        return result(
            "missing",
            "The accepted ORCA job has no downloaded cube artifact matching the requested kind.",
            run_id=run_id,
            accepted_job={"submission_id": sid, "job_id": jid, "input_relpath": selected.get("input_relpath")},
            cube_kind=wanted or None,
        )

    refs = [artifact("orca_cube", row["relpath"], row["name"]) for row in rows]
    append_event(
        run_id,
        {
            "tool": "resolve_orca_cube_artifacts",
            "status": "completed",
            "submission_id": sid,
            "job_id": jid,
            "cube_kind": wanted,
            "cube_count": len(rows),
        },
    )
    return result(
        "completed",
        "Resolved downloaded cube artifacts from the accepted ORCA job.",
        run_id=run_id,
        artifacts=refs,
        accepted_job={
            "submission_id": sid,
            "job_id": jid,
            "input_relpath": selected.get("input_relpath"),
            "record_id": selected.get("record_id"),
        },
        cubes=rows,
        attempt_count=payload.get("attempt_count"),
        superseded_attempts=payload.get("superseded_attempts"),
    )



def save_cube_image_standardized_tool(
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
    """Render one accepted ORCA cube with fixed, auditable sign/isovalue conventions."""

    resolved = resolve_orca_cube_artifacts_tool(
        run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        cube_kind=cube_kind,
    )
    if str(resolved.get("status") or "") != "completed":
        return resolved
    data = resolved.get("data") if isinstance(resolved.get("data"), dict) else {}
    cubes = data.get("cubes") if isinstance(data.get("cubes"), list) else []
    if len(cubes) != 1:
        return result(
            "missing_input",
            "Cube selector is ambiguous; resolve a single cube_kind/input/job before standardized rendering.",
            run_id=run_id,
            matches=cubes,
        )

    cube = cubes[0]
    kind = str(cube.get("cube_kind") or cube_kind or "").strip().casefold().replace("-", "_")
    if kind == "esp":
        return result(
            "blocked",
            "ESP standardized rendering is reserved for the separate ORCA 6.0 orca_vpot adapter; no ESP image was fabricated.",
            run_id=run_id,
            cube=cube,
        )

    root = artifact_root(run_id, create=True).resolve()
    cube_path = (root / str(cube["relpath"])).resolve()
    accepted_job = data.get("accepted_job") if isinstance(data.get("accepted_job"), dict) else {}
    label = _normalize_visual_label(
        image_name
        or molecule
        or Path(str(accepted_job.get("input_relpath") or "")).stem
        or accepted_job.get("job_id")
        or "cube",
        "cube",
    )
    kind_slug = safe_slug(kind or "cube", "cube")
    image_relpath = f"images/{label}_{kind_slug}_standardized.png"
    manifest_relpath = f"images/{label}_{kind_slug}_standardized.json"
    image_path = (root / image_relpath).resolve()

    try:
        profile = resolve_profile(profile_name=profile_name)
        rendered = render_cube_standardized(
            cube_path,
            image_path,
            cube_kind=kind,
            profile_name=profile_name,
            isovalue=isovalue,
            dpi=dpi,
            metadata={
                "run_id": run_id,
                "source_cube_relpath": str(cube["relpath"]),
                "submission_id": accepted_job.get("submission_id"),
                "job_id": accepted_job.get("job_id"),
                "input_relpath": accepted_job.get("input_relpath"),
                "record_id": accepted_job.get("record_id"),
            },
        )
    except Exception as exc:
        return result(
            "failed",
            f"Standardized cube rendering failed: {exc}",
            run_id=run_id,
            cube=cube,
            profile_name=profile_name,
            requested_isovalue=isovalue,
        )

    generated_manifest = Path(str(rendered.get("manifest_path") or ""))
    target_manifest = (root / manifest_relpath).resolve()
    if generated_manifest.is_file() and generated_manifest != target_manifest:
        target_manifest.parent.mkdir(parents=True, exist_ok=True)
        generated_manifest.replace(target_manifest)

    metadata = {
        "source_relpath": str(cube["relpath"]),
        "cube_kind": kind,
        "job_id": str(accepted_job.get("job_id") or ""),
        "renderer": str(rendered.get("renderer") or "ORCACLAW deterministic cube renderer"),
        "profile_name": str(rendered.get("profile_name") or profile_name),
        "isovalue": rendered.get("isovalue"),
        "surfaces": rendered.get("surfaces"),
    }
    record_artifact(
        run_id,
        kind="molecular_visualization",
        relpath=image_relpath,
        name=Path(image_relpath).name,
        metadata=metadata,
    )
    record_artifact(
        run_id,
        kind="visualization_manifest",
        relpath=manifest_relpath,
        name=Path(manifest_relpath).name,
        metadata={
            "image_relpath": image_relpath,
            "source_relpath": str(cube["relpath"]),
            "profile_name": profile_name,
        },
    )
    append_event(
        run_id,
        {
            "tool": "save_cube_image_standardized",
            "status": "completed",
            "cube_kind": kind,
            "cube_relpath": str(cube["relpath"]),
            "image_relpath": image_relpath,
            "job_id": str(accepted_job.get("job_id") or ""),
            "profile_name": profile_name,
            "isovalue": rendered.get("isovalue"),
        },
    )
    return result(
        "completed",
        f"Saved a standardized cube visualization under run artifacts: {image_relpath}",
        run_id=run_id,
        artifacts=[
            artifact("orca_cube", str(cube["relpath"]), str(cube["name"])),
            artifact("molecular_visualization", image_relpath, Path(image_relpath).name),
            artifact("visualization_manifest", manifest_relpath, Path(manifest_relpath).name),
        ],
        cube=cube,
        accepted_job=accepted_job,
        image_relpath=image_relpath,
        manifest_relpath=manifest_relpath,
        renderer=rendered.get("renderer"),
        render_mode=rendered.get("render_mode"),
        profile_name=rendered.get("profile_name"),
        profile=profile,
        isovalue=rendered.get("isovalue"),
        surfaces=rendered.get("surfaces"),
        warnings=rendered.get("warnings"),
        cube_range={"min": rendered.get("cube_min"), "max": rendered.get("cube_max")},
    )

def save_cube_images_standardized_batch_tool(
    run_id: str,
    items: list[dict],
    profile_name: str = "benchmark_v1",
    dpi: Optional[int] = None,
) -> dict:
    """Render several accepted cubes sequentially with one standardized profile."""

    if not run_exists(run_id):
        return result("missing", "No local run workspace exists for the requested run_id.", run_id=run_id)
    if not isinstance(items, list) or not items:
        return result("missing_input", "items must contain at least one cube selector.", run_id=run_id)
    if len(items) > 80:
        return result("missing_input", "Standardized cube image batches are limited to 80 items per call.", run_id=run_id)

    outputs: list[dict] = []
    full_results: list[dict] = []
    completed_count = 0
    failed_count = 0
    for index, item in enumerate(items, start=1):
        if not isinstance(item, dict) or not str(item.get("cube_kind") or "").strip():
            outputs.append({"index": index, "status": "failed", "summary": "Each item requires cube_kind."})
            failed_count += 1
            continue
        payload = save_cube_image_standardized_tool(
            run_id=run_id,
            cube_kind=str(item.get("cube_kind")),
            input_relpath=item.get("input_relpath"),
            job_id=item.get("job_id"),
            molecule=item.get("molecule"),
            image_name=item.get("image_name") or item.get("molecule"),
            profile_name=str(item.get("profile_name") or profile_name),
            isovalue=item.get("isovalue"),
            dpi=int(item.get("dpi") or dpi) if (item.get("dpi") is not None or dpi is not None) else None,
        )
        full_results.append(payload)
        status = str(payload.get("status") or "failed")
        data = payload.get("data") if isinstance(payload.get("data"), dict) else {}
        outputs.append(
            {
                "index": index,
                "molecule": item.get("molecule"),
                "job_id": item.get("job_id"),
                "cube_kind": item.get("cube_kind"),
                "status": status,
                "summary": payload.get("summary") if status != "completed" else None,
                "image_relpath": data.get("image_relpath"),
                "manifest_relpath": data.get("manifest_relpath"),
            }
        )
        if status == "completed":
            completed_count += 1
        else:
            failed_count += 1

    overall = "completed" if failed_count == 0 else ("failed" if completed_count == 0 else "observed")
    append_event(
        run_id,
        {
            "tool": "save_cube_images_standardized_batch",
            "status": overall,
            "item_count": len(items),
            "completed_count": completed_count,
            "failed_count": failed_count,
            "profile_name": profile_name,
        },
    )
    return result(
        overall,
        f"Standardized cube image batch finished: {completed_count}/{len(items)} completed.",
        run_id=run_id,
        artifacts=_collect_tool_artifacts(full_results, {"molecular_visualization"}),
        completed_count=completed_count,
        failed_count=failed_count,
        profile_name=profile_name,
        items=outputs,
    )


def save_cube_image_avogadro_tool(
    run_id: str,
    cube_kind: str,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    image_name: Optional[str] = None,
    executable: Optional[str] = None,
    scene_wait_seconds: float = 5.0,
) -> dict:
    """Open one accepted job's cube in Avogadro and save its current surface view."""

    resolved = resolve_orca_cube_artifacts_tool(
        run_id,
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
        cube_kind=cube_kind,
    )
    if str(resolved.get("status") or "") != "completed":
        return resolved
    data = resolved.get("data") if isinstance(resolved.get("data"), dict) else {}
    cubes = data.get("cubes") if isinstance(data.get("cubes"), list) else []
    if len(cubes) != 1:
        return result(
            "missing_input",
            "Cube selector is ambiguous; resolve a single cube_kind/input/job before rendering.",
            run_id=run_id,
            matches=cubes,
        )

    cube = cubes[0]
    root = artifact_root(run_id, create=True).resolve()
    cube_path = (root / str(cube["relpath"])).resolve()
    accepted_job = data.get("accepted_job") if isinstance(data.get("accepted_job"), dict) else {}
    label = _normalize_visual_label(
        image_name or molecule or Path(str(accepted_job.get("input_relpath") or "")).stem or accepted_job.get("job_id") or "cube",
        "cube",
    )
    kind = safe_slug(str(cube.get("cube_kind") or cube_kind or "cube"), "cube")
    image_relpath = f"images/{label}_{kind}_avogadro.png"
    manifest_relpath = f"images/{label}_{kind}_avogadro.json"
    image_path = (root / image_relpath).resolve()

    rendered = render_file_to_png(
        cube_path,
        image_path,
        executable=executable,
        scene_wait_seconds=float(scene_wait_seconds),
    )
    if str(rendered.get("status") or "") != "completed":
        return result(
            str(rendered.get("status") or "failed"),
            str(rendered.get("summary") or "Avogadro cube rendering failed."),
            run_id=run_id,
            cube=cube,
            avogadro_rpc=rendered,
        )

    sidecar = {
        "run_id": run_id,
        "source_cube_relpath": cube["relpath"],
        "cube_kind": cube.get("cube_kind"),
        "image_relpath": image_relpath,
        "renderer": "Avogadro 2 JSON-RPC",
        "render_mode": "cube_default_surface",
        "accepted_job": accepted_job,
    }
    _write_image_sidecar((root / manifest_relpath).resolve(), sidecar)
    record_artifact(
        run_id,
        kind="molecular_visualization",
        relpath=image_relpath,
        name=Path(image_relpath).name,
        metadata={
            "source_relpath": str(cube["relpath"]),
            "cube_kind": str(cube.get("cube_kind") or "cube"),
            "job_id": str(accepted_job.get("job_id") or ""),
            "renderer": "Avogadro 2 JSON-RPC",
        },
    )
    record_artifact(
        run_id,
        kind="visualization_manifest",
        relpath=manifest_relpath,
        name=Path(manifest_relpath).name,
        metadata={"image_relpath": image_relpath, "source_relpath": str(cube["relpath"])},
    )
    append_event(
        run_id,
        {
            "tool": "save_cube_image_avogadro",
            "status": "completed",
            "cube_kind": str(cube.get("cube_kind") or "cube"),
            "cube_relpath": str(cube["relpath"]),
            "image_relpath": image_relpath,
            "job_id": str(accepted_job.get("job_id") or ""),
        },
    )
    return result(
        "completed",
        f"Saved an Avogadro cube visualization under run artifacts: {image_relpath}",
        run_id=run_id,
        artifacts=[
            artifact("orca_cube", str(cube["relpath"]), str(cube["name"])),
            artifact("molecular_visualization", image_relpath, Path(image_relpath).name),
            artifact("visualization_manifest", manifest_relpath, Path(manifest_relpath).name),
        ],
        cube=cube,
        accepted_job=accepted_job,
        image_relpath=image_relpath,
        manifest_relpath=manifest_relpath,
        renderer="Avogadro 2 JSON-RPC",
        render_mode="cube_default_surface",
        rpc=rendered,
    )
