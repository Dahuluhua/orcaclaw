from __future__ import annotations

from typing import Any

from .executor import prepare_molecule_geometries
from .rdkit_backend import mol_from_smiles, strip_atom_maps
from .text import safe_label


def edit_molecule_geometries(
    *,
    parent: dict[str, Any],
    edits: list[dict[str, Any]],
    run_id: str,
) -> dict[str, Any]:
    if not isinstance(parent, dict) or not str(parent.get("smiles") or "").strip():
        return {"status": "missing_input", "products": [], "failures": [{"failure_stage": "input", "reason_code": "parent_smiles_required", "message": "Parent must include a mapped SMILES string."}], "duplicates": []}
    if not isinstance(edits, list) or not edits:
        return {"status": "missing_input", "products": [], "failures": [{"failure_stage": "input", "reason_code": "edits_required", "message": "At least one explicit graph edit is required."}], "duplicates": []}

    parent_smiles = str(parent.get("smiles") or "").strip()
    charge = int(parent.get("charge", 0) or 0)
    multiplicity = int(parent.get("multiplicity", 1) or 1)
    candidate_payloads: list[dict[str, Any]] = []
    failures: list[dict[str, Any]] = []

    for idx, edit in enumerate(edits, start=1):
        if not isinstance(edit, dict):
            failures.append({"index": idx, "failure_stage": "edit_parsing", "reason_code": "edit_not_object", "message": "Each edit must be an object."})
            continue
        label = safe_label(str(edit.get("label") or f"edit_{idx:03d}"), default=f"edit_{idx:03d}")
        if "instruction" in edit and "op" not in edit:
            failures.append({"label": label, "failure_stage": "edit_parsing", "reason_code": "non_structural_edit_instruction", "message": "Molecular edit tools require explicit graph-level edit instructions, not natural-language property goals."})
            continue
        op = str(edit.get("op") or "").strip()
        try:
            smiles = _apply_edit(parent_smiles, edit)
            candidate_payloads.append({
                "label": label,
                "smiles": smiles,
                "charge": int(edit.get("charge", charge) or 0),
                "multiplicity": int(edit.get("multiplicity", multiplicity) or 1),
                "source": {"kind": "molecular_edit", "parent": parent.get("label"), "operation_trace": [{k: v for k, v in edit.items() if k != "instruction"}]},
            })
        except Exception as exc:
            failures.append({"label": label, "failure_stage": "edit_execution", "reason_code": op or "unknown_operation", "message": str(exc)})

    prepared = prepare_molecule_geometries(candidates=candidate_payloads, run_id=run_id) if candidate_payloads else {"status": "failed", "products": [], "failures": [], "duplicates": []}
    all_failures = failures + list(prepared.get("failures") or [])
    products = list(prepared.get("products") or [])
    status = "completed" if products and not all_failures else "completed_with_failures" if products else "failed"
    return {"status": status, "products": products, "failures": all_failures, "duplicates": list(prepared.get("duplicates") or [])}


def _apply_edit(parent_smiles: str, edit: dict[str, Any]) -> str:
    op = str(edit.get("op") or "").strip()
    if op == "replace_mapped_atom":
        return _replace_mapped_atom(parent_smiles, int(edit["target_atom_map"]), int(edit["attach_to_atom_map"]), str(edit["fragment_smiles"]))
    if op == "delete_mapped_atom":
        return _delete_mapped_atom(parent_smiles, int(edit["target_atom_map"]))
    if op == "delete_mapped_fragment":
        return _delete_mapped_fragment(parent_smiles, int(edit["root_atom_map"]), int(edit["cut_bond_to_atom_map"]))
    if op == "attach_fragment":
        return _attach_fragment(parent_smiles, int(edit["attach_to_atom_map"]), str(edit["fragment_smiles"]))
    if op == "connect_mapped_atoms":
        return _connect_mapped_atoms(parent_smiles, int(edit["atom_map_1"]), int(edit["atom_map_2"]), str(edit.get("bond") or "single"))
    if op == "disconnect_mapped_bond":
        return _disconnect_mapped_bond(parent_smiles, int(edit["atom_map_1"]), int(edit["atom_map_2"]))
    if op == "combine_fragments":
        return _combine_fragments(str(edit["fragment_a"]), str(edit["fragment_b"]))
    raise ValueError("Unsupported or missing molecular edit op.")


def _rdkit_symbols():
    from rdkit import Chem  # type: ignore
    return Chem


def _map_index(mol, atom_map: int) -> int:
    matches = [a.GetIdx() for a in mol.GetAtoms() if a.GetAtomMapNum() == int(atom_map)]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one atom with map {atom_map}; found {len(matches)}.")
    return int(matches[0])


def _bond_type(name: str):
    Chem = _rdkit_symbols()
    key = str(name or "single").lower()
    if key == "single":
        return Chem.BondType.SINGLE
    if key == "double":
        return Chem.BondType.DOUBLE
    if key == "triple":
        return Chem.BondType.TRIPLE
    if key == "aromatic":
        return Chem.BondType.AROMATIC
    raise ValueError("Unsupported bond type; use single, double, triple, or aromatic.")


def _sanitize_to_smiles(rw):
    Chem = _rdkit_symbols()
    mol = rw.GetMol()
    Chem.SanitizeMol(mol)
    strip_atom_maps(mol)
    return Chem.MolToSmiles(mol, canonical=True, isomericSmiles=True)


def _delete_mapped_atom(parent_smiles: str, target_map: int) -> str:
    Chem = _rdkit_symbols()
    mol = mol_from_smiles(parent_smiles, sanitize=True)
    idx = _map_index(mol, target_map)
    rw = Chem.RWMol(mol)
    rw.RemoveAtom(idx)
    return _sanitize_to_smiles(rw)


def _delete_mapped_fragment(parent_smiles: str, root_map: int, cut_map: int) -> str:
    Chem = _rdkit_symbols()
    mol = mol_from_smiles(parent_smiles, sanitize=True)
    root = _map_index(mol, root_map)
    cut = _map_index(mol, cut_map)
    if mol.GetBondBetweenAtoms(root, cut) is None:
        raise ValueError("root_atom_map and cut_bond_to_atom_map are not bonded.")
    remove: set[int] = set()
    stack = [root]
    while stack:
        cur = stack.pop()
        if cur in remove or cur == cut:
            continue
        remove.add(cur)
        atom = mol.GetAtomWithIdx(cur)
        for nb in atom.GetNeighbors():
            ni = nb.GetIdx()
            if ni != cut and ni not in remove:
                stack.append(ni)
    rw = Chem.RWMol(mol)
    for idx in sorted(remove, reverse=True):
        rw.RemoveAtom(idx)
    return _sanitize_to_smiles(rw)


def _attach_fragment(parent_smiles: str, attach_map: int, fragment_smiles: str) -> str:
    Chem = _rdkit_symbols()
    parent = mol_from_smiles(parent_smiles, sanitize=True)
    attach_idx = _map_index(parent, attach_map)
    rw = Chem.RWMol(parent)
    _add_fragment_to_rw(rw, attach_idx, fragment_smiles)
    return _sanitize_to_smiles(rw)


def _replace_mapped_atom(parent_smiles: str, target_map: int, attach_map: int, fragment_smiles: str) -> str:
    Chem = _rdkit_symbols()
    parent = mol_from_smiles(parent_smiles, sanitize=True)
    target_idx = _map_index(parent, target_map)
    rw = Chem.RWMol(parent)
    rw.RemoveAtom(target_idx)
    mol_after = rw.GetMol()
    attach_idx = _map_index(mol_after, attach_map)
    rw = Chem.RWMol(mol_after)
    _add_fragment_to_rw(rw, attach_idx, fragment_smiles)
    return _sanitize_to_smiles(rw)


def _connect_mapped_atoms(parent_smiles: str, map1: int, map2: int, bond: str) -> str:
    Chem = _rdkit_symbols()
    mol = mol_from_smiles(parent_smiles, sanitize=True)
    idx1 = _map_index(mol, map1)
    idx2 = _map_index(mol, map2)
    if mol.GetBondBetweenAtoms(idx1, idx2) is not None:
        raise ValueError("Mapped atoms are already bonded.")
    rw = Chem.RWMol(mol)
    rw.AddBond(idx1, idx2, _bond_type(bond))
    return _sanitize_to_smiles(rw)


def _disconnect_mapped_bond(parent_smiles: str, map1: int, map2: int) -> str:
    Chem = _rdkit_symbols()
    mol = mol_from_smiles(parent_smiles, sanitize=True)
    idx1 = _map_index(mol, map1)
    idx2 = _map_index(mol, map2)
    if mol.GetBondBetweenAtoms(idx1, idx2) is None:
        raise ValueError("Mapped atoms are not bonded.")
    rw = Chem.RWMol(mol)
    rw.RemoveBond(idx1, idx2)
    return _sanitize_to_smiles(rw)


def _combine_fragments(fragment_a: str, fragment_b: str) -> str:
    Chem = _rdkit_symbols()
    mol_a = mol_from_smiles(fragment_a, sanitize=True)
    mol_b = mol_from_smiles(fragment_b, sanitize=True)
    rw = Chem.RWMol()
    map_a, attach_a = _copy_fragment_without_dummy(rw, mol_a)
    map_b, attach_b = _copy_fragment_without_dummy(rw, mol_b)
    if attach_a is None or attach_b is None:
        raise ValueError("Both fragments must contain one dummy attachment atom [*].")
    rw.AddBond(attach_a, attach_b, Chem.BondType.SINGLE)
    return _sanitize_to_smiles(rw)


def _add_fragment_to_rw(rw, attach_idx: int, fragment_smiles: str) -> None:
    Chem = _rdkit_symbols()
    frag = mol_from_smiles(fragment_smiles, sanitize=True)
    _mapping, frag_attach_idx = _copy_fragment_without_dummy(rw, frag)
    if frag_attach_idx is None:
        raise ValueError("fragment_smiles must contain a dummy attachment atom such as [*:1].")
    rw.AddBond(int(attach_idx), int(frag_attach_idx), Chem.BondType.SINGLE)


def _copy_fragment_without_dummy(rw, frag):
    Chem = _rdkit_symbols()
    dummy_indices = [a.GetIdx() for a in frag.GetAtoms() if a.GetAtomicNum() == 0]
    if len(dummy_indices) != 1:
        raise ValueError("Fragment must contain exactly one dummy attachment atom [*].")
    dummy = dummy_indices[0]
    neighbors = [n.GetIdx() for n in frag.GetAtomWithIdx(dummy).GetNeighbors()]
    if len(neighbors) != 1:
        raise ValueError("Dummy attachment atom must have exactly one neighbor.")
    dummy_neighbor = neighbors[0]
    mapping: dict[int, int] = {}
    for atom in frag.GetAtoms():
        if atom.GetIdx() == dummy:
            continue
        new_atom = Chem.Atom(atom)
        new_atom.SetAtomMapNum(0)
        mapping[atom.GetIdx()] = rw.AddAtom(new_atom)
    for bond in frag.GetBonds():
        a = bond.GetBeginAtomIdx()
        b = bond.GetEndAtomIdx()
        if a == dummy or b == dummy:
            continue
        rw.AddBond(mapping[a], mapping[b], bond.GetBondType())
    return mapping, mapping.get(dummy_neighbor)
