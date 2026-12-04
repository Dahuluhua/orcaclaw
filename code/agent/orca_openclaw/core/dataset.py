from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, Optional

from .json_io import read_json
from .paths import dataset_path, xyz_dir


@lru_cache(maxsize=1)
def benchmark() -> Dict[str, Any]:
    path = dataset_path()
    if not path.exists():
        return {"items": []}
    return read_json(path)


def get_benchmark_item(qa_id: str) -> Optional[Dict[str, Any]]:
    qa_id = (qa_id or "").strip().upper()
    for item in benchmark().get("items", []):
        if str(item.get("id", "")).upper() == qa_id:
            return item
    return None


def public_task_brief(qa_id: str, molecule: Optional[str] = None) -> Dict[str, Any]:
    item = get_benchmark_item(qa_id)
    if not item:
        return {"qa_id": qa_id, "status": "missing"}
    molecule = molecule or item.get("example_molecule") or "molecule"
    question = str(item.get("question_template", "")).replace("{molecule}", molecule)
    evaluation = item.get("evaluation", {}) or {}
    return {
        "qa_id": item.get("id"),
        "category": item.get("category"),
        "difficulty": item.get("difficulty"),
        "question": question,
        "assumptions": item.get("assumptions"),
        "provided_geometry": item.get("provided_geometry"),
        "reference_workflow": item.get("reference_workflow", []),
        "reference_orca_input_or_pseudocode": item.get("reference_orca_input_or_pseudocode"),
        "evidence_requirements": {
            "must_have": evaluation.get("must_have", []),
            "nice_to_have": evaluation.get("nice_to_have", []),
            "should_avoid": evaluation.get("should_avoid", []),
        },
    }


def molecule_xyz_path(molecule: str) -> Optional[Path]:
    if not molecule:
        return None
    aliases = {
        molecule.lower(),
        molecule.lower().replace(" ", "_"),
        molecule.lower().replace("-", "_"),
    }
    for p in xyz_dir().glob("*.xyz"):
        stem = p.stem.lower()
        if stem in aliases:
            return p
    return None
