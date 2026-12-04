from __future__ import annotations

import re
from typing import Any

from .models import MoleculeIdentity
from .text import safe_label

_SMILES_PREFIX_RE = re.compile(r"\bSMILES\s*[:=]?\s*(\S+)\s*$", re.IGNORECASE)
_INCHIKEY_RE = re.compile(r"^[A-Z]{14}-[A-Z]{10}-[A-Z]$")


def parse_molecule_identity(
    *,
    query: str | None = None,
    molecule: str | None = None,
    smiles: str | None = None,
    cid: str | int | None = None,
    inchikey: str | None = None,
    search_terms: list[str] | None = None,
) -> MoleculeIdentity:
    warnings: list[dict[str, Any]] = []
    raw_query = str(query or "").strip()
    extracted_smiles = ""
    if raw_query and not smiles:
        m = _SMILES_PREFIX_RE.search(raw_query)
        if m:
            extracted_smiles = m.group(1).strip()
            raw_query = raw_query[: m.start()].strip()
            warnings.append({
                "reason_code": "legacy_mixed_query_split",
                "message": "SMILES was extracted from query. Pass SMILES through the smiles field next time.",
            })

    requested = str(molecule or raw_query or cid or inchikey or "molecule").strip()
    identifiers: dict[str, str] = {}
    if smiles or extracted_smiles:
        identifiers["smiles"] = str(smiles or extracted_smiles).strip()
    if cid not in (None, ""):
        identifiers["cid"] = str(cid).strip()
    if inchikey:
        ik = str(inchikey).strip()
        if not _INCHIKEY_RE.match(ik):
            warnings.append({"reason_code": "inchikey_format_unverified", "message": "The provided InChIKey does not match the standard InChIKey pattern."})
        identifiers["inchikey"] = ik

    name_terms: list[str] = []
    seen: set[str] = set()
    for value in [molecule, raw_query, *(search_terms or [])]:
        text = str(value or "").strip()
        if not text:
            continue
        if "SMILES" in text.upper():
            warnings.append({"reason_code": "identifier_removed_from_name_terms", "message": "A search term containing SMILES was ignored for local name matching."})
            continue
        key = text.casefold()
        if key not in seen:
            seen.add(key)
            name_terms.append(text)

    return MoleculeIdentity(
        requested_label=safe_label(requested),
        name_terms=name_terms,
        identifiers=identifiers,
        warnings=warnings,
    )
