from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class MoleculeIdentity:
    requested_label: str
    name_terms: list[str] = field(default_factory=list)
    identifiers: dict[str, str] = field(default_factory=dict)
    warnings: list[dict[str, Any]] = field(default_factory=list)


@dataclass(frozen=True)
class StandardizedMolecule:
    status: str
    label: str
    canonical_smiles: str = ""
    inchi: str = ""
    inchikey: str = ""
    formula: str = ""
    formal_charge: int | None = None
    multiplicity: int | None = None
    atom_count: int = 0
    warnings: list[dict[str, Any]] = field(default_factory=list)
    failures: list[dict[str, Any]] = field(default_factory=list)

    def to_public(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "status": self.status,
            "label": self.label,
            "canonical_smiles": self.canonical_smiles,
            "formula": self.formula,
            "formal_charge": self.formal_charge,
            "multiplicity": self.multiplicity,
            "atom_count": self.atom_count,
            "warnings": self.warnings,
            "failures": self.failures,
        }
        if self.inchi:
            out["inchi"] = self.inchi
        if self.inchikey:
            out["inchikey"] = self.inchikey
        return {k: v for k, v in out.items() if v not in (None, "", [])}


@dataclass(frozen=True)
class GeometryProduct:
    status: str
    label: str
    xyz_text: str = ""
    xyz_filename: str = ""
    source: str = ""
    match_mode: str = ""
    atom_count: int = 0
    forcefield_energy: float | None = None
    conformers_generated: int = 0
    selected_conformer_id: int = 0
    warnings: list[dict[str, Any]] = field(default_factory=list)
    failures: list[dict[str, Any]] = field(default_factory=list)

    def public_geometry(self) -> dict[str, Any]:
        out: dict[str, Any] = {
            "status": self.status,
            "source": self.source,
            "match_mode": self.match_mode,
            "xyz_filename": self.xyz_filename,
            "atom_count": self.atom_count,
            "conformers_generated": self.conformers_generated,
            "selected_conformer_id": self.selected_conformer_id,
            "forcefield_energy": self.forcefield_energy,
            "warnings": self.warnings,
            "failures": self.failures,
        }
        return {k: v for k, v in out.items() if v not in (None, "", [], 0) or k in {"selected_conformer_id"}}
