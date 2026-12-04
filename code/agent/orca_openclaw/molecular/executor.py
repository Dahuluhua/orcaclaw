from __future__ import annotations

from typing import Any

from .conformer import generate_xyz_from_smiles
from .molecule_io import import_xyz_to_run
from .text import safe_label


def prepare_molecule_geometries(
    *,
    candidates: list[dict[str, Any]],
    run_id: str,
) -> dict[str, Any]:
    products: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []
    duplicates: list[dict[str, Any]] = []
    seen: dict[str, str] = {}
    if not str(run_id or "").strip():
        return {"status": "blocked", "summary": "An initialized ORCA run is required.", "products": [], "failures": [], "duplicates": []}

    if not isinstance(candidates, list) or not candidates:
        return {"status": "missing_input", "summary": "At least one candidate with label and SMILES is required.", "products": [], "failures": [], "duplicates": []}

    for idx, candidate in enumerate(candidates, start=1):
        if not isinstance(candidate, dict):
            failures.append({"index": idx, "failure_stage": "input", "reason_code": "candidate_not_object", "message": "Each candidate must be an object."})
            continue
        raw_label = str(candidate.get("label") or f"candidate_{idx:03d}")
        label = safe_label(raw_label, default=f"candidate_{idx:03d}")
        smiles = str(candidate.get("smiles") or "").strip()
        charge = int(candidate.get("charge", 0) or 0)
        multiplicity = int(candidate.get("multiplicity", 1) or 1)
        source_meta = candidate.get("source") if isinstance(candidate.get("source"), dict) else {}

        geom, std_public = generate_xyz_from_smiles(smiles=smiles, label=label, charge=charge, multiplicity=multiplicity)
        if geom.status != "ok" or not std_public:
            failures.append({
                "label": label,
                "failure_stage": (geom.failures[0].get("failure_stage") if geom.failures else "geometry"),
                "reason_code": (geom.failures[0].get("reason_code") if geom.failures else "geometry_failed"),
                "message": (geom.failures[0].get("message") if geom.failures else "Geometry generation failed."),
                "failures": geom.failures,
            })
            continue

        dedupe_key = str(std_public.get("inchikey") or std_public.get("canonical_smiles") or "")
        if dedupe_key and dedupe_key in seen:
            duplicates.append({"label": label, "duplicate_of": seen[dedupe_key], "inchikey": std_public.get("inchikey"), "canonical_smiles": std_public.get("canonical_smiles")})
            continue
        if dedupe_key:
            seen[dedupe_key] = label

        metadata = {
            "label": label,
            "created_by": "molecular_executor",
            "source": geom.source,
            "match_mode": geom.match_mode,
            "canonical_smiles": std_public.get("canonical_smiles"),
            "inchikey": std_public.get("inchikey"),
            "formula": std_public.get("formula"),
            "charge": charge,
            "multiplicity": multiplicity,
            "provenance": source_meta,
            "forcefield_energy": geom.forcefield_energy,
        }
        artifact_info = import_xyz_to_run(run_id=run_id, label=label, xyz_text=geom.xyz_text, metadata=metadata)
        artifacts: list[dict[str, str]] = [artifact_info]

        products.append({
            "label": label,
            "canonical_smiles": std_public.get("canonical_smiles"),
            "inchi": std_public.get("inchi"),
            "inchikey": std_public.get("inchikey"),
            "formula": std_public.get("formula"),
            "charge": charge,
            "multiplicity": multiplicity,
            "geometry": {**geom.public_geometry(), "xyz_filename": artifact_info.get("relpath", "").split("/")[-1], "relpath": artifact_info.get("relpath")},
            "source": source_meta,
            "artifacts": artifacts,
            "warnings": geom.warnings,
        })

    status = "completed" if products and not failures else "completed_with_failures" if products else "failed"
    if not products and not failures:
        status = "missing_input"
    return {"status": status, "products": products, "failures": failures, "duplicates": duplicates}
