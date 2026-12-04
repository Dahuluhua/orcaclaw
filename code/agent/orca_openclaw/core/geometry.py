from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List, Optional

from .dataset import molecule_xyz_path
from .paths import project_root
from .run_store import run_dir, safe_slug
from .pubchem_geometry import safe_molecule_name
from orca_openclaw.molecular.conformer import generate_xyz_from_smiles
from orca_openclaw.molecular.identity import parse_molecule_identity
from orca_openclaw.molecular.local_xyz import geometry_roots as _molecular_geometry_roots
from orca_openclaw.molecular.local_xyz import relpath as _molecular_relpath
from orca_openclaw.molecular.local_xyz import search_local_xyz_exact, find_first_local_xyz_exact
from orca_openclaw.molecular.pubchem_resolver import resolve_pubchem_identifier
from orca_openclaw.molecular.text import safe_label


def list_local_geometries(limit: int = 100) -> List[Dict[str, object]]:
    items: List[Dict[str, object]] = []
    seen: set[str] = set()
    for path in _iter_geometry_roots(include_outputs=False):
        for xyz in sorted(path.glob("*.xyz")):
            key = str(xyz.resolve())
            if key in seen:
                continue
            seen.add(key)
            validation = validate_xyz_text(xyz.read_text(encoding="utf-8", errors="ignore"))
            items.append({
                "molecule": xyz.stem,
                "filename": xyz.name,
                "relpath": _relpath(xyz),
                "valid_xyz": bool(validation.get("valid")),
                "atom_count": int(validation.get("atom_count", 0)) if validation.get("valid") else 0,
            })
            if len(items) >= max(1, int(limit)):
                return items
    return items


def search_local_geometry_files(query: Optional[str] = None, limit: int = 50, include_outputs: bool = False) -> List[Dict[str, object]]:
    """Search project-local XYZ geometries using strict whole-name matching.

    Spaces, hyphens, and underscores are normalized, but token-level substring
    matching is intentionally disabled. This prevents failures such as
    ``acid`` matching ``folic_acid`` or SMILES fragments matching unrelated XYZ
    filenames.
    """
    return search_local_xyz_exact(query, limit=limit, include_outputs=include_outputs, validate_fn=validate_xyz_text)


def ensure_xyz_geometry(
    query: str,
    search_terms: Optional[list[str]] = None,
    *,
    allow_online: bool = True,
    overwrite: bool = False,
    provider: str = "auto",
    molecule: Optional[str] = None,
    smiles: Optional[str] = None,
    cid: Optional[str | int] = None,
    inchikey: Optional[str] = None,
    cache_generated: bool = True,
) -> Dict[str, object]:
    """Resolve an XYZ geometry from exact local cache, PubChem, or RDKit.

    This function is a deterministic geometry resolver. SMILES/CID/InChIKey must
    be passed through their structured fields; they are never used as local file
    name tokens. If a SMILES is provided and PubChem does not have a geometry,
    RDKit ETKDG/MMFF/UFF generation is used as a local fallback.
    """

    ident = parse_molecule_identity(query=query, molecule=molecule, smiles=smiles, cid=cid, inchikey=inchikey, search_terms=search_terms)
    requested = ident.requested_label
    warnings = list(ident.warnings)
    if not ident.name_terms and not ident.identifiers:
        return {"status": "missing_input", "reason": "query, name, SMILES, CID, or InChIKey is required."}

    # Identifier mode has priority and must not be intercepted by unrelated local name matches.
    if ident.identifiers:
        if provider not in {"auto", "pubchem", "rdkit"}:
            return {"status": "unsupported", "reason": "provider must be auto, pubchem, or rdkit."}
        if allow_online and provider in {"auto", "pubchem"}:
            for kind in ("cid", "inchikey", "smiles"):
                value = ident.identifiers.get(kind)
                if not value:
                    continue
                try:
                    geom = resolve_pubchem_identifier(identifier_type=kind, value=value, preferred_label=requested, overwrite=overwrite, cache=cache_generated)
                    geom["warnings"] = warnings
                    return {"status": "completed", "geometry": geom}
                except Exception as exc:
                    warnings.append({"reason_code": f"pubchem_{kind}_failed", "message": str(exc)})
        if ident.identifiers.get("smiles"):
            return _rdkit_smiles_geometry(requested=requested, smiles=ident.identifiers["smiles"], warnings=warnings, cache_generated=cache_generated)
        return {"status": "missing", "reason": "Identifier-based geometry resolution failed.", "warnings": warnings}

    local = find_first_local_xyz_exact(ident.name_terms, validate_fn=validate_xyz_text)
    if local:
        return {"status": "completed", "geometry": {**local, "requested_molecule": requested, "resolved_molecule": local.get("molecule"), "source": "local_xyz", "match_mode": "local_exact_name", "warnings": warnings}}

    if not allow_online:
        return {"status": "missing", "reason": "No exact local XYZ geometry matched the provided molecule name.", "warnings": warnings}

    if provider not in {"auto", "pubchem"}:
        return {"status": "unsupported", "reason": "Name-based online lookup currently supports provider='pubchem' or 'auto' only."}

    errors: list[str] = []
    for term in ident.name_terms:
        try:
            geom = resolve_pubchem_identifier(identifier_type="name", value=term, preferred_label=requested, overwrite=overwrite, cache=cache_generated)
            geom["warnings"] = warnings
            return {"status": "completed", "geometry": geom}
        except Exception as exc:
            errors.append(f"{term}: {exc}")
    return {"status": "missing", "reason": "PubChem name geometry resolution failed: " + "; ".join(errors[-5:]), "warnings": warnings}


def _rdkit_smiles_geometry(*, requested: str, smiles: str, warnings: list[dict], cache_generated: bool = True) -> Dict[str, object]:
    geom, std_public = generate_xyz_from_smiles(smiles=smiles, label=requested, charge=0, multiplicity=1)
    if geom.status != "ok" or not std_public:
        failures = geom.failures or [{"reason_code": "rdkit_smiles_to_xyz_failed", "message": "RDKit SMILES-to-XYZ generation failed."}]
        return {"status": "missing", "reason": failures[0].get("message") or "RDKit SMILES-to-XYZ generation failed.", "failures": failures, "warnings": warnings + geom.warnings}
    metadata = {
        "label": requested,
        "created_by": "ensure_xyz_geometry",
        "source": geom.source,
        "match_mode": "rdkit_smiles_to_xyz",
        "canonical_smiles": std_public.get("canonical_smiles"),
        "inchikey": std_public.get("inchikey"),
        "formula": std_public.get("formula"),
        "charge": 0,
        "multiplicity": 1,
        "forcefield_energy": geom.forcefield_energy,
    }
    cache = {}
    if cache_generated:
        from orca_openclaw.molecular.molecule_io import write_xyz_cache
        cache = write_xyz_cache(requested, geom.xyz_text, metadata)
    return {
        "status": "completed",
        "geometry": {
            "requested_molecule": requested,
            "resolved_molecule": requested,
            "molecule": requested,
            "relpath": cache.get("relpath"),
            "xyz_filename": cache.get("xyz_filename") or f"{safe_label(requested)}.xyz",
            "atom_count": geom.atom_count,
            "source": geom.source,
            "match_mode": "rdkit_smiles_to_xyz",
            "formula": std_public.get("formula"),
            "canonical_smiles": std_public.get("canonical_smiles"),
            "inchikey": std_public.get("inchikey"),
            "forcefield_energy": geom.forcefield_energy,
            "xyz_text": geom.xyz_text,
            "warnings": warnings + geom.warnings,
        },
    }


def validate_xyz_text(xyz_text: str) -> Dict[str, object]:
    lines = [line.rstrip() for line in (xyz_text or "").strip().splitlines() if line.strip()]
    if len(lines) < 3:
        return {"valid": False, "reason": "XYZ text must contain atom count, comment line, and at least one atom line."}
    try:
        atom_count = int(lines[0].strip())
    except ValueError:
        return {"valid": False, "reason": "First XYZ line must be an integer atom count."}
    if atom_count <= 0:
        return {"valid": False, "reason": "Atom count must be positive."}
    atom_lines = lines[2:]
    if len(atom_lines) < atom_count:
        return {"valid": False, "reason": "XYZ text contains fewer atom lines than declared atom count.", "declared_atom_count": atom_count, "actual_atom_lines": len(atom_lines)}
    for idx, line in enumerate(atom_lines[:atom_count], start=1):
        parts = line.split()
        if len(parts) < 4:
            return {"valid": False, "reason": f"Atom line {idx} must contain element and x y z coordinates."}
        try:
            float(parts[1]); float(parts[2]); float(parts[3])
        except ValueError:
            return {"valid": False, "reason": f"Atom line {idx} has non-numeric coordinates."}
    return {"valid": True, "atom_count": atom_count, "line_count": len(lines)}


def read_project_xyz(source_relpath: str) -> tuple[Optional[str], Dict[str, object]]:
    """Read a project-local XYZ file by relative path after bounded validation."""
    try:
        path = _safe_project_path(source_relpath)
    except ValueError as exc:
        return None, {"valid": False, "reason": str(exc)}
    if not path.exists() or not path.is_file():
        return None, {"valid": False, "reason": "The requested project-local XYZ file does not exist."}
    if path.suffix.lower() != ".xyz":
        return None, {"valid": False, "reason": "Only .xyz files can be imported as geometry."}
    if not _is_under_allowed_geometry_root(path):
        return None, {"valid": False, "reason": "The requested XYZ file is outside the allowed local geometry roots."}
    text = path.read_text(encoding="utf-8", errors="ignore")
    validation = validate_xyz_text(text)
    if not validation.get("valid"):
        return None, validation
    validation = dict(validation)
    validation["source_relpath"] = _relpath(path)
    return text, validation


def xyz_for_molecule_or_run(molecule: str, run_id: Optional[str] = None) -> Optional[Path]:
    if run_id:
        safe = safe_slug(molecule.lower().replace(" ", "_"), "molecule")
        candidate = run_dir(run_id, create=False) / "artifacts" / "inputs" / f"{safe}.xyz"
        if candidate.exists():
            return candidate
        candidates = sorted((run_dir(run_id, create=False) / "artifacts" / "inputs").glob("*.xyz")) if (run_dir(run_id, create=False) / "artifacts" / "inputs").exists() else []
        if candidates:
            return candidates[0]
    return molecule_xyz_path(molecule)


def _iter_geometry_roots(include_outputs: bool) -> Iterable[Path]:
    yield from _molecular_geometry_roots(include_outputs=include_outputs)


def _safe_project_path(source_relpath: str) -> Path:
    raw = (source_relpath or "").strip()
    if not raw:
        raise ValueError("source_relpath is required.")
    candidate = Path(raw)
    if candidate.is_absolute():
        raise ValueError("Use a project-relative path, not an absolute path.")
    root = project_root().resolve()
    path = (root / candidate).resolve()
    if not _is_relative_to(path, root):
        raise ValueError("Path escapes the ORCA OpenClaw project root.")
    return path


def _is_under_allowed_geometry_root(path: Path) -> bool:
    resolved = path.resolve()
    for root in _iter_geometry_roots(include_outputs=True):
        if _is_relative_to(resolved, root.resolve()):
            return True
    return False


def _is_relative_to(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def _relpath(path: Path) -> str:
    return _molecular_relpath(path)
