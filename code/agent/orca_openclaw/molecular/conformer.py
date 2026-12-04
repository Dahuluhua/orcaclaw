from __future__ import annotations

from typing import Any

from .models import GeometryProduct
from .rdkit_backend import standardize_smiles

NUM_CONFORMERS = 10
RANDOM_SEED = 42
MAX_ITERS = 1000


def generate_xyz_from_smiles(
    *,
    smiles: str,
    label: str,
    charge: int = 0,
    multiplicity: int = 1,
) -> tuple[GeometryProduct, dict[str, Any] | None]:
    std = standardize_smiles(smiles=smiles, label=label, charge=charge, multiplicity=multiplicity)
    if std.status != "ok":
        return GeometryProduct(status="failed", label=label, failures=std.failures, warnings=std.warnings), std.to_public()

    try:
        from rdkit import Chem  # type: ignore
        from rdkit.Chem import AllChem  # type: ignore
    except Exception as exc:  # pragma: no cover
        return GeometryProduct(status="failed", label=label, failures=[{"failure_stage": "conformer_generation", "reason_code": "rdkit_unavailable", "message": str(exc)}]), std.to_public()

    mol = Chem.MolFromSmiles(std.canonical_smiles)
    if mol is None:
        return GeometryProduct(status="failed", label=label, failures=[{"failure_stage": "conformer_generation", "reason_code": "invalid_canonical_smiles", "message": "RDKit failed to parse canonical SMILES."}]), std.to_public()
    mol = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = RANDOM_SEED
    params.useRandomCoords = True
    try:
        conf_ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=NUM_CONFORMERS, params=params))
    except Exception as exc:
        return GeometryProduct(status="failed", label=label, failures=[{"failure_stage": "conformer_generation", "reason_code": "rdkit_embed_exception", "message": str(exc)}]), std.to_public()
    if not conf_ids:
        return GeometryProduct(status="failed", label=label, failures=[{"failure_stage": "conformer_generation", "reason_code": "rdkit_embed_failed", "message": "RDKit generated no conformers."}]), std.to_public()

    engine = "rdkit_etkdg_mmff"
    energies: list[tuple[int, float]] = []
    try:
        if AllChem.MMFFHasAllMoleculeParams(mol):
            results = AllChem.MMFFOptimizeMoleculeConfs(mol, numThreads=0, maxIters=MAX_ITERS)
            for cid, (_not_converged, energy) in zip(conf_ids, results):
                energies.append((int(cid), float(energy)))
        else:
            engine = "rdkit_etkdg_uff"
            results = AllChem.UFFOptimizeMoleculeConfs(mol, numThreads=0, maxIters=MAX_ITERS)
            for cid, (_not_converged, energy) in zip(conf_ids, results):
                energies.append((int(cid), float(energy)))
    except Exception:
        engine = "rdkit_etkdg_unoptimized"
        energies = [(int(cid), 0.0) for cid in conf_ids]

    selected_id, selected_energy = min(energies, key=lambda x: x[1]) if energies else (int(conf_ids[0]), None)
    conf = mol.GetConformer(selected_id)
    atoms: list[tuple[str, float, float, float]] = []
    for atom in mol.GetAtoms():
        pos = conf.GetAtomPosition(atom.GetIdx())
        atoms.append((atom.GetSymbol(), float(pos.x), float(pos.y), float(pos.z)))
    xyz_text = _xyz_text(atoms, comment=f"source={engine}; label={label}; formula={std.formula}")
    return GeometryProduct(
        status="ok",
        label=label,
        xyz_text=xyz_text,
        xyz_filename=f"{label}.xyz",
        source=engine,
        match_mode="rdkit_smiles_to_xyz",
        atom_count=len(atoms),
        forcefield_energy=selected_energy,
        conformers_generated=len(conf_ids),
        selected_conformer_id=int(selected_id),
        warnings=std.warnings,
    ), std.to_public()


def _xyz_text(atoms: list[tuple[str, float, float, float]], *, comment: str) -> str:
    lines = [str(len(atoms)), comment]
    for sym, x, y, z in atoms:
        lines.append(f"{sym:2s}  {x: .8f}  {y: .8f}  {z: .8f}")
    return "\n".join(lines) + "\n"
