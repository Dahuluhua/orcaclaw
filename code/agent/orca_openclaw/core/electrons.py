from __future__ import annotations

import re
from pathlib import Path


_PERIODIC_SYMBOLS = (
    "", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn", "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds", "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
)
_ATOMIC_NUMBERS = {symbol: number for number, symbol in enumerate(_PERIODIC_SYMBOLS) if symbol}


def xyz_electron_count(path: Path, charge: int) -> int:
    return xyz_text_electron_count(path.read_text(encoding="utf-8", errors="strict"), charge, label=path.name)


def xyz_text_electron_count(text: str, charge: int, *, label: str = "XYZ") -> int:
    lines = text.splitlines()
    if not lines:
        raise ValueError(f"XYZ file is empty: {label}")
    try:
        atom_count = int(lines[0].strip())
    except ValueError as exc:
        raise ValueError(f"XYZ first line must be an atom count: {label}") from exc
    atom_lines = [line for line in lines[2:] if line.strip()]
    if len(atom_lines) != atom_count:
        raise ValueError(f"XYZ atom count mismatch for {label}: header={atom_count}, coordinates={len(atom_lines)}")
    nuclear_charge = 0
    for index, line in enumerate(atom_lines, start=1):
        fields = line.split()
        if len(fields) < 4:
            raise ValueError(f"Malformed XYZ coordinate line {index} in {label}")
        raw_symbol = re.sub(r"[^A-Za-z]", "", fields[0])
        symbol = raw_symbol[:1].upper() + raw_symbol[1:].lower()
        atomic_number = _ATOMIC_NUMBERS.get(symbol)
        if atomic_number is None:
            raise ValueError(f"Unknown element {fields[0]!r} in {label}")
        nuclear_charge += atomic_number
    electrons = nuclear_charge - int(charge)
    if electrons <= 0:
        raise ValueError(f"Non-positive electron count ({electrons}) for {label}")
    return electrons


def validate_electron_multiplicity(path: Path, charge: int, multiplicity: int) -> int:
    electrons = xyz_electron_count(path, charge)
    validate_electron_multiplicity_values(electrons, charge, multiplicity, label=path.name)
    return electrons


def validate_electron_multiplicity_values(
    electrons: int,
    charge: int,
    multiplicity: int,
    *,
    label: str = "XYZ",
) -> None:
    if multiplicity <= 0:
        raise ValueError(f"Multiplicity must be positive for {label}")
    if electrons % 2 == multiplicity % 2:
        raise ValueError(
            f"Impossible charge/multiplicity for {label}: charge={charge}, "
            f"multiplicity={multiplicity}, electrons={electrons}. "
            "Even electrons require odd multiplicity; odd electrons require even multiplicity."
        )
