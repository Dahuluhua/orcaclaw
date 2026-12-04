from __future__ import annotations

from typing import Any

from orca_openclaw.core.pubchem_geometry import resolve_pubchem_geometry_typed


def resolve_pubchem_identifier(
    *,
    identifier_type: str,
    value: str,
    preferred_label: str,
    overwrite: bool = False,
    cache: bool = True,
) -> dict[str, Any]:
    """Resolve PubChem geometry using an explicit identifier channel.

    The current underlying PubChem resolver already supports clean CID, InChIKey,
    SMILES, and name terms. This wrapper prevents mixed name+SMILES strings from
    entering that resolver and annotates the resulting match mode.
    """
    kind = str(identifier_type or "name").strip().lower()
    if kind not in {"cid", "smiles", "inchikey", "name"}:
        raise ValueError("identifier_type must be cid, smiles, inchikey, or name")
    term = str(value or "").strip()
    if not term:
        raise ValueError("identifier value is required")
    resolved = resolve_pubchem_geometry_typed(kind, term, preferred_label=preferred_label, overwrite=overwrite, cache=cache)
    return {
        "status": "ok",
        "requested_molecule": preferred_label,
        "resolved_molecule": resolved.label or preferred_label,
        "molecule": resolved.label or preferred_label,
        "relpath": resolved.cache_relpath,
        "xyz_filename": resolved.filename,
        "atom_count": resolved.atom_count,
        "source": resolved.source,
        "match_mode": f"pubchem_{kind}",
        "cid": resolved.cid,
        "formula": resolved.formula,
        "xyz_text": resolved.xyz_text,
    }
