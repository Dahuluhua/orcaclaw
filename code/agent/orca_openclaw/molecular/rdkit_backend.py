from __future__ import annotations

from typing import Any

from .models import StandardizedMolecule

ALLOWED_ELEMENTS = {"H", "C", "N", "O", "F", "P", "S", "Cl", "Br", "I"}
MAX_ATOMS = 200
DEFAULT_CHARGE = 0
DEFAULT_MULTIPLICITY = 1


def _failure(label: str, stage: str, reason: str, message: str) -> StandardizedMolecule:
    return StandardizedMolecule(status="failed", label=label, failures=[{"failure_stage": stage, "reason_code": reason, "message": message}])


def _rdkit():
    try:
        from rdkit import Chem  # type: ignore
        from rdkit.Chem import Descriptors, rdMolDescriptors  # type: ignore
        return Chem, Descriptors, rdMolDescriptors
    except Exception as exc:  # pragma: no cover - depends on optional runtime package
        raise RuntimeError("RDKit is not available in this Python environment") from exc


def standardize_smiles(
    *,
    smiles: str,
    label: str,
    charge: int | None = DEFAULT_CHARGE,
    multiplicity: int | None = DEFAULT_MULTIPLICITY,
    strip_atom_maps: bool = True,
) -> StandardizedMolecule:
    try:
        Chem, _Descriptors, rdMolDescriptors = _rdkit()
    except RuntimeError as exc:
        return _failure(label, "standardization", "rdkit_unavailable", str(exc))

    text = str(smiles or "").strip()
    if not text:
        return _failure(label, "standardization", "missing_smiles", "A SMILES string is required.")
    if charge is None or multiplicity is None:
        return _failure(label, "standardization", "charge_multiplicity_required", "Charge and multiplicity must be explicit.")

    mol = Chem.MolFromSmiles(text, sanitize=False)
    if mol is None:
        return _failure(label, "standardization", "invalid_smiles", "RDKit failed to parse SMILES.")
    try:
        Chem.SanitizeMol(mol)
    except Exception as exc:
        return _failure(label, "standardization", "sanitize_failed", str(exc))

    warnings: list[dict[str, Any]] = []
    bad_elements = sorted({atom.GetSymbol() for atom in mol.GetAtoms() if atom.GetSymbol() not in ALLOWED_ELEMENTS})
    if bad_elements:
        return _failure(label, "standardization", "unsupported_elements", "Unsupported elements: " + ", ".join(bad_elements))

    atom_count = int(mol.GetNumAtoms())
    if atom_count > MAX_ATOMS:
        return _failure(label, "standardization", "too_many_atoms", f"Molecule has {atom_count} heavy atoms, above limit {MAX_ATOMS}.")

    formal_charge = int(sum(atom.GetFormalCharge() for atom in mol.GetAtoms()))
    if formal_charge != int(charge):
        warnings.append({"reason_code": "formal_charge_differs_from_input", "message": f"SMILES formal charge is {formal_charge}; input charge is {charge}."})

    if strip_atom_maps:
        for atom in mol.GetAtoms():
            atom.SetAtomMapNum(0)

    canonical = Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)
    formula = str(rdMolDescriptors.CalcMolFormula(mol))
    inchi = ""
    inchikey = ""
    try:
        inchi = str(Chem.MolToInchi(mol))
        inchikey = str(Chem.MolToInchiKey(mol))
    except Exception:
        warnings.append({"reason_code": "inchi_unavailable", "message": "RDKit InChI support is unavailable or failed."})

    return StandardizedMolecule(
        status="ok",
        label=label,
        canonical_smiles=canonical,
        inchi=inchi,
        inchikey=inchikey,
        formula=formula,
        formal_charge=formal_charge,
        multiplicity=int(multiplicity),
        atom_count=atom_count,
        warnings=warnings,
    )


def mol_from_smiles(smiles: str, *, sanitize: bool = True):
    Chem, _Descriptors, _rdMolDescriptors = _rdkit()
    mol = Chem.MolFromSmiles(str(smiles or ""), sanitize=sanitize)
    if mol is None:
        raise ValueError("RDKit failed to parse SMILES")
    if sanitize:
        Chem.SanitizeMol(mol)
    return mol


def strip_atom_maps(mol):
    for atom in mol.GetAtoms():
        atom.SetAtomMapNum(0)
    return mol
