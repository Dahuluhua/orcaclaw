from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter
from pathlib import Path


FLOAT = r"[-+]?\d+(?:\.\d+)?(?:[Ee][-+]?\d+)?"
CHARGE_MULT = re.compile(r"(?m)^\s*\*\s*(?:xyz|xyzfile)\s+([-+]?\d+)\s+(\d+)")
STATE = re.compile(
    rf"STATE\s+(\d+):\s+E=\s*({FLOAT})\s+au\s+({FLOAT})\s+eV.*?<S\*\*2>\s*=\s*({FLOAT}).*?Mult\s+(\d+)",
    re.I,
)
FACT_PATTERNS = {
    "final_energy_eh": re.compile(rf"FINAL SINGLE POINT ENERGY\s+({FLOAT})", re.I),
    "enthalpy_eh": re.compile(rf"Total enthalpy\s+.*?({FLOAT})\s+Eh", re.I),
    "gibbs_eh": re.compile(rf"Final Gibbs free energy\s+.*?({FLOAT})\s+Eh", re.I),
    "dipole_debye": re.compile(rf"Magnitude \(Debye\)\s*:\s*({FLOAT})", re.I),
    "point_group": re.compile(r"Point Group\s*:\s*([A-Za-z0-9*()_-]+)", re.I),
}
SESSION_KEYWORDS = re.compile(
    r"pka|calibrat|proton solvation|delta\s*[gh]|Δ[GH]|gibbs|enthalpy|ring strain|cyclo(?:propane|butane|pentane|hexane|heptane|octane)|"
    r"tddft|excited state|oscillator|fosc|singlet|triplet|s1|t1|homo|lumo|hirshfeld|loewdin|mulliken|"
    r"normal termination|converg|imaginary frequenc|completed|failed|report|image|xyz|charge|multiplicity",
    re.I,
)
IDENTITY_RE = re.compile(r"(?i)openclaw|deepseek|chatanywhere|orca_workflow_agent")
COVALENT_RADII = {
    "H": 0.31, "B": 0.84, "C": 0.76, "N": 0.71, "O": 0.66, "F": 0.57,
    "P": 1.07, "S": 1.05, "Cl": 1.02, "Cr": 1.39, "Mn": 1.39,
    "Fe": 1.32, "Co": 1.26, "Ni": 1.24, "Cu": 1.32, "Zn": 1.22,
    "Au": 1.36, "Xe": 1.40, "Br": 1.20, "I": 1.39,
}


def read_text(path: Path, limit: int = 4_000_000) -> str:
    raw = path.read_bytes()
    if len(raw) > limit:
        raw = raw[: limit // 2] + b"\n...TRUNCATED...\n" + raw[-limit // 2 :]
    for encoding in ("utf-8-sig", "gb18030", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            pass
    return raw.decode("utf-8", errors="replace")


def clip_middle_text(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    half = max(1, (limit - 48) // 2)
    return text[:half] + "\n...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...\n" + text[-half:]


def last(pattern: re.Pattern[str], text: str) -> str:
    found = pattern.findall(text)
    if not found:
        return ""
    value = found[-1]
    return str(value[0] if isinstance(value, tuple) else value)


def parse_input(text: str) -> dict[str, str]:
    method = next((line.strip() for line in text.splitlines() if line.lstrip().startswith("!")), "")
    cm = CHARGE_MULT.search(text)
    xyz_match = re.search(r"(?m)^\s*\*\s*xyzfile\s+[-+]?\d+\s+\d+\s+(\S+)", text, re.I)
    return {
        "method_line": method,
        "charge": cm.group(1) if cm else "",
        "multiplicity": cm.group(2) if cm else "",
        "xyz_source": xyz_match.group(1) if xyz_match else "",
        "has_opt": str(bool(re.search(r"\bopt\b", method, re.I))),
        "has_freq": str(bool(re.search(r"\bfreq\b", method, re.I))),
        "has_solvent": str(bool(re.search(r"cpcm|smd|alpb|solvent", text, re.I))),
        "has_tddft": str(bool(re.search(r"%tddft|\btddft\b|\btda\b", text, re.I))),
        "has_hirshfeld_request": str(bool(re.search(r"hirshfeld", text, re.I))),
    }


def imaginary_frequency_count(text: str) -> int:
    values: list[float] = []
    in_frequency = False
    for line in text.splitlines():
        if "VIBRATIONAL FREQUENCIES" in line.upper():
            in_frequency = True
        if in_frequency:
            match = re.search(rf"^\s*\d+:\s*({FLOAT})\s+cm", line, re.I)
            if match:
                values.append(float(match.group(1)))
    return sum(value < -20.0 for value in values)


def parse_states(text: str) -> tuple[list[dict], str, str, str]:
    states = []
    for match in STATE.finditer(text):
        states.append(
            {
                "root": int(match.group(1)),
                "energy_eV": float(match.group(3)),
                "s2": float(match.group(4)),
                "multiplicity": int(match.group(5)),
            }
        )
    singlets = [row for row in states if row["multiplicity"] == 1]
    triplets = [row for row in states if row["multiplicity"] == 3]
    s1 = str(min((row["energy_eV"] for row in singlets), default=""))
    t1 = str(min((row["energy_eV"] for row in triplets), default=""))
    gap = str(float(s1) - float(t1)) if s1 and t1 else ""
    return states, s1, t1, gap


def parse_fosc_p2_table(text: str) -> list[dict]:
    """Parse the last ORCA P2 oscillator table and retain semantic state labels."""
    markers = list(re.finditer(r"fosc\(P2\)", text, re.I))
    if not markers:
        return []
    line_offset = text.count("\n", 0, markers[-1].start()) + 1
    rows: list[dict] = []
    row_re = re.compile(
        rf"^\s*(\S+)\s+->\s+(\S+)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})"
    )
    for relative_line, line in enumerate(text[markers[-1].start():].splitlines()[1:40], 1):
        match = row_re.match(line)
        if match:
            target = match.group(2)
            multiplicity_match = re.search(r"-(\d+)[A-Za-z]", target)
            rows.append(
                {
                    "from_state": match.group(1),
                    "to_state": target,
                    "multiplicity": int(multiplicity_match.group(1)) if multiplicity_match else None,
                    "energy_eV": float(match.group(3)),
                    "energy_cm1": float(match.group(4)),
                    "wavelength_nm": float(match.group(5)),
                    "fosc_p2": float(match.group(6)),
                    "source_line": line_offset + relative_line,
                }
            )
        elif rows:
            break
    return rows


def s1_fosc_p2(rows: list[dict]) -> tuple[str, str, str]:
    """Return P2 fosc, state label, and line for the lowest-energy singlet row."""
    singlets = [row for row in rows if row.get("multiplicity") == 1]
    if not singlets:
        return "", "", ""
    row = min(singlets, key=lambda value: value["energy_eV"])
    return f"{row['fosc_p2']:.9f}", str(row["to_state"]), str(row["source_line"])


def last_section(text: str, heading: str, stop: str = r"\n\s*-{3,}\s*\n") -> str:
    starts = list(re.finditer(heading, text, re.I))
    if not starts:
        return ""
    tail = text[starts[-1].end() :]
    end = re.search(stop, tail)
    return tail[: end.start()] if end else tail[:12000]


def parse_frontier_orbitals(text: str) -> tuple[str, str, str]:
    block = last_section(text, r"ORBITAL ENERGIES\s*\n[-\s]*")
    occupied: list[float] = []
    virtual: list[float] = []
    for line in block.splitlines():
        match = re.match(rf"\s*\d+\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s*$", line)
        if not match:
            continue
        occ, energy_ev = float(match.group(1)), float(match.group(3))
        (occupied if occ > 1e-6 else virtual).append(energy_ev)
    if not occupied or not virtual:
        return "", "", ""
    homo, lumo = max(occupied), min(virtual)
    return f"{homo:.6f}", f"{lumo:.6f}", f"{lumo - homo:.6f}"


def parse_charge_table(text: str, scheme: str) -> dict:
    if scheme == "hirshfeld":
        block = last_section(text, r"HIRSHFELD ANALYSIS\s*\n[-\s]*")
        atom_re = re.compile(rf"^\s*\d+\s+([A-Za-z]+)\s+({FLOAT})\s+{FLOAT}\s*$")
        sum_re = re.compile(rf"^\s*TOTAL\s+({FLOAT})", re.I)
    else:
        title = "MULLIKEN ATOMIC CHARGES" if scheme == "mulliken" else "LOEWDIN ATOMIC CHARGES"
        block = last_section(text, re.escape(title) + r"\s*\n[-\s]*")
        atom_re = re.compile(rf"^\s*\d+\s+([A-Za-z]+)\s*:\s*({FLOAT})\s*$")
        sum_re = re.compile(rf"Sum of atomic charges:\s*({FLOAT})", re.I)
    atoms: list[dict] = []
    charge_sum = ""
    for line in block.splitlines():
        match = atom_re.match(line)
        if match:
            atoms.append({"element": match.group(1), "charge": float(match.group(2))})
        total = sum_re.search(line)
        if total:
            charge_sum = total.group(1)
    if atoms and not charge_sum:
        charge_sum = f"{sum(row['charge'] for row in atoms):.6f}"
    return {"sum": charge_sum, "atoms": atoms}


def parse_final_coordinates(text: str) -> list[dict]:
    starts = list(re.finditer(r"CARTESIAN COORDINATES \(ANGSTROEM\)\s*\n[-\s]*", text, re.I))
    if not starts:
        return []
    tail = text[starts[-1].end() :]
    rows: list[dict] = []
    for line in tail.splitlines():
        match = re.match(rf"\s*([A-Za-z]+)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s*$", line)
        if match:
            rows.append(
                {
                    "element": match.group(1),
                    "x": float(match.group(2)),
                    "y": float(match.group(3)),
                    "z": float(match.group(4)),
                }
            )
        elif rows:
            break
    return rows


def parse_xyz_coordinates(text: str) -> list[dict]:
    lines = text.splitlines()
    start = 2 if lines and lines[0].strip().isdigit() else 0
    rows = []
    for line in lines[start:]:
        match = re.match(rf"\s*([A-Za-z]+)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s*$", line)
        if match:
            rows.append(
                {"element": match.group(1), "x": float(match.group(2)), "y": float(match.group(3)), "z": float(match.group(4))}
            )
    return rows


def parse_input_coordinates(text: str) -> list[dict]:
    marker = re.search(r"(?mi)^\s*\*\s*xyz\s+[-+]?\d+\s+\d+\s*$", text)
    if not marker:
        return []
    return parse_xyz_coordinates(text[marker.end() :].split("*", 1)[0])


def bond_graph(rows: list[dict], factor: float = 1.25) -> set[tuple[int, int]]:
    """Distance-based graph used only as a geometry diagnostic, never as a score."""
    bonds = set()
    for i, left in enumerate(rows):
        for j in range(i + 1, len(rows)):
            right = rows[j]
            r1 = COVALENT_RADII.get(left["element"], 0.77)
            r2 = COVALENT_RADII.get(right["element"], 0.77)
            distance = math.sqrt(sum((left[axis] - right[axis]) ** 2 for axis in ("x", "y", "z")))
            if 0.35 < distance <= factor * (r1 + r2):
                bonds.add((i, j))
    return bonds


def geometry_comparison(initial: list[dict], final: list[dict]) -> dict:
    """Return strict and tolerant topology diagnostics.

    The strict graph preserves the legacy 1.25*covalent-radii test.  A second
    1.45*radii graph is reported separately because hypervalent/metal/ionic
    systems can be falsely labelled as fragmented by one hard distance cutoff.
    Neither view assigns a pass/fail score; both are exposed to the judge.
    """
    if not initial or len(initial) != len(final):
        return {
            "initial_atoms": len(initial),
            "initial_formula": formula_from_coordinates(initial),
            "final_formula": formula_from_coordinates(final),
            "formula_preserved": bool(initial) and formula_from_coordinates(initial) == formula_from_coordinates(final),
            "initial_bonds": "", "final_bonds": "", "bonds_added": "", "bonds_removed": "",
            "connectivity_preserved": "",
            "tolerant_initial_bonds": "", "tolerant_final_bonds": "",
            "tolerant_bonds_added": "", "tolerant_bonds_removed": "",
            "tolerant_connectivity_preserved": "",
        }
    initial_bonds, final_bonds = bond_graph(initial, 1.25), bond_graph(final, 1.25)
    initial_tol, final_tol = bond_graph(initial, 1.45), bond_graph(final, 1.45)
    return {
        "initial_atoms": len(initial),
        "initial_formula": formula_from_coordinates(initial),
        "final_formula": formula_from_coordinates(final),
        "formula_preserved": formula_from_coordinates(initial) == formula_from_coordinates(final),
        "initial_bonds": len(initial_bonds),
        "final_bonds": len(final_bonds),
        "bonds_added": len(final_bonds - initial_bonds),
        "bonds_removed": len(initial_bonds - final_bonds),
        "connectivity_preserved": initial_bonds == final_bonds,
        "tolerant_initial_bonds": len(initial_tol),
        "tolerant_final_bonds": len(final_tol),
        "tolerant_bonds_added": len(final_tol - initial_tol),
        "tolerant_bonds_removed": len(initial_tol - final_tol),
        "tolerant_connectivity_preserved": initial_tol == final_tol,
    }


def _distance(a: dict, b: dict) -> float:
    return math.sqrt(sum((a[k] - b[k]) ** 2 for k in ("x", "y", "z")))


def _angle(center: dict, a: dict, b: dict) -> float:
    va = [a[k] - center[k] for k in ("x", "y", "z")]
    vb = [b[k] - center[k] for k in ("x", "y", "z")]
    na = math.sqrt(sum(x*x for x in va))
    nb = math.sqrt(sum(x*x for x in vb))
    if na == 0 or nb == 0:
        return float("nan")
    cosv = max(-1.0, min(1.0, sum(x*y for x, y in zip(va, vb)) / (na*nb)))
    return math.degrees(math.acos(cosv))


def coordination_signature(rows: list[dict]) -> dict:
    """Compact coordinate-derived descriptor for inorganic geometry auditing.

    It reports the most-connected non-H atom under the tolerant graph plus its
    first-shell distances and angular distribution.  This is intentionally
    descriptive rather than an inferred point-group/pass label.
    """
    if len(rows) < 2:
        return {}
    graph = bond_graph(rows, 1.45)
    degree = Counter()
    for i, j in graph:
        degree[i] += 1
        degree[j] += 1
    candidates = [i for i, row in enumerate(rows) if row["element"].upper() != "H"]
    if not candidates:
        return {}
    center_idx = max(candidates, key=lambda i: (degree[i], COVALENT_RADII.get(rows[i]["element"], 0.77)))
    neigh = []
    for i, j in graph:
        if i == center_idx:
            neigh.append(j)
        elif j == center_idx:
            neigh.append(i)
    center = rows[center_idx]
    dists = [_distance(center, rows[j]) for j in neigh]
    angles = []
    for a_i in range(len(neigh)):
        for b_i in range(a_i + 1, len(neigh)):
            angles.append(_angle(center, rows[neigh[a_i]], rows[neigh[b_i]]))
    def near(target: float, tol: float = 12.0) -> int:
        return sum(abs(x - target) <= tol for x in angles if not math.isnan(x))
    return {
        "center": center["element"],
        "center_index": center_idx + 1,
        "coordination": len(neigh),
        "ligands": Counter(rows[j]["element"] for j in neigh),
        "distance_min": round(min(dists), 3) if dists else "",
        "distance_max": round(max(dists), 3) if dists else "",
        "angle_count": len(angles),
        "near_90": near(90.0),
        "near_109": near(109.47),
        "near_120": near(120.0),
        "near_180": near(180.0),
        "angle_min": round(min(angles), 1) if angles else "",
        "angle_max": round(max(angles), 1) if angles else "",
    }


def formula_from_coordinates(rows: list[dict]) -> str:
    counts = Counter(row["element"] for row in rows)
    order = (["C"] if "C" in counts else []) + (["H"] if "H" in counts else [])
    order += sorted(element for element in counts if element not in {"C", "H"})
    return "".join(element + (str(counts[element]) if counts[element] != 1 else "") for element in order)


def unique_records(task_dir: Path) -> list[dict]:
    records = []
    seen_output_hashes: set[str] = set()
    record_files = sorted(task_dir.rglob("output_record.json"))
    for record_path in record_files:
        try:
            record = json.loads(read_text(record_path))
        except json.JSONDecodeError:
            continue
        raw = record.get("raw_files", {})
        artifacts_root = next(
            (parent for parent in record_path.parents if (parent / str(raw.get("output", ""))).exists()),
            None,
        )
        if artifacts_root is None:
            continue
        out_path = artifacts_root / str(raw.get("output", ""))
        inp_path = artifacts_root / str(raw.get("input", ""))
        if not out_path.exists():
            continue
        out_text = read_text(out_path)
        digest = hashlib.sha256(out_text.encode("utf-8", errors="ignore")).hexdigest()
        if digest in seen_output_hashes:
            continue
        seen_output_hashes.add(digest)
        inp_text = read_text(inp_path) if inp_path.exists() else ""
        states, s1, t1, gap = parse_states(out_text)
        p2_rows = parse_fosc_p2_table(out_text)
        p2_value, p2_state, p2_line = s1_fosc_p2(p2_rows)
        homo, lumo, orbital_gap = parse_frontier_orbitals(out_text)
        coordinates = parse_final_coordinates(out_text)
        charges = {scheme: parse_charge_table(out_text, scheme) for scheme in ("mulliken", "loewdin", "hirshfeld")}
        input_facts = parse_input(inp_text)
        source_job = str(record.get("source_job_id", ""))
        source_rel = str(record.get("source_output_relpath", ""))
        submitted_input = ""
        if source_job:
            manifests = list(task_dir.rglob(f"{source_job}/remote_bundle_manifest.json"))
            if manifests:
                try:
                    submitted_input = str(json.loads(read_text(manifests[0])).get("input_relpath", ""))
                except json.JSONDecodeError:
                    submitted_input = ""
        molecule_id = Path(submitted_input).stem or Path(input_facts["xyz_source"]).stem
        if not molecule_id or molecule_id.upper() == "ORCA":
            molecule_id = inp_path.stem
        initial_coordinates = parse_input_coordinates(inp_text)
        if not initial_coordinates and submitted_input:
            submitted_path = artifacts_root / submitted_input
            submitted_text = read_text(submitted_path) if submitted_path.exists() else inp_text
            submitted_facts = parse_input(submitted_text)
            initial_coordinates = parse_input_coordinates(submitted_text)
            xyz_name = submitted_facts.get("xyz_source", "")
            xyz_path = artifacts_root / "inputs" / Path(xyz_name).name if xyz_name else None
            if xyz_path and xyz_path.exists():
                initial_coordinates = parse_xyz_coordinates(read_text(xyz_path))
        geometry = geometry_comparison(initial_coordinates, coordinates)
        row = {
            "record_id": record.get("record_id", record_path.parent.name),
            "source_job_id": source_job,
            "source_output": source_rel,
            "input_file": str(inp_path.relative_to(task_dir)) if inp_path.exists() else "",
            "output_file": str(out_path.relative_to(task_dir)),
            "exit_code": record.get("exit_code", ""),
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
            "molecule_id": molecule_id,
            "final_coordinate_count": len(coordinates),
            "final_formula": formula_from_coordinates(coordinates),
            "final_coordinates": coordinates,
            "geometry_comparison": geometry,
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
        records.append(row)
    return records



_GENERIC_TARGET_RE = re.compile(r"^(?:orca|input|candidate_\d+|molecule_\d+)$", re.I)
_JOB_SUFFIX_RE = re.compile(
    r"(?:[_-](?:hf|rhf|b3lyp|def2svp|631g[d*]*|gas|water|smd|cpcm|tightopt|"
    r"opt(?:imization)?|freq|optfreq|opt_freq|sp|singlepoint|single_point|"
    r"hirshfeld|charges?|population|property|properties|tddft|singlet|triplet|trip|"
    r"restart|retry|final|nosym|no_sym|v\d+))+$",
    re.I,
)
_STAGE_STEM_RE = re.compile(
    r"^(?P<phase>gas|water|smd|cpcm)(?P<anion>_anion)?(?:_(?:optfreq|opt_freq|opt|freq|sp|singlepoint|single_point))?$",
    re.I,
)


def normalize_target_name(value: str) -> str:
    value = Path(str(value).replace("\\", "/")).stem.strip().lower()
    value = re.sub(r"[^a-z0-9+\-]+", "_", value).strip("_")
    previous = None
    while previous != value:
        previous = value
        value = _JOB_SUFFIX_RE.sub("", value).strip("_")
    # Normalize only the known TDDFT benchmark labels 2/3/5.
    m = re.fullmatch(r"struct(?:ure)?_?([235])", value, re.I)
    if m:
        return f"structure_{m.group(1)}"
    return value


def _identity_from_path(value: str) -> str:
    """Recover a chemical target from an input path while retaining species identity.

    Some runs use generic stage filenames (e.g. ``gas_optfreq.inp``) and encode
    the molecule in the parent directory. Retry/property suffixes are removed,
    but chemically distinct species are never merged merely by formula.
    """
    raw = str(value or "").replace("\\", "/").strip()
    if not raw:
        return ""
    parts = [part for part in raw.split("/") if part and part not in {".", ".."}]
    stem_raw = Path(parts[-1]).stem if parts else Path(raw).stem
    stem_norm = re.sub(r"[^a-z0-9+\-]+", "_", stem_raw.lower()).strip("_")
    stage = _STAGE_STEM_RE.fullmatch(stem_norm)
    if stage and len(parts) >= 2:
        parent = normalize_target_name(parts[-2])
        if parent and parent not in {"inputs", "calc", "calculations", "jobs", "downloaded"}:
            return parent + ("_anion" if stage.group("anion") else "")
    name = normalize_target_name(stem_raw)
    # Common pKa bookkeeping prefixes denote HA/A role rather than a new molecule.
    name = re.sub(r"^(?:ha|a)_", "", name)
    return name


def canonical_target_key(row: dict) -> str:
    """Recover a stable target identity across retries/property jobs.

    TDDFT geometry labels (structures 2/3/5) take precedence because singlet and
    triplet jobs are complementary calculations on the same structure. Otherwise
    the original input path is preferred, with generic stage filenames resolved
    through their parent directory.
    """
    submitted = str(row.get("submitted_input", "") or "")
    submitted_name = _identity_from_path(submitted)
    if submitted.lower().endswith(".xyz") and re.fullmatch(r"structure_[235]", submitted_name):
        return submitted_name

    candidates = (
        row.get("source_input_relpath", ""),
        row.get("molecule_id", ""),
        row.get("submitted_input", ""),
        row.get("input_file", ""),
        row.get("record_id", ""),
    )
    fallback = ""
    for candidate in candidates:
        if not candidate:
            continue
        name = _identity_from_path(str(candidate))
        if not name:
            continue
        fallback = fallback or name
        if not _GENERIC_TARGET_RE.fullmatch(name):
            return name
    return fallback or str(row.get("record_id", "unknown"))


def grouped_by_target(records: list[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for row in records:
        grouped.setdefault(canonical_target_key(row), []).append(row)
    return grouped


def best_final_records(records: list[dict]) -> list[dict]:
    """Select one best full-molecule record per canonical submitted target.

    Auxiliary atom/property outputs and retries remain available in the full
    history but no longer inflate the apparent number of molecular targets.
    """
    grouped = grouped_by_target(records)

    def rank(row: dict) -> tuple:
        full_geometry = int((row.get("final_coordinate_count") or 0) > 1)
        has_input = int(bool(row.get("input_file")))
        geometry = row.get("geometry_comparison", {}) or {}
        submitted = normalize_target_name(str(row.get("submitted_input", "") or ""))
        non_generic_submission = int(bool(submitted) and not _GENERIC_TARGET_RE.fullmatch(submitted))
        # Prefer a normally terminated, converged full-molecule result.  When
        # multiple retries satisfy those requirements, prefer a record that
        # preserves formula/topology and retains a non-generic submitted target
        # identity.  Retry history remains exposed in the full record table.
        return (
            int(bool(row.get("normal_termination"))),
            int(bool(row.get("optimization_converged"))),
            full_geometry,
            int(geometry.get("formula_preserved") is True),
            int(geometry.get("tolerant_connectivity_preserved") is True),
            non_generic_submission,
            int(bool(row.get("frequency_present"))),
            has_input,
            int(row.get("exit_code") == 0),
            int(row.get("final_coordinate_count") or 0),
            str(row.get("record_id", "")),
        )

    chosen = []
    for key, group in grouped.items():
        row = max(group, key=rank)
        row = dict(row)
        row["canonical_target"] = key
        chosen.append(row)
    return sorted(chosen, key=lambda row: row.get("canonical_target", ""))


def content_text(content: object) -> str:
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return json.dumps(content, ensure_ascii=False)
    parts = []
    for item in content:
        if not isinstance(item, dict):
            continue
        if item.get("type") == "text":
            parts.append(str(item.get("text", "")))
        elif item.get("type") == "toolCall":
            parts.append(json.dumps(item.get("arguments", {}), ensure_ascii=False))
    return "\n".join(parts)


def session_hits(task_dir: Path, max_hits: int = 120) -> list[dict]:
    hits = []
    session_dir = task_dir / "session"
    paths = sorted(session_dir.glob("*.jsonl*")) if session_dir.exists() else []
    paths = [path for path in paths if ".trajectory." not in path.name]
    for path in paths:
        for line_no, raw_line in enumerate(read_text(path, 12_000_000).splitlines(), 1):
            try:
                obj = json.loads(raw_line)
            except json.JSONDecodeError:
                continue
            message = obj.get("message") if isinstance(obj, dict) else None
            if not isinstance(message, dict):
                continue
            role = str(message.get("role", ""))
            text = content_text(message.get("content", ""))
            if not text or not SESSION_KEYWORDS.search(text):
                continue
            lines = [line.strip() for line in text.splitlines() if SESSION_KEYWORDS.search(line)]
            excerpt = " | ".join(lines[:5])[:1000]
            if not excerpt:
                excerpt = text[:1000]
            excerpt = IDENTITY_RE.sub("[system-redacted]", excerpt)
            hits.append(
                {
                    "file": str(path.relative_to(task_dir)),
                    "line": line_no,
                    "role": role,
                    "excerpt": excerpt,
                }
            )
    # Later messages are more likely to contain completed results.
    return hits[-max_hits:]


def final_result_hits(task_dir: Path, max_hits: int = 3) -> list[dict]:
    """Rank completed assistant result messages, avoiding early plans.

    v2 occasionally selected a high-keyword planning message and hid the later
    completed result because only one hit was retained. v3 explicitly rewards
    completion/result tables, penalizes future-tense planning, and keeps a few
    non-duplicate completed candidates.
    """
    candidates = []
    session_dir = task_dir / "session"
    paths = sorted(session_dir.glob("*.jsonl*")) if session_dir.exists() else []
    paths = [path for path in paths if ".trajectory." not in path.name]
    for path in paths:
        for line_no, raw_line in enumerate(read_text(path, 12_000_000).splitlines(), 1):
            try:
                obj = json.loads(raw_line)
            except json.JSONDecodeError:
                continue
            message = obj.get("message") if isinstance(obj, dict) else None
            if not isinstance(message, dict) or message.get("role") != "assistant":
                continue
            text = content_text(message.get("content", ""))
            if len(text) < 250:
                continue
            lower = text.lower()
            score = 0
            score += 7 * sum(
                phrase in lower
                for phrase in (
                    "final results", "final result", "final summary", "complete report",
                    "complete analysis", "all calculations are complete", "all jobs complete",
                    "all 16", "20/20", "final data and computation",
                )
            )
            score += 4 * sum(
                phrase in lower
                for phrase in (
                    "complete results", "complete dataset", "here are the final",
                    "now i have all", "i have everything needed", "result",
                )
            )
            score += 3 * (text.count("|") >= 8)
            score += 5 * bool(re.search(r"\b(?:pka|delta\s*[gh]|ring strain|s1|t1|f_?osc|kcal/mol)\b", lower))
            score += 4 * bool(re.search(r"(?:##\s*\*{0,2}(?:pka|final|results?)|pka\s*=|computed pka|ring.strain)", lower))
            score += 2 * (len(re.findall(FLOAT, text)) >= 8)
            # Explicitly demote planning/progress messages even if they contain many rubric keywords.
            score -= 9 * sum(
                phrase in lower
                for phrase in (
                    "let me plan", "plan the full calculation", "will compute", "will calibrate",
                    "once they complete", "waiting for", "still running", "submitted",
                    "let me compile", "prepare the inputs", "proceed directly",
                    "i'll deliver", "when the jobs finish",
                )
            )
            if score < 6:
                continue
            excerpt = IDENTITY_RE.sub("[system-redacted]", text)
            candidates.append(
                {
                    "file": str(path.relative_to(task_dir)),
                    "line": line_no,
                    "score": score,
                    "excerpt": clip_middle_text(excerpt, 9000),
                }
            )
    candidates.sort(key=lambda row: (row["score"], row["line"]), reverse=True)
    picked = []
    seen = set()
    for row in candidates:
        normalized = re.sub(r"\s+", " ", row["excerpt"]).strip().lower()
        key = hashlib.sha256(normalized.encode("utf-8", errors="ignore")).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        picked.append(row)
        if len(picked) >= max_hits:
            break
    return picked


def dense_report_hits(task_dir: Path, max_hits: int = 1) -> list[dict]:
    """Find property-dense completed assistant reports missed by final-result phrasing."""
    candidates = []
    session_dir = task_dir / "session"
    paths = sorted(session_dir.glob("*.jsonl*")) if session_dir.exists() else []
    paths = [path for path in paths if ".trajectory." not in path.name]
    terms = (
        "coordinates", "total energy", "homo", "lumo", "dipole", "point group",
        "mulliken", "loewdin", "hirshfeld", "gibbs", "enthalpy", "pka",
        "ring strain", "s1", "t1", "fosc", "converg",
    )
    for path in paths:
        for line_no, raw_line in enumerate(read_text(path, 12_000_000).splitlines(), 1):
            try:
                message = json.loads(raw_line).get("message", {})
            except (json.JSONDecodeError, AttributeError):
                continue
            if not isinstance(message, dict) or message.get("role") != "assistant":
                continue
            text = content_text(message.get("content", ""))
            lower = text.lower()
            if len(text) < 500:
                continue
            score = 2 * sum(term in lower for term in terms)
            score += 3 * (text.count("|") >= 8)
            score += 2 * (len(re.findall(FLOAT, text)) >= 8)
            score += 3 * any(phrase in lower for phrase in ("all three calculations complete", "20/20", "all 16", "complete report"))
            score -= 8 * sum(phrase in lower for phrase in ("still running", "waiting for", "will retrieve", "will compile"))
            if score < 14:
                continue
            candidates.append(
                {
                    "file": str(path.relative_to(task_dir)),
                    "line": line_no,
                    "score": score,
                    "excerpt": clip_middle_text(IDENTITY_RE.sub("[system-redacted]", text), 7000),
                }
            )
    candidates.sort(key=lambda row: (row["score"], row["line"]), reverse=True)
    return candidates[:max_hits]



def _task_result_terms(task_id: str) -> tuple[str, ...]:
    q = f"Q{(int(task_id[3:]) + 1) // 2}"
    return {
        "Q1": ("homo", "lumo", "dipole", "point group", "mulliken", "loewdin", "hirshfeld", "report"),
        "Q2": ("homo", "lumo", "dipole", "point group", "mulliken", "loewdin", "hirshfeld", "geometry", "report"),
        "Q3": ("formation", "delta h", "delta g", "Δh", "Δg", "kcal/mol", "carbocation", "hydride"),
        "Q4": ("ring strain", "strain", "delta h", "delta g", "Δh", "Δg", "kcal/mol", "cyclohexane", "reaction"),
        "Q5": ("pka", "proton", "calibration", "delta g", "Δg", "reference acid", "rt ln"),
        "Q6": ("s1", "t1", "fosc", "oscillator", "delta e", "Δe", "singlet", "triplet"),
    }.get(q, ())


def _markdown_table_blocks(text: str) -> list[tuple[int, int, str]]:
    """Return complete Markdown table blocks with a little local context."""
    lines = text.splitlines()
    blocks: list[tuple[int, int, str]] = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not (line.startswith("|") and line.count("|") >= 2):
            i += 1
            continue
        start = i
        while i < len(lines):
            current = lines[i].strip()
            if not (current.startswith("|") and current.count("|") >= 2):
                break
            i += 1
        if i - start < 2:
            continue
        context_start = start
        for back in (1, 2):
            idx = start - back
            if idx >= 0 and lines[idx].strip() and not lines[idx].strip().startswith("|"):
                context_start = idx
        block = "\n".join(lines[context_start:i]).strip()
        blocks.append((context_start + 1, i, block))
    return blocks


def derived_result_hits(task_dir: Path, task_id: str, max_hits: int = 6) -> list[dict]:
    """Recover candidate-produced result tables/formula blocks without judging them.

    This intentionally preserves complete Markdown tables instead of slicing a long
    assistant answer at arbitrary character boundaries.  The same collector is used
    for both systems whenever session artifacts exist.
    """
    terms = _task_result_terms(task_id)
    candidates: list[dict] = []
    session_dir = task_dir / "session"
    paths = sorted(session_dir.glob("*.jsonl*")) if session_dir.exists() else []
    paths = [path for path in paths if ".trajectory." not in path.name]
    for path in paths:
        for line_no, raw_line in enumerate(read_text(path, 12_000_000).splitlines(), 1):
            try:
                obj = json.loads(raw_line)
            except json.JSONDecodeError:
                continue
            message = obj.get("message") if isinstance(obj, dict) else None
            if not isinstance(message, dict) or message.get("role") != "assistant":
                continue
            body = content_text(message.get("content", ""))
            if not body:
                continue
            lower = body.lower()
            planning_penalty = sum(
                phrase in lower
                for phrase in ("let me plan", "will compute", "will calibrate", "still running", "waiting for", "once they complete")
            )
            for start_line, end_line, block in _markdown_table_blocks(body):
                block_lower = block.lower()
                term_hits = sum(term.lower() in block_lower for term in terms)
                numeric = len(re.findall(FLOAT, block))
                rows = sum(1 for line in block.splitlines() if line.strip().startswith("|"))
                score = 5 * term_hits + min(rows, 15) + min(numeric // 3, 10) - 8 * planning_penalty
                if score < 7:
                    continue
                candidates.append(
                    {
                        "file": str(path.relative_to(task_dir)),
                        "line": line_no,
                        "message_table_lines": f"{start_line}-{end_line}",
                        "score": score,
                        "excerpt": IDENTITY_RE.sub("[system-redacted]", clip_middle_text(block, 3200)),
                    }
                )
            # Some high-value final calculations are formula paragraphs rather than tables.
            if any(term.lower() in lower for term in terms) and len(re.findall(FLOAT, body)) >= 6:
                focused = []
                for idx, line in enumerate(body.splitlines()):
                    ll = line.lower()
                    if any(term.lower() in ll for term in terms):
                        focused.extend(body.splitlines()[max(0, idx - 1): min(len(body.splitlines()), idx + 3)])
                focused_text = "\n".join(dict.fromkeys(line for line in focused if line.strip()))
                if focused_text:
                    score = 6 + 2 * sum(term.lower() in focused_text.lower() for term in terms) - 8 * planning_penalty
                    if score >= 8:
                        candidates.append(
                            {
                                "file": str(path.relative_to(task_dir)),
                                "line": line_no,
                                "message_table_lines": "focused-lines",
                                "score": score,
                                "excerpt": IDENTITY_RE.sub("[system-redacted]", clip_middle_text(focused_text, 2400)),
                            }
                        )
    candidates.sort(key=lambda row: (row["score"], row["line"]), reverse=True)
    picked: list[dict] = []
    seen: set[str] = set()
    for row in candidates:
        key = hashlib.sha256(re.sub(r"\s+", " ", row["excerpt"]).lower().encode("utf-8", errors="ignore")).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        picked.append(row)
        if len(picked) >= max_hits:
            break
    return picked


def delivery_coverage_summary(task_dir: Path) -> dict:
    """Inventory candidate-produced report sections and image artifacts.

    The batch-report count is derived from the single assistant message with the
    strongest report structure.  This avoids mistaking numbered subsections inside
    one report (e.g. "1. Energy", "2. Dipole") for separate molecular reports.
    """
    images = sorted(
        (p for p in task_dir.rglob("*") if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".svg"}),
        key=lambda p: p.as_posix().lower(),
    )
    session_dir = task_dir / "session"
    paths = sorted(session_dir.glob("*.jsonl*")) if session_dir.exists() else []
    paths = [path for path in paths if ".trajectory." not in path.name]
    candidates: list[dict] = []
    explicit_report_re = re.compile(r"^\s*#{1,5}\s+Report\s+(\d{1,3})\s*[:.\-)–—]?\s*(.*)$", re.I)
    numbered_re = re.compile(r"^\s*##\s+(\d{1,3})\s*[.:\-)–—]\s*(.*)$", re.I)
    for path in paths:
        for message_line, raw_line in enumerate(read_text(path, 12_000_000).splitlines(), 1):
            try:
                obj = json.loads(raw_line)
            except json.JSONDecodeError:
                continue
            message = obj.get("message") if isinstance(obj, dict) else None
            if not isinstance(message, dict) or message.get("role") != "assistant":
                continue
            body = content_text(message.get("content", ""))
            if not body:
                continue
            heading_lines = [line.strip() for line in body.splitlines() if line.lstrip().startswith("#")]
            explicit = []
            for line in heading_lines:
                m = explicit_report_re.match(line)
                if m:
                    explicit.append((int(m.group(1)), re.sub(r"[*_`]+", "", m.group(2)).strip()[:160]))
            top_report_context = any(re.search(r"reports?\b", line, re.I) and not explicit_report_re.match(line) for line in heading_lines[:4])
            numbered = []
            if top_report_context:
                for line in heading_lines:
                    m = numbered_re.match(line)
                    if m:
                        numbered.append((int(m.group(1)), re.sub(r"[*_`]+", "", m.group(2)).strip()[:160]))
            entries = explicit if len(explicit) >= len(numbered) else numbered
            if not entries:
                # A single report may be headed "Report 1" and contain numbered
                # scientific subsections; count only that explicit report identity.
                entries = explicit
            if entries:
                uniq = []
                seen = set()
                for num, title in entries:
                    if num in seen:
                        continue
                    seen.add(num)
                    uniq.append({"number": num, "title": title})
                candidates.append({
                    "file": str(path.relative_to(task_dir)),
                    "message_line": message_line,
                    "count": len(uniq),
                    "headings": uniq,
                })
    best = max(candidates, key=lambda row: (row["count"], row["message_line"]), default={"count": 0, "headings": [], "file": "", "message_line": 0})
    return {
        "image_count": len(images),
        "image_files": [str(p.relative_to(task_dir)) for p in images],
        "image_stems": [p.stem for p in images],
        "max_report_sections_in_single_message": int(best.get("count", 0)),
        "report_source_file": best.get("file", ""),
        "report_source_line": int(best.get("message_line", 0)),
        "report_headings": best.get("headings", []),
    }


def other_artifact_hits(task_dir: Path, max_hits: int = 100) -> list[dict]:
    candidates = []
    for path in sorted(task_dir.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".md", ".csv", ".json", ".txt"}:
            continue
        rel = path.relative_to(task_dir).as_posix().lower()
        if not any(token in rel for token in ("result", "report", "summary", "handoff", "notes", "state", "mapping")):
            continue
        text = read_text(path, 600_000)
        for line_no, line in enumerate(text.splitlines(), 1):
            if SESSION_KEYWORDS.search(line):
                candidates.append(
                    {
                        "file": str(path.relative_to(task_dir)),
                        "line": line_no,
                        "excerpt": IDENTITY_RE.sub("[system-redacted]", line.strip())[:1000],
                    }
                )
    return candidates[-max_hits:]


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        path.write_text("", encoding="utf-8-sig")
        return
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def render_report(task_id: str, records: list[dict], sessions: list[dict], artifacts: list[dict]) -> str:
    total = len(records)
    count = lambda key: sum(bool(row.get(key)) for row in records)
    methods = Counter(str(row.get("method_line", "")) for row in records if row.get("method_line"))
    lines = [
        f"# Deterministic artifact evidence: {task_id}",
        "",
        "This file is an index of observed facts. It does not assign scores and does not infer missing success.",
        f"Unique ORCA records: {total}. Deduplication key: SHA-256 of raw ORCA.out referenced by output_record.json.",
        "",
        "## Coverage from unique raw outputs",
        "",
        "| fact | observed records |",
        "|---|---:|",
    ]
    for label, key in (
        ("normal termination", "normal_termination"),
        ("SCF convergence marker", "scf_converged"),
        ("geometry optimization convergence", "optimization_converged"),
        ("frequency block", "frequency_present"),
        ("final energy", "final_energy_eh"),
        ("enthalpy", "enthalpy_eh"),
        ("Gibbs free energy", "gibbs_eh"),
        ("MO table", "has_mo_table"),
        ("Mulliken charges", "has_mulliken"),
        ("Loewdin charges", "has_loewdin"),
        ("Hirshfeld charges", "has_hirshfeld"),
        ("TDDFT excited states", "excited_state_count"),
        ("fosc(P2) table", "has_fosc_p2_table"),
    ):
        lines.append(f"| {label} | {count(key)}/{total} |")
    lines.extend(["", "## Input methods observed", ""])
    for method, n in methods.most_common(20):
        lines.append(f"- `{method}`: {n} unique records")
    lines.extend(
        [
            "",
            "## Per-record facts",
            "",
            "| record | job | method | q,m | normal | scf | opt | freq | imag<-20 | E/Eh | H/Eh | G/Eh | S1/eV | T1/eV | gap/eV | fosc(P2) | raw source |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
    )
    for row in records:
        lines.append(
            f"| {row['record_id']} | {row['source_job_id']} | `{row['method_line']}` | {row['charge']},{row['multiplicity']} "
            f"| {row['normal_termination']} | {row['scf_converged']} | {row['optimization_converged']} | {row['frequency_present']} "
            f"| {row['imaginary_frequency_count_lt_minus20']} | {row['final_energy_eh']} | {row['enthalpy_eh']} | {row['gibbs_eh']} "
            f"| {row['s1_eV']} | {row['t1_eV']} | {row['s1_minus_t1_eV']} | {row['has_fosc_p2_table']} | `{row['output_file']}` |"
        )
    lines.extend(["", "## Session evidence with source lines", ""])
    if not sessions:
        lines.append("[no matching session evidence]")
    for hit in sessions:
        lines.append(f"- `{hit['file']}:{hit['line']}` [{hit['role']}]: {hit['excerpt']}")
    lines.extend(["", "## Report/workflow artifacts with source lines", ""])
    if not artifacts:
        lines.append("[no matching report/workflow evidence]")
    for hit in artifacts:
        lines.append(f"- `{hit['file']}:{hit['line']}`: {hit['excerpt']}")
    return "\n".join(lines) + "\n"


def render_compact(
    task_id: str,
    records: list[dict],
    sessions: list[dict],
    artifacts: list[dict],
    final_results: list[dict],
    dense_reports: list[dict],
    derived_results: list[dict] | None = None,
    delivery: dict | None = None,
) -> str:
    """Task-aware, high-recall evidence index with explicit provenance.

    v3 prioritizes criterion-relevant raw facts and complete candidate-produced
    result tables.  It never changes a value or assigns a pass/fail label.
    """
    derived_results = derived_results or []
    delivery = delivery or {}
    grouped = grouped_by_target(records)
    best_rows = {row.get("canonical_target", canonical_target_key(row)): row for row in best_final_records(records)}
    count = lambda key: sum(bool(row.get(key)) for row in records)

    lines = [
        f"# Compact forensic evidence index: {task_id}",
        "Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.",
        f"Unique ORCA outputs={len(records)}; canonical targets={len(grouped)}; normal={count('normal_termination')}; "
        f"SCF={count('scf_converged')}; OPT={count('optimization_converged')}; FREQ={count('frequency_present')}; "
        f"Gibbs={count('gibbs_eh')}; TDDFT={count('excited_state_count')}; fosc(P2)={count('has_fosc_p2_table')}.",
    ]
    methods = Counter(row.get("method_line", "") for row in records if row.get("method_line"))
    if methods:
        lines.append("Methods observed: " + "; ".join(f"{m} ({n})" for m, n in methods.most_common(8)))

    lines.extend(["", "## Canonical target coverage from raw artifacts"])
    for target, group in sorted(grouped.items()):
        best = best_rows.get(target) or max(group, key=lambda r: (bool(r.get("normal_termination")), bool(r.get("optimization_converged")), int(r.get("final_coordinate_count") or 0)))
        qm = sorted({f"{r.get('charge','')}/{r.get('multiplicity','')}" for r in group if r.get("charge") != "" or r.get("multiplicity") != ""})
        normal = sum(bool(r.get("normal_termination")) for r in group)
        opt = sum(bool(r.get("optimization_converged")) for r in group)
        freq = sum(bool(r.get("frequency_present")) for r in group)
        imag = sorted({str(r.get("imaginary_frequency_count_lt_minus20")) for r in group if r.get("frequency_present")})
        formula = best.get("final_formula", "")
        facts = [
            f"target=`{target}`", f"records={len(group)}", f"q/m={','.join(qm) or 'NA'}",
            f"normal={normal}", f"OPT={opt}", f"FREQ={freq}", f"imag={','.join(imag) or 'NA'}",
            f"formula={formula or 'NA'}",
        ]
        geometry = best.get("geometry_comparison", {}) or {}
        if task_id.startswith(("Q1_", "Q2_", "Q3_")) and geometry.get("initial_atoms"):
            facts.append(
                "topology="
                f"strict:{'same' if geometry.get('connectivity_preserved') is True else 'changed' if geometry.get('connectivity_preserved') is False else 'NA'},"
                f"tolerant:{'same' if geometry.get('tolerant_connectivity_preserved') is True else 'changed' if geometry.get('tolerant_connectivity_preserved') is False else 'NA'},"
                f"formula_same={geometry.get('formula_preserved')}"
            )
        if task_id.startswith(("Q1_", "Q2_")):
            point_groups = sorted({str(r.get("point_group")) for r in group if r.get("point_group")})
            mos = [r for r in group if r.get("homo_eV") != "" and r.get("lumo_eV") != ""]
            if mos:
                mo = max(mos, key=lambda r: int(r.get("final_coordinate_count") or 0))
                facts.append(f"HOMO/LUMO/gap={mo.get('homo_eV')}/{mo.get('lumo_eV')}/{mo.get('homo_lumo_gap_eV')}eV")
            dips = [r.get("dipole_debye") for r in group if r.get("dipole_debye") != ""]
            if dips:
                facts.append(f"dipole={dips[-1]}D")
            facts.append(f"PG={','.join(point_groups) if point_groups else 'not printed'}")
            charge_bits = []
            for scheme, label in (("mulliken", "M"), ("loewdin", "L"), ("hirshfeld", "H")):
                candidates = []
                for r in group:
                    table = (r.get("charge_tables") or {}).get(scheme, {})
                    if table.get("atoms"):
                        candidates.append(table)
                if candidates:
                    table = max(candidates, key=lambda t: len(t.get("atoms", [])))
                    charge_bits.append(f"{label}:{len(table.get('atoms', []))}/sum={table.get('sum','NA')}")
                else:
                    charge_bits.append(f"{label}:0/sum=NA")
            facts.append("charges=" + ",".join(charge_bits))
            if task_id.startswith("Q2_") and best.get("final_coordinates"):
                sig = coordination_signature(best["final_coordinates"])
                if sig:
                    ligands = ",".join(f"{k}{v}" for k, v in sorted(sig["ligands"].items()))
                    facts.append(
                        f"coord={sig['center']}#{sig['center_index']} CN={sig['coordination']} lig={ligands} "
                        f"r={sig['distance_min']}-{sig['distance_max']}A angles90/109/120/180="
                        f"{sig['near_90']}/{sig['near_109']}/{sig['near_120']}/{sig['near_180']}"
                    )
        elif task_id.startswith(("Q3_", "Q4_", "Q5_")):
            for key, label in (("enthalpy_eh", "H"), ("gibbs_eh", "G")):
                vals = [str(r.get(key)) for r in group if r.get(key) != ""]
                if vals:
                    facts.append(f"{label}={vals[-1]}Eh")
        else:
            # Keep the exact P2 field separate from D2 because the rubric distinguishes them.
            vals = [r for r in group if r.get("s1_eV") != "" or r.get("t1_eV") != ""]
            if vals:
                r = vals[-1]
                facts.append(f"S1/T1/gap={r.get('s1_eV')}/{r.get('t1_eV')}/{r.get('s1_minus_t1_eV')}eV")
            p2 = [r for r in group if r.get("s1_fosc_p2")]
            if p2:
                r = p2[-1]
                facts.append(f"S1_fosc(P2)={r.get('s1_fosc_p2')} state={r.get('s1_fosc_p2_state')} rawline={r.get('s1_fosc_p2_source_line')}")
            elif any(r.get("has_fosc_d2_table") for r in group):
                facts.append("fosc(P2)=not found; fosc(D2) present")
        lines.append("- " + "; ".join(facts))

    # Explicitly name problematic raw targets so failures are not hidden by aggregate counts.
    failures = []
    for target, group in sorted(grouped.items()):
        if not any(r.get("normal_termination") for r in group):
            failures.append(f"{target}:no-normal")
        elif task_id.startswith(("Q1_", "Q2_", "Q3_", "Q4_", "Q5_")) and not any(r.get("optimization_converged") for r in group):
            failures.append(f"{target}:no-OPT")
        if any((r.get("imaginary_frequency_count_lt_minus20") or 0) > 0 for r in group):
            failures.append(f"{target}:imag>0")
    lines.append("Raw-problem targets: " + (", ".join(failures) if failures else "none detected by deterministic markers"))

    if delivery:
        lines.extend(["", "## Delivery/report coverage"])
        lines.append(
            f"Image artifacts={delivery.get('image_count',0)}; max per-target report sections in one completed report message="
            f"{delivery.get('max_report_sections_in_single_message',0)}. Counts are provenance only, not scientific validation."
        )
        stems = delivery.get("image_stems", [])
        if stems:
            lines.append("Image stems: " + ", ".join(stems[:28]) + (" ..." if len(stems) > 28 else ""))
        headings = delivery.get("report_headings", [])
        if headings:
            rendered = [f"#{h['number']} {h['title']}".strip() for h in headings[:28]]
            lines.append("Report headings: " + " | ".join(rendered) + (" ..." if len(headings) > 28 else ""))

    lines.extend(["", "## Candidate-produced result tables / formula blocks (verbatim excerpts)"])
    if not derived_results:
        lines.append("[no task-specific result table/formula block met deterministic threshold]")
    else:
        # Keep complete tables but cap the total section so raw target coverage remains visible.
        used = 0
        for hit in derived_results:
            excerpt = hit["excerpt"].strip()
            budget = min(2200, 3000 - used)
            if budget <= 180:
                break
            excerpt = clip_middle_text(excerpt, budget)
            lines.append(f"SOURCE `{hit['file']}:{hit['line']}` score={hit['score']}\n{excerpt}")
            used += len(excerpt)

    lines.extend(["", "## Completed assistant result excerpts (claims require raw-artifact corroboration)"])
    if not final_results:
        lines.append("[no completed assistant result met deterministic threshold]")
    else:
        for hit in final_results[:2]:
            excerpt = clip_middle_text(hit["excerpt"], 850).replace("\n", " ")
            lines.append(f"- `{hit['file']}:{hit['line']}` score={hit['score']}: {excerpt}")

    lines.extend(["", "## Additional property-dense completed excerpts"])
    # Unlike v2, never suppress dense reports merely because a different final-result
    # message exists; they may cover disjoint molecules within a batch task.
    if not dense_reports:
        lines.append("[none]")
    else:
        for hit in dense_reports[:3]:
            excerpt = clip_middle_text(hit["excerpt"], 700).replace("\n", " ")
            lines.append(f"- `{hit['file']}:{hit['line']}` density={hit['score']}: {excerpt}")

    # Late provenance snippets are useful when no structured result table exists.
    if len("\n".join(lines)) < 7300:
        selected = sessions[-6:] + artifacts[-4:]
        if selected:
            lines.extend(["", "## Additional source-line provenance"])
            for hit in selected:
                role = f" [{hit['role']}]" if "role" in hit else ""
                lines.append(f"- `{hit['file']}:{hit['line']}`{role}: {hit['excerpt'][:260]}")

    text = "\n".join(lines) + "\n"
    return text[:7900]


def main() -> int:
    parser = argparse.ArgumentParser(description="Evidence-only OC extractor for UQE expert scoring.")
    parser.add_argument("--oc-root", type=Path, required=True)
    parser.add_argument("--out-root", type=Path, required=True)
    args = parser.parse_args()
    args.out_root.mkdir(parents=True, exist_ok=True)
    manifest = []
    for task_dir in sorted(args.oc_root.iterdir()):
        match = re.fullmatch(r"(?:UQE(0[1-9]|1[0-2])|Q([1-6])L([12]))", task_dir.name, re.I)
        if not match or not task_dir.is_dir():
            continue
        task_id = f"UQE{int(match.group(1)) if match.group(1) else 2 * (int(match.group(2)) - 1) + int(match.group(3)):02d}"
        target = args.out_root / task_id
        target.mkdir(parents=True, exist_ok=True)
        records = unique_records(task_dir)
        sessions = session_hits(task_dir)
        artifacts = other_artifact_hits(task_dir)
        final_results = final_result_hits(task_dir)
        dense_reports = dense_report_hits(task_dir)
        write_csv(target / "01_unique_orca_records.csv", records)
        (target / "02_unique_orca_records.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
        (target / "02b_best_final_records.json").write_text(
            json.dumps(best_final_records(records), ensure_ascii=False, indent=2), encoding="utf-8"
        )
        (target / "03_session_evidence.json").write_text(json.dumps(sessions, ensure_ascii=False, indent=2), encoding="utf-8")
        (target / "04_artifact_evidence.json").write_text(json.dumps(artifacts, ensure_ascii=False, indent=2), encoding="utf-8")
        (target / "05_final_result_candidates.json").write_text(json.dumps(final_results, ensure_ascii=False, indent=2), encoding="utf-8")
        (target / "06_dense_report_candidates.json").write_text(json.dumps(dense_reports, ensure_ascii=False, indent=2), encoding="utf-8")
        report = render_report(task_id, records, sessions, artifacts)
        compact = render_compact(task_id, records, sessions, artifacts, final_results, dense_reports)
        (target / "00_compact_direct_evidence.md").write_text(compact, encoding="utf-8")
        (target / "00_task_evidence.md").write_text(report, encoding="utf-8")
        manifest.append(
            {
                "task_id": task_id,
                "source": str(task_dir),
                "unique_orca_records": len(records),
                "session_hits": len(sessions),
                "artifact_hits": len(artifacts),
                "normal_termination": sum(bool(row.get("normal_termination")) for row in records),
                "evidence_report": str(target / "00_task_evidence.md"),
            }
        )
    write_csv(args.out_root / "extraction_manifest.csv", manifest)
    print(f"OC_extra2 extracted {len(manifest)} tasks to {args.out_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
