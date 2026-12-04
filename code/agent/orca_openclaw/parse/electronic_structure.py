from __future__ import annotations

import re
from collections import defaultdict
from typing import Any, Iterable


_FLOAT = r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[EeDd][+-]?\d+)?"
_ORBITAL_ROW_RE = re.compile(
    rf"^\s*(?P<index>\d+)\s+(?P<occupation>{_FLOAT})\s+"
    rf"(?P<energy_hartree>{_FLOAT})\s+(?P<energy_ev>{_FLOAT})"
    r"(?:\s+(?P<symmetry_label>\S.*?))?\s*$"
)
_ORBITAL_COLUMNS_RE = re.compile(
    r"^\s*NO\s+OCC\s+E\(EH\)\s+E\(EV\)(?:\s+.*)?$",
    re.IGNORECASE,
)
_ATOM_POPULATION_RE = re.compile(
    rf"^\s*(?P<index>\d+)\s+(?P<element>[A-Za-z][A-Za-z0-9]*)\s*:\s*"
    rf"(?P<charge>{_FLOAT})(?:\s+(?P<spin>{_FLOAT}))?\s*$"
)
_REDUCED_POPULATION_ROW_RE = re.compile(
    r"^\s*(?P<atom_index>\d+)\s+(?P<element>[A-Za-z][A-Za-z0-9]*)\s+"
    r"(?P<ao>\S+)\s+(?P<values>.+?)\s*$"
)
_NATURAL_OCCUPATION_ROW_RE = re.compile(
    rf"^\s*N\[\s*(?P<index>\d+)\s*\]\s*"
    rf"(?:\(\s*(?P<symmetry_label>[^)]+?)\s*\))?\s*=\s*(?P<occupation>{_FLOAT})\s*$",
    re.IGNORECASE,
)
_CASSCF_OCCUPATION_RE = re.compile(r"^\s*N\(occ\)\s*=\s*(?P<values>.*)$", re.IGNORECASE)
_EXPECTATION_S2_RE = re.compile(rf"Expectation value of <S\*\*2>\s*:\s*(?P<value>{_FLOAT})", re.IGNORECASE)
_IDEAL_S2_RE = re.compile(rf"Ideal value S\*\(S\+1\).*?:\s*(?P<value>{_FLOAT})", re.IGNORECASE)
_S2_DEVIATION_RE = re.compile(rf"^\s*Deviation\s*:\s*(?P<value>{_FLOAT})", re.IGNORECASE)
_CASSCF_STATE_HEADER_RE = re.compile(
    r"^\s*CAS-SCF STATES FOR BLOCK\s+(?P<block>\d+)\s+"
    r"MULT\s*=\s*(?P<multiplicity>\d+)\s+NROOTS\s*=\s*(?P<nroots>\d+)\s*$",
    re.IGNORECASE,
)
_CASSCF_ROOT_RE = re.compile(
    rf"^\s*ROOT\s+(?P<root>\d+)\s*:\s*E\s*=\s*(?P<absolute>{_FLOAT})\s+Eh"
    rf"(?:\s+(?:DE\s*=\s*)?(?P<relative_ev>{_FLOAT})\s+eV\s+"
    rf"(?P<relative_cm>{_FLOAT})\s+cm(?:\*\*|\^)?-1)?\s*$",
    re.IGNORECASE,
)
_CASSCF_STATE_RE = re.compile(
    rf"^\s*STATE\s+(?P<root>\d+)\s+MULT\s*=\s*(?P<multiplicity>\d+)\s*:\s*"
    rf"E\s*=\s*(?P<absolute>{_FLOAT})\s+Eh\s+W\s*=\s*(?P<weight>{_FLOAT})\s+"
    rf"DE\s*=\s*(?P<relative_ev>{_FLOAT})\s+eV\s+"
    rf"(?P<relative_cm>{_FLOAT})\s+cm(?:\*\*|\^)?-1\s*$",
    re.IGNORECASE,
)
_CASSCF_CONFIGURATION_RE = re.compile(
    rf"^\s*(?P<weight>{_FLOAT})\s+\[\s*(?P<configuration_index>\d+)\s*\]\s*:\s*"
    r"(?P<active_space_occupation>[012]+)\s*$"
)
_CASSCF_FINAL_ENERGY_RE = re.compile(
    rf"^\s*Final CASSCF energy\s*:\s*(?P<hartree>{_FLOAT})\s+Eh"
    rf"(?:\s+(?P<ev>{_FLOAT})\s+eV)?\s*$",
    re.IGNORECASE,
)
_SA_CASSCF_REFERENCE_RE = re.compile(
    rf"^\s*LOWEST ROOT(?:\s*\(\s*ROOT\s+(?P<root>\d+)\s*,\s*MULT\s+(?P<multiplicity>\d+)\s*\))?\s*=\s*"
    rf"(?P<hartree>{_FLOAT})\s+Eh(?:\s+(?P<ev>{_FLOAT})\s+eV)?\s*$",
    re.IGNORECASE,
)
_SA_CASSCF_ROW_RE = re.compile(
    rf"^\s*(?P<state>\d+)\s*:\s*(?P<root>\d+)\s+(?P<multiplicity>\d+)\s+"
    rf"(?:(?P<irrep>\S+)\s+)?"
    rf"(?P<relative_hartree>{_FLOAT})\s+(?P<relative_ev>{_FLOAT})\s+(?P<relative_cm>{_FLOAT})\s*$"
)
_NEVPT2_TOTAL_ROW_RE = re.compile(
    rf"^\s*(?P<state>\d+)\s*:\s*(?P<root>\d+)\s+(?P<multiplicity>\d+)\s+"
    rf"(?P<energy>{_FLOAT})"
    rf"(?:\s+EDIAG\[\s*(?P<ediag_index>\d+)\s*\]\s+(?P<ediag_cm>{_FLOAT}))?\s*$",
    re.IGNORECASE,
)
_AILFT_HEADER_RE = re.compile(r"^\s*AILFT MATRIX ELEMENTS\s*\((?P<method>.+)\)\s*$", re.IGNORECASE)
_AILFT_PARAMETER_RE = re.compile(
    rf"^\s*(?P<name>.+?)\s*=\s*(?P<hartree>{_FLOAT})\s+a\.u\.\s*=\s*"
    rf"(?P<ev>{_FLOAT})\s+eV\s*=\s*(?P<cm>{_FLOAT})\s+cm(?:\*\*|\^)?-1"
    r"(?:\s*\((?P<qualifier>[^)]+)\))?\s*$",
    re.IGNORECASE,
)
_DIMENSIONLESS_PARAMETER_RE = re.compile(
    rf"^\s*(?P<name>[^=]+?)\s*=\s*(?P<value>{_FLOAT})\s*$"
)
_AILFT_TOTAL_RMS_RE = re.compile(
    rf"^\s*Total RMS(?:\s+error)?(?:\s+[A-Za-z][A-Za-z0-9_]*)?\s*=\s*"
    rf"(?P<ev>{_FLOAT})\s+eV\s*=\s*(?P<cm>{_FLOAT})\s+cm(?:\*\*|\^)?-1\s*$",
    re.IGNORECASE,
)
_AILFT_BLOCK_RE = re.compile(r"^\s*Block\s+(?P<block>\d+)\s*$", re.IGNORECASE)
_AILFT_STATE_COMPARISON_RE = re.compile(
    rf"^\s*AI-Root\s+(?P<ai_root>\d+)\s*:\s*E\(AI\)\s*=\s*(?P<ai_ev>{_FLOAT})\s+eV\s*"
    rf"->\s*LF-Root\s+(?P<lf_root>\d+)\s*:\s*(?P<lf_ev>{_FLOAT})\s+eV\s+"
    rf"S\s*=\s*(?P<s_value>{_FLOAT})\s+Delta\s*=\s*(?P<delta_ev>{_FLOAT})\s+eV\s*$",
    re.IGNORECASE,
)
_AILFT_BLOCK_RMS_RE = re.compile(
    rf"^\s*RMS error for this block\s*=\s*"
    rf"(?P<ev>(?:{_FLOAT}|[+-]?(?:nan|inf)))\s+eV\s*=\s*"
    rf"(?P<cm>(?:{_FLOAT}|[+-]?(?:nan|inf)))\s+cm(?:\*\*|\^)?-1\s*$",
    re.IGNORECASE,
)
_AILFT_REFERENCE_RMS_DROPPED_RE = re.compile(
    r"Dropp(?:ing|ed) RMS error for the reference energy",
    re.IGNORECASE,
)
_AVAS_OVERRIDE_RE = re.compile(
    r"NEL\s+and\s+NORB\s+in\s+CASSCF.*will\s+be\s+ignored",
    re.IGNORECASE,
)
_AVAS_ELECTRONS_RE = re.compile(r"^\s*AVAS electrons\s*:\s*(?P<value>\d+)\s*$", re.IGNORECASE)
_AVAS_ORBITALS_RE = re.compile(r"^\s*AVAS orbitals\s*:\s*(?P<value>\d+)\s*$", re.IGNORECASE)
_ACTIVE_ELECTRONS_RE = re.compile(
    r"^\s*Number of active electrons\s*\.\.\.\s*(?P<value>\d+)\s*$",
    re.IGNORECASE,
)
_ACTIVE_ORBITALS_RE = re.compile(
    r"^\s*Number of active orbitals\s*\.\.\.\s*(?P<value>\d+)\s*$",
    re.IGNORECASE,
)
_ACTIVE_ORBITAL_RANGE_RE = re.compile(
    r"^\s*Active\s+(?P<first>\d+)\s*-\s*(?P<last>\d+)\s*"
    r"\(\s*(?P<count>\d+)\s+orbitals?\s*\)\s*$",
    re.IGNORECASE,
)
_REPORTED_ORBITAL_FILE_RE = re.compile(
    r"^\s*\*{3}\s*(?P<label>UHF Natural Spin-Orbitals|UHF Natural Orbitals|Quasi-Restricted Orbitals)"
    r"\s+were saved in\s+(?P<filename>[^\s*]+)\s*\*{3}\s*$",
    re.IGNORECASE,
)
_QRO_SUMMARY_RE = re.compile(
    r"^\s*(?P<key>Dim|Mult|NEl|N\(DOMO\)|N\(SOMO\)|N\(VMO\))\s*=\s*(?P<value>\d+)\s*$",
    re.IGNORECASE,
)
_QRO_ROW_RE = re.compile(
    rf"^\s*(?P<index>\d+)\(\s*(?P<occupation>[012])\s*\)\s*:\s*"
    rf"(?P<energy_hartree>{_FLOAT})\s+a\.u\.\s+"
    rf"(?P<energy_ev>{_FLOAT})\s+eV"
    rf"(?:\s+alpha=\s*(?P<alpha>{_FLOAT})\s+beta=\s*(?P<beta>{_FLOAT}))?\s*$",
    re.IGNORECASE,
)
_ABSORPTION_ROW_RE = re.compile(
    rf"^\s*(?P<initial>\S+)\s+->\s+(?P<final>\S+)\s+"
    rf"(?P<ev>{_FLOAT})\s+(?P<cm>{_FLOAT})\s+(?P<nm>{_FLOAT})\s+"
    rf"(?P<oscillator_strength>{_FLOAT})(?:\s+.*)?$",
    re.IGNORECASE,
)

_ORBITAL_FILE_KINDS = {
    "uhf natural spin-orbitals": "uhf_natural_spin_orbitals",
    "uhf natural orbitals": "uhf_natural_orbitals",
    "quasi-restricted orbitals": "quasi_restricted_orbitals",
}
_QRO_SUMMARY_FIELDS = {
    "dim": "dimension",
    "mult": "multiplicity",
    "nel": "electron_count",
    "n(domo)": "doubly_occupied_count",
    "n(somo)": "singly_occupied_count",
    "n(vmo)": "virtual_count",
}


def _as_float(value: str) -> float:
    return float(str(value).replace("D", "E").replace("d", "e"))


def _last_float(text: str, pattern: str) -> float | None:
    matches = re.findall(pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    return _as_float(matches[-1]) if matches else None


def _float_values(text: str) -> list[float]:
    return [_as_float(value) for value in re.findall(_FLOAT, text)]


def _last_header_position(lines: list[str], header: str) -> int | None:
    positions = [position for position, line in enumerate(lines) if line.strip().upper() == header]
    return positions[-1] if positions else None


def _parse_spin_contamination(lines: list[str]) -> dict[str, float] | None:
    positions = [position for position, line in enumerate(lines) if _EXPECTATION_S2_RE.search(line)]
    if not positions:
        return None
    position = positions[-1]
    expectation = _EXPECTATION_S2_RE.search(lines[position])
    if expectation is None:
        return None
    spin = {"expectation_s2": _as_float(expectation.group("value"))}
    for line in lines[position + 1 :]:
        if not line.strip() or _EXPECTATION_S2_RE.search(line):
            break
        ideal = _IDEAL_S2_RE.search(line)
        deviation = _S2_DEVIATION_RE.search(line)
        if ideal:
            spin["ideal_s2"] = _as_float(ideal.group("value"))
        if deviation:
            spin["deviation"] = _as_float(deviation.group("value"))
    return spin


def _parse_atomic_population(lines: list[str], header: str) -> dict[str, Any] | None:
    position = _last_header_position(lines, header)
    if position is None:
        return None

    atoms: list[dict[str, Any]] = []
    sum_charge: float | None = None
    sum_spin: float | None = None
    for line in lines[position + 1 :]:
        stripped = line.strip()
        row = _ATOM_POPULATION_RE.match(line)
        if row:
            atom: dict[str, Any] = {
                "index": int(row.group("index")),
                "element": row.group("element"),
                "charge": _as_float(row.group("charge")),
            }
            if row.group("spin") is not None:
                atom["spin_population"] = _as_float(row.group("spin"))
            atoms.append(atom)
            continue
        if stripped.startswith("Sum of atomic charges"):
            values = _float_values(stripped)
            sum_charge = values[-1] if values else None
            continue
        if stripped.startswith("Sum of atomic spin populations"):
            values = _float_values(stripped)
            sum_spin = values[-1] if values else None
            continue
        if atoms and stripped and not set(stripped) <= {"-", "*"}:
            break

    if not atoms:
        return None
    payload: dict[str, Any] = {"atoms": atoms}
    if sum_charge is not None:
        payload["sum_charge"] = sum_charge
    if sum_spin is not None:
        payload["sum_spin_population"] = sum_spin
    return payload


def _parse_orbital_energies(lines: list[str]) -> dict[str, Any] | None:
    position = _last_header_position(lines, "ORBITAL ENERGIES")
    if position is None:
        return None

    current_channel = "restricted"
    channels: dict[str, dict[int, dict[str, Any]]] = defaultdict(dict)
    virtual_print_limit: int | None = None
    columns_seen = False
    for line in lines[position + 1 :]:
        stripped = line.strip()
        upper = stripped.upper()
        if upper == "SPIN UP ORBITALS":
            current_channel = "alpha"
            columns_seen = False
            continue
        if upper == "SPIN DOWN ORBITALS":
            current_channel = "beta"
            columns_seen = False
            continue
        if _ORBITAL_COLUMNS_RE.match(line):
            columns_seen = True
            continue
        limit_match = re.search(r"Only the first\s+(\d+)\s+virtual orbitals", line, re.IGNORECASE)
        if limit_match:
            virtual_print_limit = int(limit_match.group(1))
            continue
        if not stripped or set(stripped) <= {"-"}:
            continue
        row = _ORBITAL_ROW_RE.match(line)
        if not row or not columns_seen:
            # The following MO-coefficient tables also contain lines made only
            # of numbers. Stop at the first non-table line instead of scanning
            # later ORCA sections and treating their column headers as orbitals.
            break
        index = int(row.group("index"))
        orbital: dict[str, Any] = {
            "index": index,
            "occupation": _as_float(row.group("occupation")),
            "energy_hartree": _as_float(row.group("energy_hartree")),
            "energy_ev": _as_float(row.group("energy_ev")),
        }
        if row.group("symmetry_label"):
            orbital["symmetry_label"] = row.group("symmetry_label").strip()
        channels[current_channel][index] = orbital

    cleaned = {
        channel: [rows[index] for index in sorted(rows)]
        for channel, rows in channels.items()
        if rows
    }
    if not cleaned:
        return None
    payload: dict[str, Any] = {"channels": cleaned}
    if virtual_print_limit is not None:
        payload["virtual_orbitals_printed_per_channel"] = virtual_print_limit
        payload["virtual_space_truncated_in_output"] = True
    return payload


def _next_nonempty(lines: list[str], position: int) -> tuple[int, str] | None:
    while position < len(lines):
        if lines[position].strip():
            return position, lines[position]
        position += 1
    return None


def _parse_reduced_orbital_populations(lines: list[str]) -> dict[str, Any] | None:
    active_header = "LOEWDIN REDUCED ACTIVE MOS"
    fallback_headers = {
        "LOEWDIN REDUCED ORBITAL POPULATIONS PER MO",
        "LOEWDIN ORBITAL-COMPOSITIONS",
    }
    active_headings = [
        (position, line.strip())
        for position, line in enumerate(lines)
        if line.strip().upper() == active_header
    ]
    fallback_headings = [
        (position, line.strip())
        for position, line in enumerate(lines)
        if line.strip().upper() in fallback_headers
    ]
    headings = active_headings or fallback_headings
    if not headings:
        return None
    position, source_label = headings[-1]

    current_channel = "restricted"
    orbitals: dict[str, dict[int, dict[str, Any]]] = defaultdict(dict)
    stop_headers = {
        "MAYER POPULATION ANALYSIS",
        "MAYER BOND ORDERS",
        "ORCA POPULATION ANALYSIS",
        "MULLIKEN POPULATION ANALYSIS",
        "ORCA PROPERTY CALCULATIONS",
        "TIMINGS",
        active_header,
        *fallback_headers,
    }
    cursor = position + 1
    while cursor < len(lines):
        stripped = lines[cursor].strip()
        upper = stripped.upper()
        if upper in {"SPIN UP", "SPIN UP ORBITALS"}:
            current_channel = "alpha"
            cursor += 1
            continue
        if upper in {"SPIN DOWN", "SPIN DOWN ORBITALS"}:
            current_channel = "beta"
            cursor += 1
            continue
        if upper in stop_headers and any(orbitals.values()):
            break
        if not re.fullmatch(r"\d+(?:\s+\d+)*", stripped):
            cursor += 1
            continue

        indices = [int(value) for value in stripped.split()]
        energy_line = _next_nonempty(lines, cursor + 1)
        occupation_line = _next_nonempty(lines, (energy_line[0] + 1) if energy_line else len(lines))
        if not energy_line or not occupation_line:
            break
        energies = _float_values(energy_line[1])
        occupations = _float_values(occupation_line[1])
        if len(energies) != len(indices) or len(occupations) != len(indices):
            cursor += 1
            continue

        for index, energy, occupation in zip(indices, energies, occupations):
            orbitals[current_channel][index] = {
                "index": index,
                "energy_hartree": energy,
                "occupation": occupation,
                "contributions": [],
            }

        cursor = occupation_line[0] + 1
        section_ended = False
        while cursor < len(lines):
            row_text = lines[cursor]
            row_stripped = row_text.strip()
            row_upper = row_stripped.upper()
            if row_upper in {"SPIN UP", "SPIN UP ORBITALS", "SPIN DOWN", "SPIN DOWN ORBITALS"}:
                break
            if row_upper in stop_headers:
                break
            if re.fullmatch(r"\d+(?:\s+\d+)*", row_stripped):
                break
            if not row_stripped or set(row_stripped) <= {"-", "=", " "}:
                cursor += 1
                continue
            row = _REDUCED_POPULATION_ROW_RE.match(row_text)
            if row:
                values = _float_values(row.group("values"))
                if len(values) == len(indices):
                    for orbital_index, percent in zip(indices, values):
                        orbitals[current_channel][orbital_index]["contributions"].append(
                            {
                                "atom_index": int(row.group("atom_index")),
                                "element": row.group("element"),
                                "ao": row.group("ao"),
                                "percent": percent,
                            }
                        )
                cursor += 1
                continue
            # Once rows have started, an unrecognized substantive line belongs
            # to the following ORCA section.  Do not roam forward looking for
            # another numeric layout that happens to resemble an MO block.
            section_ended = True
            break
        if section_ended:
            break

    cleaned = {
        channel: [rows[index] for index in sorted(rows)]
        for channel, rows in orbitals.items()
        if rows
    }
    if not cleaned:
        return None
    return {
        "scheme": "loewdin_reduced_population_per_mo",
        "source_label": source_label,
        "units": "percent",
        "channels": cleaned,
    }


def _parse_natural_occupations(lines: list[str]) -> dict[str, Any] | None:
    indexed_sets: list[dict[str, Any]] = []
    for position, line in enumerate(lines):
        if line.strip().casefold() != "natural orbital occupation numbers:":
            continue
        indexed: dict[int, dict[str, Any]] = {}
        for candidate in lines[position + 1 :]:
            row = _NATURAL_OCCUPATION_ROW_RE.match(candidate)
            if row:
                item: dict[str, Any] = {
                    "index": int(row.group("index")),
                    "occupation": _as_float(row.group("occupation")),
                }
                if row.group("symmetry_label"):
                    item["symmetry_label"] = row.group("symmetry_label").strip()
                indexed[item["index"]] = item
                continue
            stripped = candidate.strip()
            if indexed and stripped:
                break
            if not indexed and stripped and not set(stripped) <= {"-", "="}:
                break
        if indexed:
            indexed_sets.append(
                {
                    "ordinal": len(indexed_sets) + 1,
                    "source_label": "Natural Orbital Occupation Numbers:",
                    "source_line_in_job_block": position + 1,
                    "orbitals": [indexed[index] for index in sorted(indexed)],
                }
            )

    casscf_observations: list[dict[str, Any]] = []
    for position, line in enumerate(lines):
        match = _CASSCF_OCCUPATION_RE.match(line)
        if not match:
            continue
        values = _float_values(match.group("values"))
        if not values and position + 1 < len(lines):
            continuation = lines[position + 1]
            if re.fullmatch(rf"\s*{_FLOAT}(?:\s+{_FLOAT})*\s*", continuation):
                values = _float_values(continuation)
        if values:
            casscf_observations.append(
                {
                    "ordinal": len(casscf_observations) + 1,
                    "source_label": "N(occ)=",
                    "source_line_in_job_block": position + 1,
                    "occupations_in_active_space_order": values,
                    "printed_orbital_count": len(values),
                    "occupation_sum": round(sum(values), 12),
                }
            )

    if not indexed_sets and not casscf_observations:
        return None
    payload: dict[str, Any] = {}
    if indexed_sets:
        payload["indexed_sets"] = indexed_sets
    if casscf_observations:
        payload["casscf_active_space_observations"] = casscf_observations
        payload["casscf_observation_scope"] = (
            "Last N(occ) is last printed, not final or state-specific. State-averaged "
            "occupations are not root-specific and do not establish bonding/covalency."
        )
    return payload


def _parse_casscf_active_space(lines: list[str]) -> dict[str, Any] | None:
    """Parse selector and effective active-space sizes exactly as ORCA prints them."""

    selector: dict[str, Any] = {}
    effective: dict[str, Any] = {}
    effective_source_lines: dict[str, int] = {}
    for position, line in enumerate(lines):
        line_number = position + 1
        if line.strip().upper() == "INITIAL GUESS: ATOMIC VALENCE ACTIVE SPACE (AVAS)":
            selector.setdefault("name", "AVAS")
            selector.setdefault("source_line_in_job_block", line_number)
        if _AVAS_OVERRIDE_RE.search(line):
            selector["name"] = "AVAS"
            selector["input_nel_norb_ignored"] = True
            selector["override_source_line_in_job_block"] = line_number
        if match := _AVAS_ELECTRONS_RE.match(line):
            selector["name"] = "AVAS"
            selector["selected_active_electrons"] = int(match.group("value"))
        if match := _AVAS_ORBITALS_RE.match(line):
            selector["name"] = "AVAS"
            selector["selected_active_orbitals"] = int(match.group("value"))
        if match := _ACTIVE_ELECTRONS_RE.match(line):
            effective["active_electrons"] = int(match.group("value"))
            effective_source_lines["active_electrons"] = line_number
        if match := _ACTIVE_ORBITALS_RE.match(line):
            effective["active_orbitals"] = int(match.group("value"))
            effective_source_lines["active_orbitals"] = line_number
        if match := _ACTIVE_ORBITAL_RANGE_RE.match(line):
            effective["active_orbital_range"] = {
                "first": int(match.group("first")),
                "last": int(match.group("last")),
                "count_as_printed": int(match.group("count")),
                "source_line_in_job_block": line_number,
            }
    if effective_source_lines:
        effective["source_lines_in_job_block"] = effective_source_lines
    if not selector and not effective:
        return None
    payload: dict[str, Any] = {}
    if selector:
        payload["selector"] = selector
    if effective:
        payload["effective"] = effective
    return payload


def _casscf_root_from_match(match: re.Match[str], *, style: str) -> dict[str, Any]:
    root: dict[str, Any] = {
        "root": int(match.group("root")),
        "absolute_energy_hartree": _as_float(match.group("absolute")),
        "line_style": style,
    }
    relative_ev = match.groupdict().get("relative_ev")
    relative_cm = match.groupdict().get("relative_cm")
    if relative_ev is not None:
        root["relative_energy_ev_as_printed"] = _as_float(relative_ev)
    if relative_cm is not None:
        root["relative_energy_cm_inverse_as_printed"] = _as_float(relative_cm)
    weight = match.groupdict().get("weight")
    if weight is not None:
        root["state_average_weight"] = _as_float(weight)
    return root


def _parse_casscf_state_sections(lines: list[str]) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    for position, line in enumerate(lines):
        header = _CASSCF_STATE_HEADER_RE.match(line)
        if not header:
            continue
        block = int(header.group("block"))
        multiplicity = int(header.group("multiplicity"))
        declared_nroots = int(header.group("nroots"))
        roots: list[dict[str, Any]] = []
        cursor = position + 1
        while cursor < len(lines) and len(roots) < declared_nroots:
            candidate = lines[cursor]
            if _CASSCF_STATE_HEADER_RE.match(candidate):
                break
            root_match = _CASSCF_ROOT_RE.match(candidate)
            state_match = _CASSCF_STATE_RE.match(candidate)
            matched = root_match or (
                state_match
                if state_match and int(state_match.group("multiplicity")) == multiplicity
                else None
            )
            if matched is None:
                cursor += 1
                continue

            root = _casscf_root_from_match(
                matched,
                style="ROOT" if root_match is not None else "STATE",
            )
            root["source_line_in_job_block"] = cursor + 1
            configurations: list[dict[str, Any]] = []
            configuration_cursor = cursor + 1
            while configuration_cursor < len(lines):
                configuration_match = _CASSCF_CONFIGURATION_RE.match(
                    lines[configuration_cursor]
                )
                if configuration_match is None:
                    break
                configurations.append(
                    {
                        "weight_as_printed": _as_float(
                            configuration_match.group("weight")
                        ),
                        "configuration_index": int(
                            configuration_match.group("configuration_index")
                        ),
                        "active_space_occupation": configuration_match.group(
                            "active_space_occupation"
                        ),
                        "source_line_in_job_block": configuration_cursor + 1,
                    }
                )
                configuration_cursor += 1
            if configurations:
                root["configurations_as_printed"] = configurations
            roots.append(root)
            cursor = configuration_cursor
        if roots:
            section: dict[str, Any] = {
                "ordinal": len(sections) + 1,
                "source_line_in_job_block": position + 1,
                "block": block,
                "multiplicity": multiplicity,
                "declared_nroots": declared_nroots,
                "relative_energy_scope": "within this printed CAS-SCF block",
                "roots": roots,
            }
            sections.append(section)
    return sections


def _parse_sa_casscf_transitions(lines: list[str]) -> list[dict[str, Any]]:
    headings = [
        position
        for position, line in enumerate(lines)
        if line.strip().upper() == "SA-CASSCF TRANSITION ENERGIES"
    ]
    sets: list[dict[str, Any]] = []
    for heading_index, position in enumerate(headings):
        end = headings[heading_index + 1] if heading_index + 1 < len(headings) else len(lines)
        reference: dict[str, Any] | None = None
        transitions: list[dict[str, Any]] = []
        for line_number in range(position + 1, end):
            line = lines[line_number]
            reference_match = _SA_CASSCF_REFERENCE_RE.match(line)
            if reference_match:
                reference = {
                    "absolute_energy_hartree": _as_float(reference_match.group("hartree")),
                }
                if reference_match.group("root") is not None:
                    reference["root"] = int(reference_match.group("root"))
                if reference_match.group("multiplicity") is not None:
                    reference["multiplicity"] = int(reference_match.group("multiplicity"))
                if reference_match.group("ev") is not None:
                    reference["absolute_energy_ev_as_printed"] = _as_float(reference_match.group("ev"))
                continue
            row = _SA_CASSCF_ROW_RE.match(line)
            if row:
                transitions.append(
                    {
                        "state": int(row.group("state")),
                        "root": int(row.group("root")),
                        "multiplicity": int(row.group("multiplicity")),
                        "relative_energy_hartree": _as_float(row.group("relative_hartree")),
                        "relative_energy_ev": _as_float(row.group("relative_ev")),
                        "relative_energy_cm_inverse": _as_float(row.group("relative_cm")),
                    }
                )
                if row.group("irrep") is not None:
                    transitions[-1]["irrep"] = row.group("irrep")
            elif transitions and not line.strip():
                break
        if reference or transitions:
            item: dict[str, Any] = {
                "ordinal": len(sets) + 1,
                "source_line_in_job_block": position + 1,
                "transitions": transitions,
            }
            if reference:
                item["reference"] = reference
            sets.append(item)
    return sets


def _parse_casscf(lines: list[str]) -> dict[str, Any] | None:
    final_energies = []
    for position, line in enumerate(lines):
        match = _CASSCF_FINAL_ENERGY_RE.match(line)
        if not match:
            continue
        item = {
            "ordinal": len(final_energies) + 1,
            "source_line_in_job_block": position + 1,
            "energy_hartree": _as_float(match.group("hartree")),
        }
        if match.group("ev") is not None:
            item["energy_ev_as_printed"] = _as_float(match.group("ev"))
        final_energies.append(item)
    state_sections = _parse_casscf_state_sections(lines)
    transition_sets = _parse_sa_casscf_transitions(lines)
    if not final_energies and not state_sections and not transition_sets:
        return None
    payload: dict[str, Any] = {}
    if final_energies:
        payload["final_energy_observations"] = final_energies
    if state_sections:
        payload["state_sections"] = state_sections
        if any(
            root.get("configurations_as_printed")
            for section in state_sections
            for root in section.get("roots") or []
        ):
            payload["configuration_scope"] = (
                "Occupation strings and weights are copied from the rows after each root "
                "in ORCA's active-orbital order; they assign neither orbital character nor "
                "a spectroscopic term."
            )
    if transition_sets:
        payload["sa_transition_energy_sets"] = transition_sets
    energy_scope: dict[str, str] = {}
    if final_energies:
        energy_scope["final_energy_observations"] = (
            "Printed Final CASSCF orbital-optimization energy; state-averaged when a "
            "weighted state average is optimized, not automatically a root energy."
        )
    if state_sections:
        energy_scope["state_sections.roots.absolute_energy_hartree"] = (
            "Printed spin-free CAS-SCF root energy for one multiplicity block/root; "
            "distinct from the optimization and job-level energies."
        )
    if transition_sets:
        energy_scope["sa_transition_energy_sets"] = (
            "Printed spin-free root differences from the table's lowest-root reference."
        )
    if energy_scope:
        payload["energy_scope"] = energy_scope
    if state_sections or transition_sets:
        has_irrep = any(
            row.get("irrep") is not None
            for item in transition_sets
            for row in item.get("transitions") or []
            if isinstance(row, dict)
        )
        payload["state_identity_scope"] = {
            "printed_labels": ["multiplicity", "root", *(["irrep"] if has_irrep else [])],
            "spectroscopic_term_symbols_in_parsed_tables": False,
            "note": (
                "Multiplicity and root number alone do not establish a spectroscopic term "
                "symbol or identify the same physical state across different calculations."
            ),
        }
    return payload


def _parse_nevpt2(lines: list[str]) -> dict[str, Any] | None:
    """Parse the labelled NEVPT2 total- and transition-energy tables.

    ORCA uses three different indices in these two tables.  Keep their names
    explicit so a compact consumer cannot mistake the energy-ranked transition
    row for the global state index used by the total-energy table.
    """

    total_headings = [
        position
        for position, line in enumerate(lines)
        if line.strip().upper() == "NEVPT2 TOTAL ENERGIES"
    ]
    energy_sets: list[dict[str, Any]] = []
    for heading_index, position in enumerate(total_headings):
        end = total_headings[heading_index + 1] if heading_index + 1 < len(total_headings) else len(lines)
        transition_position = next(
            (
                line_number
                for line_number in range(position + 1, end)
                if lines[line_number].strip().upper() == "NEVPT2 TRANSITION ENERGIES"
            ),
            None,
        )
        total_end = transition_position if transition_position is not None else end
        total_energies: list[dict[str, Any]] = []
        for line_number in range(position + 1, total_end):
            match = _NEVPT2_TOTAL_ROW_RE.match(lines[line_number])
            if match is None:
                continue
            row: dict[str, Any] = {
                "global_state_index": int(match.group("state")),
                "root_index": int(match.group("root")),
                "multiplicity": int(match.group("multiplicity")),
                "absolute_energy_hartree": _as_float(match.group("energy")),
            }
            if match.group("ediag_index") is not None:
                row["mrci_soc_ediag_index"] = int(match.group("ediag_index"))
                row["mrci_soc_ediag_cm_inverse_as_printed"] = _as_float(match.group("ediag_cm"))
            total_energies.append(row)

        reference_state: dict[str, Any] | None = None
        transitions: list[dict[str, Any]] = []
        transition_line: int | None = None
        if transition_position is not None:
            transition_line = transition_position + 1
            transition_end = next(
                (
                    line_number
                    for line_number in range(transition_position + 1, end)
                    if lines[line_number].strip().upper()
                    == "NEVPT2 CORRECTION TO THE TRANSITION ENERGY"
                ),
                end,
            )
            for line_number in range(transition_position + 1, transition_end):
                line = lines[line_number]
                reference_match = _SA_CASSCF_REFERENCE_RE.match(line)
                if reference_match is not None:
                    reference_state = {
                        "absolute_energy_hartree": _as_float(reference_match.group("hartree")),
                    }
                    if reference_match.group("root") is not None:
                        reference_state["root_index"] = int(reference_match.group("root"))
                    if reference_match.group("multiplicity") is not None:
                        reference_state["multiplicity"] = int(reference_match.group("multiplicity"))
                    if reference_match.group("ev") is not None:
                        reference_state["absolute_energy_ev_as_printed"] = _as_float(
                            reference_match.group("ev")
                        )
                    continue
                row_match = _SA_CASSCF_ROW_RE.match(line)
                if row_match is None:
                    continue
                row = {
                    "printed_transition_state": int(row_match.group("state")),
                    "root_index": int(row_match.group("root")),
                    "multiplicity": int(row_match.group("multiplicity")),
                    "relative_energy_hartree": _as_float(row_match.group("relative_hartree")),
                    "relative_energy_ev": _as_float(row_match.group("relative_ev")),
                    "relative_energy_cm_inverse": _as_float(row_match.group("relative_cm")),
                }
                if row_match.group("irrep") is not None:
                    row["irrep"] = row_match.group("irrep")
                transitions.append(row)

        if reference_state is not None:
            matching_global_indices = [
                int(row["global_state_index"])
                for row in total_energies
                if row.get("root_index") == reference_state.get("root_index")
                and row.get("multiplicity") == reference_state.get("multiplicity")
            ]
            if len(matching_global_indices) == 1:
                reference_state["global_state_index"] = matching_global_indices[0]

        if not total_energies and reference_state is None and not transitions:
            continue
        item: dict[str, Any] = {
            "ordinal": len(energy_sets) + 1,
            "method_label_as_printed": "NEVPT2",
            "source_line_in_job_block": position + 1,
            "root_count": len(total_energies),
            "transition_count": len(transitions),
            "total_energies": total_energies,
            "transitions": transitions,
            "index_semantics": {
                "global_state_index": "zero_based_input_order_across_multiplicity_blocks",
                "root_index": "zero_based_within_multiplicity",
                "printed_transition_state": "one_based_energy_rank_excluding_reference",
            },
        }
        if transition_line is not None:
            item["transition_source_line_in_job_block"] = transition_line
        if reference_state is not None:
            item["reference_state"] = reference_state
            item["relative_energy_zero"] = {
                "definition": "lowest_root_in_this_energy_set",
                "reference_in_transition_rows": False,
            }
        item["row_count_consistency"] = {
            "global_state_indices_contiguous_from_zero": [
                row["global_state_index"] for row in total_energies
            ]
            == list(range(len(total_energies))),
            "transition_rows_equal_root_count_minus_one": bool(total_energies)
            and len(transitions) == len(total_energies) - 1,
            "printed_transition_states_contiguous_from_one": [
                row["printed_transition_state"] for row in transitions
            ]
            == list(range(1, len(transitions) + 1)),
        }
        energy_sets.append(item)
    return {"energy_sets": energy_sets} if energy_sets else None


def _next_nonempty_position(lines: list[str], position: int, end: int) -> int | None:
    while position < end:
        if lines[position].strip():
            return position
        position += 1
    return None


def _parse_ailft_matrix(lines: list[str], start: int, end: int) -> dict[str, Any] | None:
    title_position = next(
        (
            position
            for position in range(start, end)
            if lines[position].strip().casefold().startswith(
                "ligand field one-electron matrix vlft (a.u.)"
            )
        ),
        None,
    )
    if title_position is None:
        return None
    header_position = _next_nonempty_position(lines, title_position + 1, end)
    if header_position is None:
        return None
    header = lines[header_position].split()
    labels = header[1:] if header and header[0].casefold() == "orbital" else header
    if not labels or len(labels) > 32:
        return None
    rows: list[dict[str, Any]] = []
    for candidate in lines[header_position + 1 : end]:
        tokens = candidate.split()
        if len(tokens) == len(labels) + 1:
            try:
                values = [_as_float(value) for value in tokens[1:]]
            except ValueError:
                values = []
            if values:
                rows.append({"label": tokens[0], "values_hartree": values})
                continue
        if rows:
            break
        if candidate.strip():
            return None
    if len(rows) != len(labels):
        return None
    return {"column_labels": labels, "rows": rows, "units": "hartree"}


def _parse_ailft_parameter_table(
    lines: list[str],
    *,
    start: int,
    end: int,
    heading: str,
) -> list[dict[str, Any]]:
    position = next(
        (
            line_number
            for line_number in range(start, end)
            if lines[line_number].strip().casefold() == heading.casefold()
        ),
        None,
    )
    if position is None:
        return []
    parameters: list[dict[str, Any]] = []
    for line in lines[position + 1 : end]:
        unit_value = _AILFT_PARAMETER_RE.match(line)
        dimensionless = _DIMENSIONLESS_PARAMETER_RE.match(line)
        if unit_value:
            item = {
                "name": unit_value.group("name").strip(),
                "hartree": _as_float(unit_value.group("hartree")),
                "ev": _as_float(unit_value.group("ev")),
                "cm_inverse": _as_float(unit_value.group("cm")),
            }
            if unit_value.group("qualifier"):
                item["qualifier"] = unit_value.group("qualifier").strip()
            parameters.append(item)
            continue
        if dimensionless:
            parameters.append(
                {
                    "name": dimensionless.group("name").strip(),
                    "value": _as_float(dimensionless.group("value")),
                }
            )
            continue
        stripped = line.strip()
        if parameters and stripped and not set(stripped) <= {"-", "="}:
            break
    return parameters


def _ailft_rms_from_match(
    match: re.Match[str],
    *,
    source_line_in_job_block: int,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "source_line_in_job_block": source_line_in_job_block,
    }
    for group, field in (("ev", "ev"), ("cm", "cm_inverse")):
        value = match.group(group)
        if re.fullmatch(_FLOAT, value, flags=re.IGNORECASE):
            payload[field] = _as_float(value)
        else:
            payload[f"{field}_as_printed"] = value
    return payload


def _parse_ailft_fit_diagnostics(
    lines: list[str],
    *,
    start: int,
    end: int,
    total_rms_error: dict[str, Any] | None,
) -> dict[str, Any] | None:
    comparison_heading = next(
        (
            line_number
            for line_number in range(start, end)
            if lines[line_number].strip().casefold()
            == "comparison of ab initio and ligand field results"
        ),
        None,
    )
    if comparison_heading is None:
        return None

    blocks: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for line_number in range(comparison_heading + 1, end):
        line = lines[line_number]
        if _AILFT_TOTAL_RMS_RE.match(line):
            break
        block_match = _AILFT_BLOCK_RE.match(line)
        if block_match is not None:
            if current is not None:
                blocks.append(current)
            current = {
                "block": int(block_match.group("block")),
                "source_line_in_job_block": line_number + 1,
                "state_comparisons": [],
            }
            continue
        if current is None:
            continue
        state_match = _AILFT_STATE_COMPARISON_RE.match(line)
        if state_match is not None:
            current["state_comparisons"].append(
                {
                    "ai_root": int(state_match.group("ai_root")),
                    "ai_energy_ev": _as_float(state_match.group("ai_ev")),
                    "lf_root": int(state_match.group("lf_root")),
                    "lf_energy_ev": _as_float(state_match.group("lf_ev")),
                    "s_as_printed": _as_float(state_match.group("s_value")),
                    "delta_ev_as_printed": _as_float(state_match.group("delta_ev")),
                    "source_line_in_job_block": line_number + 1,
                }
            )
            continue
        if _AILFT_REFERENCE_RMS_DROPPED_RE.search(line):
            current["reference_energy_rms_dropped_as_printed"] = True
            continue
        rms_match = _AILFT_BLOCK_RMS_RE.match(line)
        if rms_match is not None:
            current["rms_error_as_printed"] = _ailft_rms_from_match(
                rms_match,
                source_line_in_job_block=line_number + 1,
            )

    if current is not None:
        blocks.append(current)
    blocks = [
        block
        for block in blocks
        if block.get("state_comparisons")
        or block.get("rms_error_as_printed")
        or block.get("reference_energy_rms_dropped_as_printed")
    ]
    if not blocks:
        return None
    for block in blocks:
        block["state_comparison_count"] = len(block["state_comparisons"])
    payload: dict[str, Any] = {
        "source_line_in_job_block": comparison_heading + 1,
        "scope": (
            "AI/LF energies, S, Delta, and RMS values are copied from ORCA's labelled "
            "comparison table; no additional fit score or state assignment is inferred."
        ),
        "blocks": blocks,
    }
    if total_rms_error is not None:
        payload["total_rms_error_as_printed"] = dict(total_rms_error)
    return payload


def _parse_ailft(lines: list[str]) -> dict[str, Any] | None:
    headings = [
        (position, match)
        for position, line in enumerate(lines)
        if (match := _AILFT_HEADER_RE.match(line)) is not None
    ]
    sections: list[dict[str, Any]] = []
    for heading_index, (position, match) in enumerate(headings):
        end = headings[heading_index + 1][0] if heading_index + 1 < len(headings) else len(lines)
        section: dict[str, Any] = {
            "ordinal": len(sections) + 1,
            "source_line_in_job_block": position + 1,
            "method": match.group("method").strip(),
        }
        matrix = _parse_ailft_matrix(lines, position + 1, end)
        if matrix:
            section["one_electron_matrix"] = matrix
        slater_condon = _parse_ailft_parameter_table(
            lines,
            start=position + 1,
            end=end,
            heading="Slater-Condon Parameters (electronic repulsion) :",
        )
        if slater_condon:
            section["slater_condon_parameters"] = slater_condon
        racah = _parse_ailft_parameter_table(
            lines,
            start=position + 1,
            end=end,
            heading="Racah Parameters :",
        )
        if racah:
            section["racah_parameters"] = racah
        total_rms = next(
            (
                (line_number, rms)
                for line_number in range(position + 1, end)
                if (rms := _AILFT_TOTAL_RMS_RE.match(lines[line_number])) is not None
            ),
            None,
        )
        if total_rms is not None:
            line_number, rms = total_rms
            section["total_rms_error"] = {
                "ev": _as_float(rms.group("ev")),
                "cm_inverse": _as_float(rms.group("cm")),
                "source_line_in_job_block": line_number + 1,
            }
        fit_diagnostics = _parse_ailft_fit_diagnostics(
            lines,
            start=position + 1,
            end=end,
            total_rms_error=section.get("total_rms_error"),
        )
        if fit_diagnostics is not None:
            section["fit_diagnostics"] = fit_diagnostics
        if len(section) > 3:
            sections.append(section)
    return {"sections": sections} if sections else None


def _parse_orbital_representations(lines: list[str]) -> dict[str, Any] | None:
    reported_files: list[dict[str, str]] = []
    reported_keys: set[tuple[str, str]] = set()
    for line in lines:
        match = _REPORTED_ORBITAL_FILE_RE.match(line)
        if match is None:
            continue
        kind = _ORBITAL_FILE_KINDS[match.group("label").casefold()]
        filename = match.group("filename")
        key = (kind, filename.casefold())
        if key not in reported_keys:
            reported_files.append({"kind": kind, "filename": filename})
            reported_keys.add(key)

    qr_positions = [
        position
        for position, line in enumerate(lines)
        if line.strip().casefold() == "qr-mo generation"
    ]
    quasi_restricted: dict[str, Any] | None = None
    if qr_positions:
        qr_position = qr_positions[-1]
        energy_heading = next(
            (
                position
                for position in range(qr_position + 1, len(lines))
                if lines[position].strip().casefold()
                == "orbital energies of quasi-restricted mo's"
            ),
            None,
        )

        summary: dict[str, int] = {}
        summary_end = energy_heading if energy_heading is not None else len(lines)
        for line in lines[qr_position + 1 : summary_end]:
            match = _QRO_SUMMARY_RE.match(line)
            if match is not None:
                summary[_QRO_SUMMARY_FIELDS[match.group("key").casefold()]] = int(
                    match.group("value")
                )

        orbitals: list[dict[str, Any]] = []
        if energy_heading is not None:
            rows_started = False
            for line in lines[energy_heading + 1 :]:
                match = _QRO_ROW_RE.match(line)
                if match is not None:
                    row: dict[str, Any] = {
                        "index": int(match.group("index")),
                        "occupation": int(match.group("occupation")),
                        "energy_hartree": _as_float(match.group("energy_hartree")),
                        "energy_ev": _as_float(match.group("energy_ev")),
                    }
                    if match.group("alpha") is not None:
                        row["alpha_energy_ev_as_printed"] = _as_float(match.group("alpha"))
                        row["beta_energy_ev_as_printed"] = _as_float(match.group("beta"))
                    orbitals.append(row)
                    rows_started = True
                    continue
                if rows_started and line.strip():
                    break

        if summary or orbitals:
            quasi_restricted = {}
            if summary:
                quasi_restricted["summary"] = summary
            if orbitals:
                quasi_restricted["orbital_energies"] = orbitals

    if not reported_files and quasi_restricted is None:
        return None
    payload: dict[str, Any] = {}
    if reported_files:
        payload["reported_generated_files"] = reported_files
    if quasi_restricted is not None:
        payload["quasi_restricted"] = quasi_restricted
    return payload


def _parse_absorption_spectra(lines: list[str]) -> list[dict[str, Any]]:
    """Parse printed electric-dipole absorption energies and oscillator strengths."""

    title = "ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS"
    spectra: list[dict[str, Any]] = []
    for position, line in enumerate(lines):
        normalized_title = " ".join(line.strip().upper().split())
        if normalized_title not in {title, f"SOC CORRECTED {title}"}:
            continue
        spectrum_kind = (
            "soc_corrected"
            if normalized_title.startswith("SOC CORRECTED ")
            else "spin_free_or_scalar"
        )
        moment_scope = "unspecified"
        for prior in reversed(lines[max(0, position - 24) : position]):
            match = re.search(r"SPECTRUM FOR (.+?) TRANSITION MOMENTS", prior, re.IGNORECASE)
            if match:
                moment_scope = match.group(1).strip().casefold().replace(" ", "-")
                break
        transitions: list[dict[str, Any]] = []
        for row in lines[position + 1 :]:
            match = _ABSORPTION_ROW_RE.match(row)
            if match:
                transitions.append(
                    {
                        "initial_state": match.group("initial"),
                        "final_state": match.group("final"),
                        "energy_ev": _as_float(match.group("ev")),
                        "energy_cm_inverse": _as_float(match.group("cm")),
                        "wavelength_nm": _as_float(match.group("nm")),
                        "oscillator_strength": _as_float(match.group("oscillator_strength")),
                    }
                )
                continue
            if transitions:
                break
        if not transitions:
            continue
        energies = [float(item["energy_ev"]) for item in transitions]
        brightest = sorted(
            transitions,
            key=lambda item: (
                -float(item["oscillator_strength"]),
                float(item["energy_ev"]),
                str(item["initial_state"]),
                str(item["final_state"]),
            ),
        )[:16]
        spectra.append(
            {
                "spectrum_kind": spectrum_kind,
                "moment_scope": moment_scope,
                "intensity_semantics": (
                    "population_weighted_as_printed"
                    if spectrum_kind == "soc_corrected"
                    else "oscillator_strength_as_printed"
                ),
                "transition_count": len(transitions),
                "energy_range_ev": {"min": min(energies), "max": max(energies)},
                "brightest_transitions": [dict(item) for item in brightest],
                "transitions": transitions,
            }
        )
    return spectra


def _parse_excited_states(lines: list[str]) -> dict[str, Any] | None:
    spectra = _parse_absorption_spectra(lines)
    if not spectra:
        return None
    return {
        "absorption_spectra": spectra,
        "interpretation_scope": (
            "This parser covers labelled spin-free/scalar and SOC-corrected electric-dipole "
            "absorption tables. Absence here does not establish absence from ORCA output. "
            "A table is identified only by its printed heading; energies and intensities do "
            "not by themselves establish edge labels, core/valence character, ligand-field "
            "assignment, or charge transfer. Inspect the method-specific state and orbital "
            "evidence before assigning transitions."
        ),
    }


def extract_electronic_structure_facts(output_text: str) -> dict[str, Any]:
    """Extract exact numerical facts from stable, labelled ORCA output tables."""

    text = str(output_text or "")
    lines = text.splitlines()
    facts: dict[str, Any] = {}

    final_energy = _last_float(text, rf"FINAL SINGLE POINT ENERGY\s+({_FLOAT})")
    if final_energy is not None:
        facts["final_single_point_energy_hartree"] = final_energy

    spin = _parse_spin_contamination(lines)
    if spin is not None:
        facts["spin_contamination"] = spin

    atomic_populations: dict[str, Any] = {}
    for name, headers in {
        "mulliken": (
            "MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS",
            "MULLIKEN ATOMIC CHARGES",
        ),
        "loewdin": (
            "LOEWDIN ATOMIC CHARGES AND SPIN POPULATIONS",
            "LOEWDIN ATOMIC CHARGES",
        ),
    }.items():
        parsed = next(
            (value for header in headers if (value := _parse_atomic_population(lines, header)) is not None),
            None,
        )
        if parsed is not None:
            atomic_populations[name] = parsed
    if atomic_populations:
        facts["atomic_populations"] = atomic_populations

    orbital_energies = _parse_orbital_energies(lines)
    if orbital_energies is not None:
        facts["orbital_energies"] = orbital_energies

    natural_occupations = _parse_natural_occupations(lines)
    if natural_occupations is not None:
        facts["natural_occupations"] = natural_occupations

    casscf_active_space = _parse_casscf_active_space(lines)
    if casscf_active_space is not None:
        facts["casscf_active_space"] = casscf_active_space

    orbital_compositions = _parse_reduced_orbital_populations(lines)
    if orbital_compositions is not None:
        facts["orbital_compositions"] = orbital_compositions

    orbital_representations = _parse_orbital_representations(lines)
    if orbital_representations is not None:
        facts["orbital_representations"] = orbital_representations

    excited_states = _parse_excited_states(lines)
    if excited_states is not None:
        facts["excited_states"] = excited_states

    casscf = _parse_casscf(lines)
    if casscf is not None:
        facts["casscf"] = casscf
        if final_energy is not None:
            facts["final_single_point_energy_scope"] = (
                "Last job-level FINAL SINGLE POINT ENERGY; do not equate it with the "
                "CASSCF optimization energy or a spin-free CASSCF root without "
                "method-specific evidence."
            )

    nevpt2 = _parse_nevpt2(lines)
    if nevpt2 is not None:
        facts["nevpt2"] = nevpt2

    ailft = _parse_ailft(lines)
    if ailft is not None:
        facts["ailft"] = ailft

    facts["available_fields"] = sorted(facts)
    return facts


def _selected_indices(
    rows: list[dict[str, Any]],
    requested: list[int] | None,
    frontier_window: int,
) -> list[int]:
    available = {int(row["index"]) for row in rows}
    if requested is not None:
        return [index for index in requested if index in available]
    occupied = [int(row["index"]) for row in rows if float(row.get("occupation") or 0.0) > 0.0]
    virtual = [int(row["index"]) for row in rows if float(row.get("occupation") or 0.0) <= 0.0]
    return [*occupied[-frontier_window:], *virtual[:frontier_window]]


def _compact_contributions(contributions: Iterable[dict[str, Any]], limit: int = 8) -> list[dict[str, Any]]:
    ranked = sorted(
        (
            dict(item)
            for item in contributions
            if abs(float(item.get("percent") or 0.0)) > 0.0
        ),
        key=lambda item: abs(float(item.get("percent") or 0.0)),
        reverse=True,
    )
    return ranked[:limit]


def _ao_angular_shell(label: str) -> str:
    """Return the angular shell printed by ORCA's reduced population table."""

    normalized = "".join(str(label or "").casefold().split())
    return normalized[0] if normalized[:1] in {"s", "p", "d", "f", "g", "h", "i"} else normalized


def _printed_composition_totals(
    contributions: Iterable[dict[str, Any]],
    *,
    element_limit: int = 6,
    element_shell_limit: int = 8,
) -> dict[str, Any]:
    """Aggregate the contributions ORCA printed for one MO.

    A reduced-population table often prints several rows for one atom and
    shell.  Returning only the largest row invites callers to mistake one AO
    component for the total metal or ligand character.  These sums remain
    explicitly scoped to the printed rows because ORCA may omit tiny terms.
    """

    by_element: dict[str, float] = defaultdict(float)
    by_element_shell: dict[tuple[str, str], float] = defaultdict(float)
    printed_total = 0.0
    for item in contributions:
        if not isinstance(item, dict):
            continue
        percent = float(item.get("percent") or 0.0)
        if percent == 0.0:
            continue
        element = str(item.get("element") or "?")
        shell = _ao_angular_shell(str(item.get("ao") or "")) or "?"
        by_element[element] += percent
        by_element_shell[(element, shell)] += percent
        printed_total += percent

    element_rows = sorted(by_element.items(), key=lambda item: abs(item[1]), reverse=True)
    shell_rows = sorted(
        by_element_shell.items(), key=lambda item: abs(item[1]), reverse=True
    )
    payload: dict[str, Any] = {
        "scope": "sum_of_printed_reduced_population_rows",
        "printed_total_percent": round(printed_total, 6),
        "by_element": [
            {"element": element, "percent": round(percent, 6)}
            for element, percent in element_rows[:element_limit]
        ],
        "by_element_and_angular_shell": [
            {"element": element, "shell": shell, "percent": round(percent, 6)}
            for (element, shell), percent in shell_rows[:element_shell_limit]
        ],
    }
    if len(element_rows) > element_limit:
        payload["by_element_truncated"] = True
    if len(shell_rows) > element_shell_limit:
        payload["by_element_and_angular_shell_truncated"] = True
    return payload


def _ao_matches(ao: str, requested_labels: list[str] | None) -> bool:
    if not requested_labels:
        return True
    candidate = "".join(str(ao or "").casefold().split())
    for label in requested_labels:
        normalized = "".join(str(label or "").casefold().split())
        if normalized in {"s", "p", "d", "f", "g", "h", "i"}:
            if candidate.startswith(normalized):
                return True
        elif candidate == normalized:
            return True
    return False


def _top_mos_for_atoms(
    compositions_by_channel: dict[str, dict[int, dict[str, Any]]],
    *,
    atom_indices: list[int],
    ao_labels: list[str] | None,
    limit: int,
) -> dict[str, Any]:
    requested_atoms = set(atom_indices)
    channels: dict[str, Any] = {}
    for channel, indexed_rows in compositions_by_channel.items():
        matches: list[dict[str, Any]] = []
        for index, row in indexed_rows.items():
            all_contributions = [
                dict(item)
                for item in row.get("contributions") or []
                if isinstance(item, dict)
                and abs(float(item.get("percent") or 0.0)) > 0.0
            ]
            contributions = [
                dict(item)
                for item in all_contributions
                if int(item.get("atom_index", -1)) in requested_atoms
                and _ao_matches(str(item.get("ao") or ""), ao_labels)
            ]
            if not contributions:
                continue
            match = {
                "index": index,
                "selected_contribution_percent": round(
                    sum(float(item.get("percent") or 0.0) for item in contributions),
                    6,
                ),
                "top_contributions": _compact_contributions(all_contributions, limit=3),
                "printed_composition_totals": _printed_composition_totals(
                    all_contributions
                ),
            }
            for key in ("energy_hartree", "occupation"):
                if key in row:
                    match[key] = row[key]
            matches.append(match)

        occupied = [
            item for item in matches if float(item.get("occupation") or 0.0) > 0.0
        ]
        virtual = [
            item for item in matches if float(item.get("occupation") or 0.0) <= 0.0
        ]
        occupied.sort(
            key=lambda item: (
                -abs(float(item["selected_contribution_percent"])),
                float(item["energy_hartree"])
                if item.get("energy_hartree") is not None
                else float("inf"),
                int(item["index"]),
            )
        )
        virtual.sort(
            key=lambda item: (
                float(item["energy_hartree"])
                if item.get("energy_hartree") is not None
                else float("inf"),
                -abs(float(item["selected_contribution_percent"])),
                int(item["index"]),
            )
        )
        occupied_limit = min(len(occupied), (limit + 1) // 2)
        virtual_limit = min(len(virtual), limit // 2)
        remaining = limit - occupied_limit - virtual_limit
        if remaining and len(occupied) > occupied_limit:
            added = min(remaining, len(occupied) - occupied_limit)
            occupied_limit += added
            remaining -= added
        if remaining and len(virtual) > virtual_limit:
            virtual_limit += min(remaining, len(virtual) - virtual_limit)

        channel_payload: dict[str, Any] = {
            "nonzero_match_counts": {
                "occupied": len(occupied),
                "virtual": len(virtual),
            },
            "occupied_by_selected_character": occupied[:occupied_limit],
            "low_energy_virtual": virtual[:virtual_limit],
        }
        if len(occupied) > occupied_limit:
            channel_payload["occupied_by_selected_character_truncated"] = True
        if len(virtual) > virtual_limit:
            channel_payload["low_energy_virtual_truncated"] = True
        channels[channel] = channel_payload

    payload: dict[str, Any] = {
        "atom_indices": atom_indices,
        "ao_labels": ao_labels or ["all"],
        "channels": channels,
    }
    if any(re.fullmatch(r"\d+[spdfghi]", str(label or "").casefold()) for label in ao_labels or []):
        payload["ao_label_scope"] = (
            "ORCA's reduced-population rows label angular functions (for example p or d) "
            "but do not retain principal quantum numbers. Retry with the angular label and "
            "use orbital energy plus atom-resolved composition to distinguish core shells."
        )
    if set(channels) & {"alpha", "beta"}:
        payload["orbital_index_semantics"] = {
            "representation": "unrestricted_spin_orbitals",
            "index_scope": "channel_local",
            "usable_for_spatial_active_selection": False,
            "index_note": (
                "Alpha and beta indices belong to separate unrestricted spin-orbital sets; "
                "equal or different indices do not identify one shared spatial orbital."
            ),
            "occupation_note": (
                "Each 0/1 value is a spin-orbital occupation, not a natural/spatial-orbital "
                "occupation or an active-electron count."
            ),
            "active_space_note": (
                "These population-ranked candidates do not select or verify CASSCF spatial "
                "active orbitals."
            ),
        }
    else:
        payload["orbital_index_semantics"] = {
            "representation": "restricted_spatial_orbitals",
            "index_scope": "shared_spatial_orbitals",
        }
    return payload


def _compact_casscf(casscf: dict[str, Any]) -> dict[str, Any]:
    compact: dict[str, Any] = {}
    energy_scope = casscf.get("energy_scope")
    if isinstance(energy_scope, dict):
        compact["energy_scope"] = dict(energy_scope)
    if casscf.get("configuration_scope"):
        compact["configuration_scope"] = casscf["configuration_scope"]
    state_identity_scope = casscf.get("state_identity_scope")
    if isinstance(state_identity_scope, dict):
        compact["state_identity_scope"] = dict(state_identity_scope)
    final_energies = [
        dict(item)
        for item in casscf.get("final_energy_observations") or []
        if isinstance(item, dict)
    ]
    if final_energies:
        compact["final_energy_observation_count"] = len(final_energies)
        compact["final_energy_observations"] = final_energies[-4:]
        if len(final_energies) > 4:
            compact["final_energy_observations_truncated"] = True

    state_sections = [
        dict(item)
        for item in casscf.get("state_sections") or []
        if isinstance(item, dict)
    ]
    if state_sections:
        compact_sections: list[dict[str, Any]] = []
        for source in state_sections[-4:]:
            item = {
                key: source[key]
                for key in (
                    "ordinal",
                    "source_line_in_job_block",
                    "block",
                    "multiplicity",
                    "declared_nroots",
                    "relative_energy_scope",
                )
                if key in source
            }
            roots = []
            for source_root in source.get("roots") or []:
                if not isinstance(source_root, dict):
                    continue
                root = {
                    key: value
                    for key, value in source_root.items()
                    if key not in {
                        "configurations_as_printed",
                        "source_line_in_job_block",
                    }
                }
                configurations = [
                    dict(configuration)
                    for configuration in source_root.get("configurations_as_printed") or []
                    if isinstance(configuration, dict)
                ]
                if configurations:
                    root["printed_configuration_count"] = len(configurations)
                    root["leading_configurations_as_printed"] = [
                        {
                            key: configuration[key]
                            for key in (
                                "weight_as_printed",
                                "active_space_occupation",
                            )
                            if key in configuration
                        }
                        for configuration in configurations[:2]
                    ]
                    if len(configurations) > 2:
                        root["configurations_truncated"] = True
                roots.append(root)
            item["parsed_root_count"] = len(roots)
            item["roots"] = roots[:6]
            if len(roots) > 6:
                item["roots_truncated"] = True
            compact_sections.append(item)
        compact["state_section_count"] = len(state_sections)
        compact["state_sections"] = compact_sections
        if len(state_sections) > len(compact_sections):
            compact["state_sections_truncated"] = True

    transition_sets = [
        dict(item)
        for item in casscf.get("sa_transition_energy_sets") or []
        if isinstance(item, dict)
    ]
    if transition_sets:
        compact_sets: list[dict[str, Any]] = []
        for source in transition_sets[-2:]:
            item = {
                key: source[key]
                for key in ("ordinal", "source_line_in_job_block", "reference")
                if key in source
            }
            transitions = [
                dict(row)
                for row in source.get("transitions") or []
                if isinstance(row, dict)
            ]
            item["transition_count"] = len(transitions)
            item["transitions"] = transitions[:12]
            if len(transitions) > 12:
                item["transitions_truncated"] = True
            compact_sets.append(item)
        compact["sa_transition_energy_set_count"] = len(transition_sets)
        compact["sa_transition_energy_sets"] = compact_sets
        if len(transition_sets) > len(compact_sets):
            compact["sa_transition_energy_sets_truncated"] = True
    return compact


def _compact_active_orbitals(
    *,
    active_space: dict[str, Any],
    natural_occupations: dict[str, Any] | None,
    orbital_compositions: dict[str, Any] | None,
    requested_indices: list[int] | None,
) -> dict[str, Any] | None:
    """Join runtime active-space identity, occupations, and MO composition.

    ORCA prints these facts in separate labelled sections.  Joining rows by the
    runtime-reported active range removes a needless inference burden while
    leaving every scientific interpretation to the caller.
    """

    effective = active_space.get("effective")
    active_range = effective.get("active_orbital_range") if isinstance(effective, dict) else None
    if not isinstance(active_range, dict):
        return None
    first = active_range.get("first")
    last = active_range.get("last")
    if not isinstance(first, int) or not isinstance(last, int) or first > last:
        return None

    active_indices = list(range(first, last + 1))
    if requested_indices is not None:
        requested = set(requested_indices)
        active_indices = [index for index in active_indices if index in requested]
    active_indices = active_indices[:24]

    occupation_by_index: dict[int, float] = {}
    occupation_source: dict[str, Any] | None = None
    if isinstance(natural_occupations, dict):
        observations = [
            item
            for item in natural_occupations.get("casscf_active_space_observations") or []
            if isinstance(item, dict)
        ]
        if observations:
            last_observation = observations[-1]
            values = list(last_observation.get("occupations_in_active_space_order") or [])
            if len(values) == last - first + 1:
                occupation_by_index = {
                    index: float(values[index - first]) for index in range(first, last + 1)
                }
                occupation_source = {
                    "label": "last printed N(occ) row",
                    "source_line_in_job_block": last_observation.get(
                        "source_line_in_job_block"
                    ),
                    "scope": natural_occupations.get("casscf_observation_scope"),
                }

    composition_channels: dict[str, dict[int, dict[str, Any]]] = {}
    if isinstance(orbital_compositions, dict):
        for channel, rows in (orbital_compositions.get("channels") or {}).items():
            if not isinstance(rows, list):
                continue
            composition_channels[str(channel)] = {
                int(row["index"]): row
                for row in rows
                if isinstance(row, dict) and row.get("index") is not None
            }

    rows: list[dict[str, Any]] = []
    for index in active_indices:
        item: dict[str, Any] = {"index": index}
        if index in occupation_by_index:
            item["natural_occupation"] = occupation_by_index[index]
        for channel, indexed_rows in composition_channels.items():
            source_row = indexed_rows.get(index)
            if source_row is None:
                continue
            channel_facts: dict[str, Any] = {}
            if source_row.get("energy_hartree") is not None:
                channel_facts["energy_hartree"] = source_row["energy_hartree"]
            contributions = _compact_contributions(
                source_row.get("contributions") or [], limit=2
            )
            if contributions:
                channel_facts["top_contributions"] = contributions
                channel_facts["printed_composition_totals"] = (
                    _printed_composition_totals(source_row.get("contributions") or [])
                )
            if channel_facts:
                item.setdefault("channels", {})[channel] = channel_facts
        rows.append(item)

    if not rows or not any(len(item) > 1 for item in rows):
        return None
    payload: dict[str, Any] = {
        "effective_range": {key: active_range[key] for key in ("first", "last", "count_as_printed") if key in active_range},
        "selection_scope": (
            "requested_active_subset"
            if requested_indices is not None
            else "complete_effective_active_range"
        ),
        "row_count": len(rows),
        "rows": rows,
        "composition_source": (
            str(orbital_compositions.get("source_label") or "")
            if isinstance(orbital_compositions, dict)
            else ""
        ),
        "composition_scheme": (
            orbital_compositions.get("scheme")
            if isinstance(orbital_compositions, dict)
            else None
        ),
        "composition_units": (
            orbital_compositions.get("units")
            if isinstance(orbital_compositions, dict)
            else None
        ),
        "scope": (
            "Rows join printed facts by the runtime active-orbital index. Composition, not "
            "occupation or energy alone, is the evidence for spatial orbital character."
        ),
    }
    indices_with_composition = [
        int(row["index"])
        for row in rows
        if isinstance(row.get("channels"), dict) and row["channels"]
    ]
    missing_composition_indices = [
        int(row["index"])
        for row in rows
        if not isinstance(row.get("channels"), dict) or not row["channels"]
    ]
    payload["composition_coverage"] = {
        "status": (
            "complete"
            if indices_with_composition and not missing_composition_indices
            else "partial"
            if indices_with_composition
            else "missing"
        ),
        "orbital_indices_with_composition": indices_with_composition,
        "missing_orbital_indices": missing_composition_indices,
    }
    if occupation_source:
        payload["occupation_source"] = occupation_source
    if len(range(first, last + 1)) > 24 and requested_indices is None:
        payload["rows_truncated"] = True
        payload["row_limit"] = 24
    return payload


def _compact_nevpt2(nevpt2: dict[str, Any]) -> dict[str, Any]:
    energy_sets = [
        dict(item)
        for item in nevpt2.get("energy_sets") or []
        if isinstance(item, dict)
    ]
    compact_sets: list[dict[str, Any]] = []
    for source in energy_sets[-2:]:
        item = {
            key: source[key]
            for key in (
                "ordinal",
                "method_label_as_printed",
                "source_line_in_job_block",
                "transition_source_line_in_job_block",
                "root_count",
                "transition_count",
                "reference_state",
                "relative_energy_zero",
                "index_semantics",
                "row_count_consistency",
            )
            if key in source
        }
        total_energies = [
            dict(row)
            for row in source.get("total_energies") or []
            if isinstance(row, dict)
        ]
        transitions = [
            dict(row)
            for row in source.get("transitions") or []
            if isinstance(row, dict)
        ]
        item["total_energies"] = total_energies[:12]
        item["transitions"] = transitions[:12]
        if len(total_energies) > 12:
            item["total_energies_truncated"] = True
        if len(transitions) > 12:
            item["transitions_truncated"] = True
        compact_sets.append(item)
    payload: dict[str, Any] = {
        "energy_set_count": len(energy_sets),
        "energy_sets": compact_sets,
    }
    if len(energy_sets) > len(compact_sets):
        payload["energy_sets_truncated"] = True
    return payload


def _compact_ailft(ailft: dict[str, Any]) -> dict[str, Any]:
    sections = [
        dict(item)
        for item in ailft.get("sections") or []
        if isinstance(item, dict)
    ]
    compact_sections: list[dict[str, Any]] = []
    for source in sections[-2:]:
        item = {
            key: source[key]
            for key in ("ordinal", "source_line_in_job_block", "method", "total_rms_error")
            if key in source
        }
        matrix = source.get("one_electron_matrix")
        if isinstance(matrix, dict):
            labels = [str(label) for label in matrix.get("column_labels") or []]
            rows = [dict(row) for row in matrix.get("rows") or [] if isinstance(row, dict)]
            item["one_electron_matrix"] = {
                "matrix_order": len(labels),
                "column_labels": labels[:8],
                "rows": [
                    {
                        "label": row.get("label"),
                        "values_hartree": list(row.get("values_hartree") or [])[:8],
                    }
                    for row in rows[:8]
                ],
                "units": matrix.get("units"),
            }
            if len(labels) > 8 or len(rows) > 8:
                item["one_electron_matrix"]["matrix_truncated"] = True
        for key in ("slater_condon_parameters", "racah_parameters"):
            parameters = [
                dict(parameter)
                for parameter in source.get(key) or []
                if isinstance(parameter, dict)
            ]
            if parameters:
                item[key] = parameters[:16]
                if len(parameters) > 16:
                    item[f"{key}_truncated"] = True
        fit_diagnostics = source.get("fit_diagnostics")
        if isinstance(fit_diagnostics, dict):
            compact_fit: dict[str, Any] = {
                key: fit_diagnostics[key]
                for key in ("source_line_in_job_block", "scope")
                if key in fit_diagnostics
            }
            compact_blocks: list[dict[str, Any]] = []
            for source_block in fit_diagnostics.get("blocks") or []:
                if not isinstance(source_block, dict):
                    continue
                block = {
                    key: source_block[key]
                    for key in (
                        "block",
                        "source_line_in_job_block",
                        "state_comparison_count",
                        "reference_energy_rms_dropped_as_printed",
                        "rms_error_as_printed",
                    )
                    if key in source_block
                }
                comparisons = [
                    dict(comparison)
                    for comparison in source_block.get("state_comparisons") or []
                    if isinstance(comparison, dict)
                ]
                block["state_comparisons"] = [
                    {
                        key: comparison[key]
                        for key in (
                            "ai_root",
                            "ai_energy_ev",
                            "lf_root",
                            "lf_energy_ev",
                            "s_as_printed",
                            "delta_ev_as_printed",
                        )
                        if key in comparison
                    }
                    for comparison in comparisons[:3]
                ]
                if len(comparisons) > 3:
                    block["state_comparisons_truncated"] = True
                compact_blocks.append(block)
            if compact_blocks:
                compact_fit["blocks"] = compact_blocks
                item["fit_diagnostics"] = compact_fit
        compact_sections.append(item)
    payload: dict[str, Any] = {
        "section_count": len(sections),
        "sections": compact_sections,
    }
    if len(sections) > len(compact_sections):
        payload["sections_truncated"] = True
    return payload


def _compact_orbital_representations(
    orbital_representations: dict[str, Any],
) -> dict[str, Any]:
    compact: dict[str, Any] = {}
    reported_files = [
        dict(item)
        for item in orbital_representations.get("reported_generated_files") or []
        if isinstance(item, dict)
    ]
    if reported_files:
        compact["reported_generated_files"] = reported_files[:8]
        if len(reported_files) > 8:
            compact["reported_generated_files_truncated"] = True

    quasi_restricted = orbital_representations.get("quasi_restricted")
    if isinstance(quasi_restricted, dict):
        qro: dict[str, Any] = {
            "representation": "quasi_restricted_spatial_orbitals",
        }
        summary = quasi_restricted.get("summary")
        if isinstance(summary, dict):
            qro["summary"] = dict(summary)
        orbitals = [
            dict(item)
            for item in quasi_restricted.get("orbital_energies") or []
            if isinstance(item, dict)
        ]
        doubly_occupied = [item for item in orbitals if item.get("occupation") == 2]
        singly_occupied = [item for item in orbitals if item.get("occupation") == 1]
        virtual = [item for item in orbitals if item.get("occupation") == 0]
        if doubly_occupied:
            qro["last_doubly_occupied_orbital"] = doubly_occupied[-1]
        if singly_occupied:
            qro["singly_occupied_orbitals"] = singly_occupied[:16]
            if len(singly_occupied) > 16:
                qro["singly_occupied_orbitals_truncated"] = True
        if virtual:
            qro["first_virtual_orbital"] = virtual[0]
        qro["composition_note"] = (
            "No per-QRO atom/AO composition is printed in this table; QRO occupation and "
            "energy do not establish orbital character."
        )
        compact["quasi_restricted"] = qro
    return compact


def compact_electronic_structure_facts(
    facts: dict[str, Any],
    *,
    atom_indices: list[int] | None = None,
    orbital_indices: list[int] | None = None,
    ao_labels: list[str] | None = None,
    top_mos: int = 8,
    frontier_window: int = 2,
    atom_limit: int = 12,
) -> dict[str, Any]:
    """Create a bounded prompt-facing view while preserving exact values."""

    compact: dict[str, Any] = {
        key: facts[key]
        for key in (
            "final_single_point_energy_hartree",
            "final_single_point_energy_scope",
            "spin_contamination",
            "available_fields",
        )
        if key in facts
    }

    active_space = facts.get("casscf_active_space")
    if isinstance(active_space, dict):
        compact["casscf_active_space"] = active_space

    excited_states = facts.get("excited_states")
    if isinstance(excited_states, dict):
        compact_excited: dict[str, Any] = {
            "interpretation_scope": excited_states.get("interpretation_scope")
        }
        spectra = [
            item
            for item in excited_states.get("absorption_spectra") or []
            if isinstance(item, dict)
        ]
        if spectra:
            compact_spectra: list[dict[str, Any]] = []
            for source in spectra[-4:]:
                transitions = [
                    dict(item)
                    for item in source.get("transitions") or []
                    if isinstance(item, dict)
                ]
                brightest = [
                    dict(item)
                    for item in source.get("brightest_transitions") or []
                    if isinstance(item, dict)
                ][:12]
                compact_spectra.append(
                    {
                        **{
                            key: source[key]
                            for key in (
                                "spectrum_kind",
                                "moment_scope",
                                "intensity_semantics",
                                "transition_count",
                                "energy_range_ev",
                            )
                            if key in source
                        },
                        "first_transitions": transitions[:8],
                        "brightest_transitions": brightest,
                        **(
                            {"transitions_truncated": True}
                            if len(transitions) > 8
                            else {}
                        ),
                    }
                )
            compact_excited["absorption_spectra"] = compact_spectra
            # Preserve the former singular field for existing callers while
            # exposing every labelled spectrum separately above.
            compact_excited["absorption_spectrum"] = compact_spectra[-1]
        compact["excited_states"] = compact_excited

    default_active_indices: list[int] | None = None
    default_active_indices_truncated = False
    if orbital_indices is None and isinstance(active_space, dict):
        effective = active_space.get("effective")
        active_range = effective.get("active_orbital_range") if isinstance(effective, dict) else None
        if isinstance(active_range, dict):
            first = active_range.get("first")
            last = active_range.get("last")
            if isinstance(first, int) and isinstance(last, int) and first <= last:
                all_active_indices = list(range(first, last + 1))
                default_active_indices = all_active_indices[:24]
                default_active_indices_truncated = len(all_active_indices) > len(default_active_indices)
    selected_orbital_indices = (
        orbital_indices if orbital_indices is not None else default_active_indices
    )

    populations = facts.get("atomic_populations")
    if isinstance(populations, dict):
        compact_populations: dict[str, Any] = {}
        for scheme, payload in populations.items():
            if not isinstance(payload, dict):
                continue
            atoms = [dict(row) for row in payload.get("atoms") or [] if isinstance(row, dict)]
            if atom_indices is not None:
                selected = [row for row in atoms if int(row.get("index", -1)) in atom_indices]
            else:
                selected = atoms[:atom_limit]
            item = {"atom_count": len(atoms), "atoms": selected}
            for key in ("sum_charge", "sum_spin_population"):
                if key in payload:
                    item[key] = payload[key]
            if atom_indices is None and len(atoms) > len(selected):
                item["atoms_truncated"] = True
            elif atom_indices is not None:
                found = {int(row.get("index", -1)) for row in selected}
                missing = [index for index in atom_indices if index not in found]
                if missing:
                    item["missing_requested_atom_indices"] = missing
            compact_populations[str(scheme)] = item
        if compact_populations:
            compact["atomic_populations"] = compact_populations

    compositions_by_channel: dict[str, dict[int, dict[str, Any]]] = {}
    compositions = facts.get("orbital_compositions")
    targeted_candidate_query = atom_indices is not None and orbital_indices is None
    if isinstance(compositions, dict):
        compositions_by_channel = {
            str(channel): {
                int(row["index"]): row
                for row in rows
                if isinstance(row, dict) and row.get("index") is not None
            }
            for channel, rows in (compositions.get("channels") or {}).items()
            if isinstance(rows, list)
        }

    orbital_payload = facts.get("orbital_energies")
    if isinstance(orbital_payload, dict):
        compact_channels: dict[str, Any] = {}
        for channel, source_rows in (orbital_payload.get("channels") or {}).items():
            rows = [dict(row) for row in source_rows if isinstance(row, dict)]
            selected_indices = _selected_indices(rows, selected_orbital_indices, frontier_window)
            selected_rows: list[dict[str, Any]] = []
            for row in rows:
                index = int(row.get("index", -1))
                if index not in selected_indices:
                    continue
                selected = dict(row)
                selected_rows.append(selected)
            occupied = [row for row in rows if float(row.get("occupation") or 0.0) > 0.0]
            virtual = [row for row in rows if float(row.get("occupation") or 0.0) <= 0.0]
            item: dict[str, Any] = {"printed_orbital_count": len(rows)}
            if not targeted_candidate_query:
                item["selected"] = selected_rows
            if occupied:
                item["highest_occupied"] = occupied[-1]
            if virtual:
                item["lowest_unoccupied"] = virtual[0]
            if orbital_indices is not None:
                missing = [index for index in orbital_indices if index not in {int(row["index"]) for row in rows}]
                if missing:
                    item["missing_requested_orbital_indices"] = missing
            compact_channels[str(channel)] = item
        compact["orbital_energies"] = {"channels": compact_channels}
        for key in ("virtual_orbitals_printed_per_channel", "virtual_space_truncated_in_output"):
            if key in orbital_payload:
                compact["orbital_energies"][key] = orbital_payload[key]

    if isinstance(compositions, dict) and compositions_by_channel:
        compact_composition_channels: dict[str, Any] = {}
        for channel, indexed_rows in compositions_by_channel.items():
            rows = [indexed_rows[index] for index in sorted(indexed_rows)]
            selected_indices = _selected_indices(rows, selected_orbital_indices, frontier_window)
            selected_rows = []
            for row in rows:
                if int(row["index"]) not in selected_indices:
                    continue
                selected = {
                    key: row[key]
                    for key in ("index", "energy_hartree", "occupation")
                    if key in row
                }
                selected["top_contributions"] = _compact_contributions(
                    row.get("contributions") or []
                )
                selected["printed_composition_totals"] = _printed_composition_totals(
                    row.get("contributions") or []
                )
                selected_rows.append(selected)
            item: dict[str, Any] = {"printed_orbital_count": len(rows)}
            if not targeted_candidate_query:
                item["selected"] = selected_rows
            if orbital_indices is not None:
                missing = [index for index in orbital_indices if index not in indexed_rows]
                if missing:
                    item["missing_requested_orbital_indices"] = missing
            compact_composition_channels[channel] = item
        compact_compositions: dict[str, Any] = {
            "scheme": compositions.get("scheme"),
            "units": compositions.get("units"),
            "channels": compact_composition_channels,
        }
        if compositions.get("source_label"):
            compact_compositions["source_label"] = compositions["source_label"]
        compact["orbital_compositions"] = compact_compositions
        if default_active_indices is not None:
            compact["orbital_compositions"]["default_selection"] = (
                "effective_active_orbital_range"
            )
            if default_active_indices_truncated:
                compact["orbital_compositions"]["default_selection_truncated"] = True
                compact["orbital_compositions"]["default_selection_limit"] = 24
        if atom_indices is not None:
            compact["top_mos_for_selected_atoms"] = _top_mos_for_atoms(
                compositions_by_channel,
                atom_indices=atom_indices,
                ao_labels=ao_labels,
                limit=top_mos,
            )

    orbital_representations = facts.get("orbital_representations")
    if isinstance(orbital_representations, dict):
        compact["orbital_representations"] = _compact_orbital_representations(
            orbital_representations
        )

    natural = facts.get("natural_occupations")
    if isinstance(natural, dict):
        compact_natural: dict[str, Any] = {}
        indexed_sets = [dict(item) for item in natural.get("indexed_sets") or [] if isinstance(item, dict)]
        if indexed_sets:
            compact_sets = []
            for source_set in indexed_sets[-2:]:
                item = {key: source_set[key] for key in ("ordinal", "source_label", "source_line_in_job_block") if key in source_set}
                orbitals = [dict(row) for row in source_set.get("orbitals") or [] if isinstance(row, dict)]
                if orbital_indices is not None:
                    item["orbitals"] = [
                        row for row in orbitals if int(row.get("index", -1)) in orbital_indices
                    ]
                else:
                    item["orbitals"] = orbitals[:24]
                    if len(orbitals) > 24:
                        item["orbitals_truncated"] = True
                compact_sets.append(item)
            compact_natural["indexed_set_count"] = len(indexed_sets)
            compact_natural["indexed_sets"] = compact_sets
        casscf_observations = [
            dict(item)
            for item in natural.get("casscf_active_space_observations") or []
            if isinstance(item, dict)
        ]
        if casscf_observations:
            compact_natural["casscf_observation_count"] = len(casscf_observations)
            last_observation = casscf_observations[-1]
            occupation_values = list(
                last_observation.get("occupations_in_active_space_order") or []
            )
            if len(occupation_values) > 24:
                last_observation["occupations_in_active_space_order"] = occupation_values[:24]
                last_observation["occupations_truncated"] = True
                last_observation["occupation_value_limit"] = 24
            compact_natural["last_casscf_observation"] = last_observation
            compact_natural["casscf_observation_scope"] = natural.get("casscf_observation_scope")
        compact["natural_occupations"] = compact_natural

    if isinstance(active_space, dict):
        active_orbitals = _compact_active_orbitals(
            active_space=active_space,
            natural_occupations=natural if isinstance(natural, dict) else None,
            orbital_compositions=compositions if isinstance(compositions, dict) else None,
            requested_indices=orbital_indices,
        )
        if active_orbitals is not None:
            compact["active_orbitals"] = active_orbitals

    casscf = facts.get("casscf")
    if isinstance(casscf, dict):
        compact["casscf"] = _compact_casscf(casscf)

    nevpt2 = facts.get("nevpt2")
    if isinstance(nevpt2, dict):
        compact["nevpt2"] = _compact_nevpt2(nevpt2)

    ailft = facts.get("ailft")
    if isinstance(ailft, dict):
        compact["ailft"] = _compact_ailft(ailft)

    compact["multireference_tables"] = {
        "casscf_available": isinstance(casscf, dict),
        "nevpt2_available": isinstance(nevpt2, dict),
        "ailft_available": isinstance(ailft, dict),
    }

    compact["orbital_composition_available"] = bool(compositions_by_channel)
    return compact
