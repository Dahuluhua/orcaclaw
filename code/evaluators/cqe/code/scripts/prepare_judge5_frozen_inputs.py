"""Copy only frozen Judge5 inputs into a fresh results root; no extractor or network."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import shutil
from pathlib import Path

TASKS = ("CQE01", "CQE02", "CQE03", "CQE04", "CQE05", "CQE06", "CQE07", "CQE08", "CQE09", "CQE10", "CQE11", "CQE12", "CQE13", "CQE14", "CQE15")
SYSTEMS = ("CQEEI", "ORCACLAW")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    parser = argparse.ArgumentParser(description="Stage frozen CQE common evidence for Judge5 without extraction.")
    parser.add_argument("--source-results", required=True, type=Path)
    parser.add_argument("--output-results", required=True, type=Path)
    args = parser.parse_args()
    source, output = args.source_results.resolve(), args.output_results.resolve()
    if output.exists():
        raise RuntimeError(f"Output results root must not already exist: {output}")
    pairing, ei_manifest = source / "pairing_manifest_75rows.csv", source / "cqeei_dataset_manifest_75rows.csv"
    if len(rows(pairing)) != 75 or len(rows(ei_manifest)) != 75:
        raise RuntimeError("Frozen source must contain both 75-row manifests")
    common = source / "common_extract"
    copied: list[dict[str, str]] = []
    for system in SYSTEMS:
        for run_id in map(str, range(1, 6)):
            for task_id in TASKS:
                source_dir = common / system / f"run{run_id}" / task_id
                if not (source_dir / "evidence_index.md").is_file() or not (source_dir / "extraction_meta.json").is_file():
                    raise RuntimeError(f"Missing frozen common task directory: {source_dir}")
                dest_dir = output / "common_extract" / system / f"run{run_id}" / task_id
                shutil.copytree(source_dir, dest_dir)
                copied.append({"system": system, "run_id": run_id, "task_id": task_id, "evidence_index_sha256": digest(dest_dir / "evidence_index.md"), "meta_sha256": digest(dest_dir / "extraction_meta.json")})
        for name in ("extraction_manifest.csv", "extraction_manifest.json"):
            source_file = common / system / name
            if not source_file.is_file():
                raise RuntimeError(f"Missing frozen common manifest: {source_file}")
            dest_file = output / "common_extract" / system / name
            dest_file.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source_file, dest_file)
    output.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pairing, output / pairing.name)
    shutil.copy2(ei_manifest, output / ei_manifest.name)
    (output / "prepared_input_manifest.json").write_text(json.dumps({
        "purpose": "Frozen common evidence staged for Judge5 preparation only.",
        "llm_scoring_performed": False, "api_calls_made": 0, "scientific_calculations_rerun": 0,
        "source_results": str(source), "copied_common_task_directories": len(copied),
        "systems": list(SYSTEMS), "tasks": list(TASKS), "runs": 5,
        "source_pairing_manifest_sha256": digest(pairing), "source_cqeei_manifest_sha256": digest(ei_manifest),
        "files": copied,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "PREPARED_INPUTS", "api_calls_made": 0, "common_task_directories": len(copied), "output": str(output)}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

