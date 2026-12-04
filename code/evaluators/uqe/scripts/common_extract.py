from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

# Reuse the already validated ORCA parsers/report renderer from the original v5 extractor.
from oc_extra2_extract import (
    FACT_PATTERNS,
    best_final_records,
    geometry_comparison,
    imaginary_frequency_count,
    last,
    parse_charge_table,
    parse_final_coordinates,
    parse_fosc_p2_table,
    parse_frontier_orbitals,
    parse_input,
    parse_input_coordinates,
    parse_states,
    parse_xyz_coordinates,
    read_text,
    render_compact,
    render_report,
    s1_fosc_p2,
    formula_from_coordinates,
    write_csv,
    session_hits,
    final_result_hits,
    dense_report_hits,
    derived_result_hits,
    delivery_coverage_summary,
    other_artifact_hits,
)

TASK_DIR_HINTS = {
    "Q1": "Organic",
    "Q2": "Inorganic",
    "Q3": "carbocations",
    "Q4": "RingStrain",
    "Q5": "PKA",
    "Q6": "TDDFT",
}
UQE_RUN_RE = re.compile(r"_level(?P<level>[12])_(?P<run>\d+)$", re.I)
OC_TASK_RE = re.compile(r"^(?:UQE(?P<n>0[1-9]|1[0-2])|Q(?P<q>[1-6])\s*L(?P<level>[12]))$", re.I)
RUN_DIR_RE = re.compile(r"^run(?P<run>\d+)$", re.I)


def sha256_bytes(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def looks_like_orca_output(path: Path) -> bool:
    name = path.name.lower()
    if path.suffix.lower() != ".out" or name.startswith("slurm-"):
        return False
    try:
        text = read_text(path, 220_000)
    except OSError:
        return False
    upper = text.upper()
    markers = (
        "ORCA TERMINATED NORMALLY",
        "FINAL SINGLE POINT ENERGY",
        "VIBRATIONAL FREQUENCIES",
        "ORBITAL ENERGIES",
        "O   R   C   A",
    )
    return any(marker in upper for marker in markers)


def sibling_input(out_path: Path) -> Path | None:
    exact = out_path.with_suffix(".inp")
    if exact.is_file():
        return exact
    if out_path.name.lower() == "orca.out":
        candidate = out_path.with_name("ORCA.inp")
        if candidate.is_file():
            return candidate
        candidate = out_path.with_name("orca.inp")
        if candidate.is_file():
            return candidate
    return None


def choose_best_duplicate(paths: list[Path], task_root: Path) -> Path:
    def rank(path: Path) -> tuple[int, int, int, str]:
        rel = path.relative_to(task_root).as_posix().lower()
        has_input = int(sibling_input(path) is not None)
        not_copy_bucket = int("/output_files/" not in f"/{rel}" and "/parsed/" not in f"/{rel}")
        depth = -len(path.relative_to(task_root).parts)
        return has_input, not_copy_bucket, depth, rel
    return max(paths, key=rank)


def resolve_input(out_path: Path, task_root: Path) -> Path | None:
    direct = sibling_input(out_path)
    if direct:
        return direct

    stem = out_path.stem.lower()
    candidates = [p for p in task_root.rglob("*.inp") if p.stem.lower() == stem]
    if candidates:
        return min(candidates, key=lambda p: (len(p.parts), p.as_posix().lower()))
    return None


def resolve_xyz(task_root: Path, inp_path: Path | None, xyz_name: str) -> Path | None:
    if not xyz_name:
        return None
    basename = Path(xyz_name).name
    if inp_path:
        local = inp_path.parent / xyz_name
        if local.is_file():
            return local
        local = inp_path.parent / basename
        if local.is_file():
            return local
    matches = [p for p in task_root.rglob(basename) if p.is_file()]
    if not matches:
        return None
    return min(matches, key=lambda p: (len(p.relative_to(task_root).parts), p.as_posix().lower()))


def read_exit_code(out_path: Path) -> int | str:
    names = [out_path.with_name("ORCA.exit_code"), out_path.with_suffix(".exit_code")]
    for path in names:
        if not path.is_file():
            continue
        try:
            text = read_text(path, 2000).strip()
            return int(text.splitlines()[-1])
        except (OSError, ValueError, IndexError):
            return ""
    return ""


def nearby_job_metadata(out_path: Path, task_root: Path) -> dict:
    """Recover native job/input identity when remote execution renamed files to ORCA.*.

    The same lookup is attempted for both systems; it simply returns an empty mapping
    when the metadata files do not exist.
    """
    candidates: list[Path] = []
    current = out_path.parent
    for _ in range(5):
        if current == task_root or task_root not in current.parents and current != task_root:
            break
        candidates.extend([current / "job_state.json", current / "remote_bundle_manifest.json", current / "execution_receipt.json"])
        current = current.parent
    for path in candidates:
        if not path.is_file():
            continue
        try:
            obj = json.loads(read_text(path, 300_000))
        except (json.JSONDecodeError, OSError):
            continue
        if not isinstance(obj, dict):
            continue
        input_relpath = str(obj.get("input_relpath", "") or "")
        if input_relpath:
            return {
                "metadata_file": str(path.relative_to(task_root)),
                "input_relpath": input_relpath,
                "job_id": str(obj.get("job_id", "") or ""),
                "run_id": str(obj.get("run_id", "") or ""),
            }
    return {}


def infer_molecule_id(out_path: Path, task_root: Path, inp_path: Path | None, input_facts: dict[str, str]) -> tuple[str, dict]:
    metadata = nearby_job_metadata(out_path, task_root)
    input_relpath = str(metadata.get("input_relpath", "") or "")
    if input_relpath:
        stem = Path(input_relpath).stem
        if stem.lower() not in {"orca", "input"} and not re.fullmatch(r"candidate_\d+", stem, re.I):
            return stem, metadata
    xyz_source = str(input_facts.get("xyz_source", "") or "")
    if xyz_source:
        stem = Path(xyz_source).stem
        if stem.lower() not in {"orca", "input"} and not re.fullmatch(r"candidate_\d+", stem, re.I):
            return stem, metadata
    if inp_path and inp_path.stem.lower() not in {"orca", "input"} and not re.fullmatch(r"candidate_\d+", inp_path.stem, re.I):
        return inp_path.stem, metadata
    # Traditional UQE folders often encode the molecule/job identity in the parent directory.
    for parent in out_path.parents:
        if parent == task_root:
            break
        name = parent.name
        if name.lower() not in {"downloaded", "raw", "output_files", "calculations", "output"} and not name.lower().startswith(("job_", "sub_")):
            if re.search(r"[A-Za-z]", name) and name.lower() not in {"artifacts", "remote", "submissions", "jobs"}:
                return name, metadata
    return inp_path.stem if inp_path else out_path.stem, metadata


def build_record(task_root: Path, out_path: Path, digest: str) -> dict:
    out_text = read_text(out_path)
    inp_path = resolve_input(out_path, task_root)
    inp_text = read_text(inp_path) if inp_path and inp_path.is_file() else ""

    states, s1, t1, gap = parse_states(out_text)
    p2_rows = parse_fosc_p2_table(out_text)
    p2_value, p2_state, p2_line = s1_fosc_p2(p2_rows)
    homo, lumo, orbital_gap = parse_frontier_orbitals(out_text)
    coordinates = parse_final_coordinates(out_text)
    charges = {scheme: parse_charge_table(out_text, scheme) for scheme in ("mulliken", "loewdin", "hirshfeld")}
    input_facts = parse_input(inp_text)

    initial_coordinates = parse_input_coordinates(inp_text)
    xyz_path = resolve_xyz(task_root, inp_path, input_facts.get("xyz_source", ""))
    if not initial_coordinates and xyz_path:
        initial_coordinates = parse_xyz_coordinates(read_text(xyz_path))

    molecule_id, job_metadata = infer_molecule_id(out_path, task_root, inp_path, input_facts)
    source_job_id = str(job_metadata.get("job_id", "") or "") or out_path.parent.name
    submitted_input = str(input_facts.get("xyz_source", "") or "") or str(job_metadata.get("input_relpath", "") or "")

    return {
        "record_id": f"raw_{digest[:12]}",
        "source_job_id": source_job_id,
        "source_output": str(out_path.relative_to(task_root)),
        "input_file": str(inp_path.relative_to(task_root)) if inp_path else "",
        "output_file": str(out_path.relative_to(task_root)),
        "exit_code": read_exit_code(out_path),
        **input_facts,
        "normal_termination": "ORCA TERMINATED NORMALLY" in out_text.upper(),
        "scf_converged": bool(re.search(r"SCF CONVERGED|SCF CONVERGENCE", out_text, re.I)),
        "optimization_converged": bool(re.search(r"OPTIMIZATION RUN DONE|THE OPTIMIZATION HAS CONVERGED", out_text, re.I)),
        "frequency_present": "VIBRATIONAL FREQUENCIES" in out_text.upper(),
        "imaginary_frequency_count_lt_minus20": imaginary_frequency_count(out_text),
        "final_energy_eh": last(FACT_PATTERNS["final_energy_eh"], out_text),
        "enthalpy_eh": last(FACT_PATTERNS["enthalpy_eh"], out_text),
        "gibbs_eh": last(FACT_PATTERNS["gibbs_eh"], out_text),
        "dipole_debye": last(FACT_PATTERNS["dipole_debye"], out_text),
        "point_group": last(FACT_PATTERNS["point_group"], out_text),
        "submitted_input": submitted_input,
        "source_input_relpath": str(job_metadata.get("input_relpath", "") or ""),
        "source_metadata_file": str(job_metadata.get("metadata_file", "") or ""),
        "molecule_id": molecule_id,
        "final_coordinate_count": len(coordinates),
        "final_formula": formula_from_coordinates(coordinates),
        "final_coordinates": coordinates,
        "geometry_comparison": geometry_comparison(initial_coordinates, coordinates),
        "has_mo_table": "ORBITAL ENERGIES" in out_text.upper(),
        "homo_eV": homo,
        "lumo_eV": lumo,
        "homo_lumo_gap_eV": orbital_gap,
        "has_mulliken": "MULLIKEN ATOMIC CHARGES" in out_text.upper(),
        "has_loewdin": "LOEWDIN ATOMIC CHARGES" in out_text.upper(),
        "has_hirshfeld": "HIRSHFELD" in out_text.upper(),
        "charge_tables": charges,
        "excited_state_count": len(states),
        "singlet_state_count": sum(row["multiplicity"] == 1 for row in states),
        "triplet_state_count": sum(row["multiplicity"] == 3 for row in states),
        "s1_eV": s1,
        "t1_eV": t1,
        "s1_minus_t1_eV": gap,
        "has_fosc_p2_table": "fosc(P2)" in out_text,
        "s1_fosc_p2": p2_value,
        "s1_fosc_p2_state": p2_state,
        "s1_fosc_p2_source_line": p2_line,
        "fosc_p2_rows": p2_rows,
        "has_fosc_d2_table": "fosc(D2)" in out_text,
    }


def direct_orca_records(task_root: Path) -> list[dict]:
    by_digest: dict[str, list[Path]] = {}
    for path in sorted(task_root.rglob("*.out"), key=lambda p: p.as_posix().lower()):
        if not path.is_file() or not looks_like_orca_output(path):
            continue
        digest = sha256_bytes(path)
        by_digest.setdefault(digest, []).append(path)

    records = []
    for digest, paths in sorted(by_digest.items()):
        chosen = choose_best_duplicate(paths, task_root)
        records.append(build_record(task_root, chosen, digest))
    return records


def discover_uqe(root: Path) -> list[tuple[str, int, Path]]:
    rows: list[tuple[str, int, Path]] = []
    for qid, top_name in TASK_DIR_HINTS.items():
        top = root / top_name
        if not top.is_dir():
            continue
        for path in top.iterdir():
            if not path.is_dir():
                continue
            match = UQE_RUN_RE.search(path.name)
            if not match:
                continue
            task_id = f"UQE{2 * (int(qid[1:]) - 1) + int(match.group('level')):02d}"
            rows.append((task_id, int(match.group("run")), path))
    return sorted(rows, key=lambda row: (row[0], row[1]))


def discover_oc(root: Path, num_runs: int) -> list[tuple[str, int, Path]]:
    rows: list[tuple[str, int, Path]] = []
    for physical_run in range(1, num_runs + 1):
        run_root = root / f"run{physical_run}"
        if not run_root.is_dir():
            raise FileNotFoundError(f"Missing OC physical run directory: {run_root}")
        for task_dir in run_root.iterdir():
            if not task_dir.is_dir():
                continue
            match = OC_TASK_RE.fullmatch(task_dir.name)
            if not match:
                continue
            rows.append((f"UQE{int(match.group('n')) if match.group('n') else 2 * (int(match.group('q')) - 1) + int(match.group('level')):02d}", physical_run, task_dir))
    return sorted(rows, key=lambda row: (row[1], row[0]))


def write_one(task_id: str, source_run: int, task_root: Path, target: Path, system: str) -> dict:
    target.mkdir(parents=True, exist_ok=True)
    records = direct_orca_records(task_root)
    # common_v3: identical high-recall collectors for both systems. Missing artifact
    # types simply produce zero hits; no system-specific scoring rule is introduced.
    sessions = session_hits(task_root, max_hits=160)
    artifacts = other_artifact_hits(task_root, max_hits=160)
    final_results = final_result_hits(task_root, max_hits=3)
    dense_reports = dense_report_hits(task_root, max_hits=4)
    derived_results = derived_result_hits(task_root, task_id, max_hits=6)
    delivery = delivery_coverage_summary(task_root)

    write_csv(target / "01_unique_orca_records.csv", records)
    (target / "02_unique_orca_records.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    (target / "02b_best_final_records.json").write_text(
        json.dumps(best_final_records(records), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "03_session_evidence.json").write_text(
        json.dumps(sessions, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "04_artifact_evidence.json").write_text(
        json.dumps(artifacts, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "05_final_result_candidates.json").write_text(
        json.dumps(final_results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "06_dense_report_candidates.json").write_text(
        json.dumps(dense_reports, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "07_derived_result_tables.json").write_text(
        json.dumps(derived_results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "08_delivery_coverage.json").write_text(
        json.dumps(delivery, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (target / "00_task_evidence.md").write_text(render_report(task_id, records, sessions, artifacts), encoding="utf-8")
    (target / "00_compact_direct_evidence.md").write_text(
        render_compact(task_id, records, sessions, artifacts, final_results, dense_reports, derived_results, delivery), encoding="utf-8"
    )
    return {
        "system": system,
        "task_id": task_id,
        "source_run": source_run,
        "source": str(task_root),
        "unique_orca_records": len(records),
        "canonical_targets": len(best_final_records(records)),
        "normal_termination": sum(bool(row.get("normal_termination")) for row in records),
        "session_hits": len(sessions),
        "artifact_hits": len(artifacts),
        "final_result_hits": len(final_results),
        "dense_report_hits": len(dense_reports),
        "derived_result_hits": len(derived_results),
        "report_sections": int(delivery.get("max_report_sections_in_single_message", 0)),
        "image_files": int(delivery.get("image_count", 0)),
        "evidence_report": str(target / "00_task_evidence.md"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Common deterministic raw-ORCA extractor for both UQE-best5 and OC runs."
    )
    parser.add_argument("--system", required=True, choices=("UQE", "OC"))
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--out-root", type=Path, required=True)
    parser.add_argument("--num-runs", type=int, default=5, help="OC only: number of physical run directories.")
    parser.add_argument("--expected-runs-per-task", type=int, default=5, help="UQE only: selected runs per task.")
    args = parser.parse_args()

    root = args.root.resolve()
    out_root = args.out_root.resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    manifest: list[dict] = []

    if args.system == "UQE":
        sources = discover_uqe(root)
        by_task: dict[str, list[tuple[str, int, Path]]] = {}
        for row in sources:
            by_task.setdefault(row[0], []).append(row)
        expected_tasks = {f"UQE{2 * (q - 1) + level:02d}" for q in range(1, 7) for level in (1, 2)}
        if set(by_task) != expected_tasks:
            missing = sorted(expected_tasks - set(by_task))
            extra = sorted(set(by_task) - expected_tasks)
            raise RuntimeError(f"UQE task discovery mismatch. missing={missing}, extra={extra}")
        for task_id in sorted(expected_tasks):
            rows = by_task[task_id]
            if len(rows) != args.expected_runs_per_task:
                raise RuntimeError(
                    f"{task_id}: expected {args.expected_runs_per_task} selected UQE runs, found {len(rows)}"
                )
            for _, run_id, task_root in rows:
                manifest.append(write_one(task_id, run_id, task_root, out_root / task_id / f"run_{run_id}", "UQE"))
    else:
        sources = discover_oc(root, args.num_runs)
        expected = args.num_runs * 12
        if len(sources) != expected:
            raise RuntimeError(f"OC: expected {expected} run-task directories, found {len(sources)}")
        for task_id, physical_run, task_root in sources:
            manifest.append(
                write_one(task_id, physical_run, task_root, out_root / f"run{physical_run}" / task_id, "OC")
            )

    with (out_root / "extraction_manifest.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(manifest[0]))
        writer.writeheader()
        writer.writerows(manifest)
    print(f"common extractor: {args.system} extracted {len(manifest)} task-runs to {out_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
