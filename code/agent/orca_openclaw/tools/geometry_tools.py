from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Optional

from orca_openclaw.core.geometry import (
    ensure_xyz_geometry,
    list_local_geometries,
    read_project_xyz,
    search_local_geometry_files,
    validate_xyz_text,
)
from orca_openclaw.core.run_store import append_event, run_exists, safe_slug, update_manifest, write_registered_artifact
from orca_openclaw.core.tool_result import artifact, result


def _canonical_xyz(xyz_text: str) -> tuple[str, str]:
    content = xyz_text.strip() + "\n"
    return content, hashlib.sha256(content.encode("utf-8")).hexdigest()


def _geometry_public(item: dict) -> dict:
    out = {
        "molecule": str(item.get("molecule") or ""),
        "relpath": str(item.get("relpath") or ""),
    }
    atom_count = int(item.get("atom_count") or 0)
    if atom_count:
        out["atom_count"] = atom_count
    return {k: v for k, v in out.items() if v not in ("", None)}


def list_local_geometries_tool(limit: int = 100) -> dict:
    geometries = [_geometry_public(x) for x in list_local_geometries(limit=limit)]
    return result(
        "completed",
        "Listed curated local XYZ geometries available for ORCA input artifact authoring.",
        geometries=geometries,
    )


def search_local_geometry_files_tool(query: Optional[str] = None, limit: int = 50, include_outputs: bool = False) -> dict:
    candidates = [_geometry_public(x) for x in search_local_geometry_files(query=query, limit=limit, include_outputs=include_outputs)]
    summary = "Found local XYZ geometry candidates." if candidates else "No matching XYZ geometries were found in curated local geometry roots."
    return result(
        "completed" if candidates else "missing",
        summary,
        geometries=candidates,
    )


def ensure_xyz_geometry_tool(
    query: str,
    search_terms: Optional[list[str]] = None,
    run_id: str = "",
    molecule: Optional[str] = None,
    smiles: Optional[str] = None,
    cid: Optional[str] = None,
    inchikey: Optional[str] = None,
    allow_online: bool = True,
    import_to_run: bool = True,
    overwrite: bool = False,
    provider: str = "auto",
) -> dict:
    if not run_id or not run_exists(run_id):
        return result("blocked", "A current initialized ORCA run is required before resolving or generating geometry. Call create_orca_run first.")
    if not import_to_run:
        return result("blocked", "Geometry generation must be imported into the current run; import_to_run=false is not allowed for session workflow operations.", run_id=run_id)
    resolved = ensure_xyz_geometry(
        query=query,
        search_terms=search_terms,
        allow_online=allow_online,
        overwrite=overwrite,
        provider=provider,
        molecule=molecule,
        smiles=smiles,
        cid=cid,
        inchikey=inchikey,
        cache_generated=False,
    )
    status = str(resolved.get("status") or "missing")
    if status != "completed":
        public_status = "blocked" if status == "unsupported" else status
        summary = "XYZ geometry could not be resolved from local cache or allowed online sources."
        return result(public_status, summary, run_id=run_id, reason=str(resolved.get("reason") or ""))

    geom = dict(resolved.get("geometry") or {})
    xyz_text = str(geom.pop("xyz_text", "") or "")
    artifacts = []
    if run_id and import_to_run:
        if not xyz_text:
            source_relpath = str(geom.get("relpath") or "")
            xyz_text, check = read_project_xyz(source_relpath)
            if not xyz_text:
                return result(
                    "missing_input",
                    "Resolved geometry exists locally but could not be read as valid XYZ for run import.",
                    run_id=run_id,
                    reason=str(check.get("reason") or ""),
                )
        label = molecule or str(geom.get("requested_molecule") or query or "molecule")
        resolved_label = str(geom.get("resolved_molecule") or geom.get("molecule") or label)
        match_mode = str(geom.get("match_mode") or "")
        if match_mode == "local_exact_name" and resolved_label and label and resolved_label.casefold() != label.casefold():
            return result(
                "blocked",
                "Resolved local geometry identity does not match the requested molecule; no XYZ artifact was imported.",
                run_id=run_id,
                requested_molecule=label,
                resolved_molecule=resolved_label,
                match_mode=match_mode,
            )
        safe = safe_slug(str(label).lower().replace(" ", "_"), "molecule")
        rel = f"inputs/{safe}.xyz"
        content, sha256 = _canonical_xyz(xyz_text)
        write_registered_artifact(run_id, kind="xyz_geometry", relpath=rel, content=content, metadata={
            "molecule": label,
            "resolved_molecule": resolved_label,
            "source": geom.get("source"),
            "match_mode": geom.get("match_mode"),
            "cid": geom.get("cid"),
            "formula": geom.get("formula"),
            "canonical_smiles": geom.get("canonical_smiles"),
            "inchikey": geom.get("inchikey"),
            "sha256": sha256,
        })
        append_event(run_id, {"tool": "ensure_xyz_geometry", "status": "completed", "artifact": rel})
        update_manifest(run_id, molecule=label, last_xyz_artifact=rel)
        artifacts = [artifact("xyz_geometry", rel)]
    else:
        geom = {k: v for k, v in geom.items() if k != "relpath" or v}

    public_geom = {}
    for key in ("requested_molecule", "resolved_molecule", "molecule", "xyz_filename", "atom_count", "source", "match_mode", "cid", "formula", "canonical_smiles", "inchikey", "forcefield_energy", "warnings"):
        value = geom.get(key)
        if value not in (None, "", 0):
            public_geom[key] = value
    if not artifacts and geom.get("relpath"):
        public_geom["relpath"] = geom.get("relpath")
    if artifacts:
        public_geom["xyz_filename"] = Path(rel).name
        public_geom["sha256"] = sha256

    summary = (
        f"Resolved XYZ geometry and imported it into the ORCA run. Use the bare filename {Path(rel).name} in * xyzfile."
        if artifacts
        else "Resolved XYZ geometry."
    )
    return result(
        "completed",
        summary,
        run_id=run_id,
        artifacts=artifacts,
        geometry=public_geom,
    )


def add_xyz_geometry_to_run_tool(run_id: str, molecule: str, xyz_text: str) -> dict:
    check = validate_xyz_text(xyz_text)
    if not check.get("valid"):
        append_event(run_id, {"tool": "add_xyz_geometry_to_run", "status": "missing_input", "reason": check.get("reason")})
        return result("missing_input", "The provided XYZ text is not a valid simple XYZ geometry.", run_id=run_id, reason=str(check.get("reason") or ""))
    safe = safe_slug(molecule.lower().replace(" ", "_"), "molecule")
    rel = f"inputs/{safe}.xyz"
    content, sha256 = _canonical_xyz(xyz_text)
    write_registered_artifact(run_id, kind="xyz_geometry", relpath=rel, content=content, metadata={"molecule": molecule, "sha256": sha256})
    append_event(run_id, {"tool": "add_xyz_geometry_to_run", "status": "completed", "artifact": rel})
    update_manifest(run_id, molecule=molecule, last_xyz_artifact=rel)
    return result(
        "completed",
        f"Added a validated XYZ geometry to the local ORCA evidence run. Use the bare filename {Path(rel).name} in * xyzfile.",
        run_id=run_id,
        artifacts=[artifact("xyz_geometry", rel)],
        xyz_filename=Path(rel).name,
        atom_count=int(check.get("atom_count", 0)),
        sha256=sha256,
    )


def import_xyz_geometry_file_to_run_tool(run_id: str, molecule: str, source_relpath: str) -> dict:
    xyz_text, check = read_project_xyz(source_relpath)
    if not xyz_text:
        append_event(run_id, {"tool": "import_xyz_geometry_file_to_run", "status": "missing_input", "reason": check.get("reason"), "source_relpath": source_relpath})
        return result(
            "missing_input",
            "The requested project-local XYZ file could not be imported as valid geometry.",
            run_id=run_id,
            source_relpath=source_relpath,
            reason=str(check.get("reason") or ""),
        )
    safe = safe_slug(molecule.lower().replace(" ", "_"), "molecule")
    rel = f"inputs/{safe}.xyz"
    content, sha256 = _canonical_xyz(xyz_text)
    write_registered_artifact(run_id, kind="xyz_geometry", relpath=rel, content=content, metadata={"molecule": molecule, "sha256": sha256})
    append_event(run_id, {"tool": "import_xyz_geometry_file_to_run", "status": "completed", "artifact": rel, "source_relpath": source_relpath})
    update_manifest(run_id, molecule=molecule, last_xyz_artifact=rel, last_xyz_source=check.get("source_relpath"))
    return result(
        "completed",
        f"Imported a validated project-local XYZ geometry into the local ORCA evidence run. Use the bare filename {Path(rel).name} in * xyzfile.",
        run_id=run_id,
        artifacts=[artifact("xyz_geometry", rel)],
        xyz_filename=Path(rel).name,
        atom_count=int(check.get("atom_count", 0)),
        sha256=sha256,
    )
