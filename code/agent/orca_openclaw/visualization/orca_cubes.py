from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, Iterable

_PERIODIC_SYMBOLS = [
    "", "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne",
    "Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca",
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Ga", "Ge", "As", "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr",
    "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In", "Sn",
    "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd",
    "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb",
    "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Tl", "Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th",
    "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm",
    "Md", "No", "Lr", "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds",
    "Rg", "Cn", "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
]
_ATOMIC_NUMBERS = {symbol.casefold(): z for z, symbol in enumerate(_PERIODIC_SYMBOLS) if symbol}


_XYZFILE_RE = re.compile(
    r"(?im)^\s*\*\s*xyzfile\s+(-?\d+)\s+(\d+)\s+['\"]?([^'\"\s]+)['\"]?\s*$"
)
_INLINE_START_RE = re.compile(r"(?im)^\s*\*\s*xyz\s+(-?\d+)\s+(\d+)\s*$")
_PLOTS_BLOCK_RE = re.compile(r"(?is)(^|\n)\s*%plots\b.*?\n\s*end\s*(?=\n|$)")

_ALLOWED_REQUESTS = {
    "homo",
    "lumo",
    "frontier_orbitals",
    "electron_density",
    "spin_density",
    "esp",
}


def normalize_plot_requests(requests: Iterable[str] | None) -> list[str]:
    raw = [str(x or "").strip().casefold().replace("-", "_").replace(" ", "_") for x in (requests or [])]
    aliases = {
        "frontier": "frontier_orbitals",
        "mo": "frontier_orbitals",
        "mos": "frontier_orbitals",
        "orbitals": "frontier_orbitals",
        # Open-shell callers often phrase the request in terms of one alpha/beta
        # frontier orbital or the SOMO. The planner always emits the complete
        # alpha/beta frontier set for an unrestricted open-shell calculation, so
        # normalize these intent aliases to the safe aggregate request.
        "alpha_homo": "frontier_orbitals",
        "homo_alpha": "frontier_orbitals",
        "alpha_lumo": "frontier_orbitals",
        "lumo_alpha": "frontier_orbitals",
        "beta_homo": "frontier_orbitals",
        "homo_beta": "frontier_orbitals",
        "beta_lumo": "frontier_orbitals",
        "lumo_beta": "frontier_orbitals",
        "somo": "frontier_orbitals",
        "alpha_somo": "frontier_orbitals",
        "density": "electron_density",
        "eldens": "electron_density",
        "spindens": "spin_density",
        "electrostatic_potential": "esp",
        "mep": "esp",
    }
    normalized: list[str] = []
    for item in raw:
        item = aliases.get(item, item)
        if item and item not in normalized:
            normalized.append(item)
    return normalized


def _symbols_from_xyz(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    try:
        count = int(lines[0].strip())
    except Exception as exc:
        raise ValueError(f"Invalid XYZ atom count in {path}") from exc
    symbols: list[str] = []
    for line in lines[2 : 2 + count]:
        parts = line.split()
        if not parts:
            continue
        symbols.append(parts[0])
    if len(symbols) != count:
        raise ValueError(f"XYZ atom count mismatch in {path}")
    return symbols


def _inline_symbols(input_text: str, start_match: re.Match[str]) -> list[str]:
    tail = input_text[start_match.end() :]
    symbols: list[str] = []
    for line in tail.splitlines():
        stripped = line.strip()
        if stripped == "*":
            break
        if not stripped or stripped.startswith("#"):
            continue
        parts = stripped.split()
        if len(parts) >= 4:
            symbols.append(parts[0])
    if not symbols:
        raise ValueError("Inline XYZ block contains no atoms.")
    return symbols


def molecular_electron_metadata(input_text: str, artifact_root: Path) -> Dict[str, Any]:
    xyzfile = _XYZFILE_RE.search(input_text)
    if xyzfile:
        charge = int(xyzfile.group(1))
        multiplicity = int(xyzfile.group(2))
        filename = xyzfile.group(3)
        xyz_path = (artifact_root / "inputs" / filename).resolve()
        if not xyz_path.is_file():
            # Some callers use a path already relative to artifacts.
            alt = (artifact_root / filename).resolve()
            if alt.is_file():
                xyz_path = alt
            else:
                raise FileNotFoundError(f"Referenced XYZ file was not found: {filename}")
        symbols = _symbols_from_xyz(xyz_path)
        coordinate_source = xyz_path
    else:
        inline = _INLINE_START_RE.search(input_text)
        if not inline:
            raise ValueError("ORCA input has no supported xyzfile or inline xyz block.")
        charge = int(inline.group(1))
        multiplicity = int(inline.group(2))
        symbols = _inline_symbols(input_text, inline)
        coordinate_source = None

    nuclear_charge = 0
    for symbol in symbols:
        z = _ATOMIC_NUMBERS.get(str(symbol).casefold())
        if not z:
            raise ValueError(f"Unknown element symbol in geometry: {symbol}")
        nuclear_charge += int(z)

    electrons = nuclear_charge - charge
    spin_excess = multiplicity - 1
    if electrons <= 0:
        raise ValueError("Computed electron count is not positive.")
    if spin_excess < 0 or (electrons + spin_excess) % 2 != 0:
        raise ValueError(
            f"Electron count ({electrons}) and multiplicity ({multiplicity}) are inconsistent."
        )

    n_alpha = (electrons + spin_excess) // 2
    n_beta = electrons - n_alpha
    return {
        "charge": charge,
        "multiplicity": multiplicity,
        "electron_count": electrons,
        "n_alpha": n_alpha,
        "n_beta": n_beta,
        "open_shell": multiplicity > 1,
        "symbols": symbols,
        "coordinate_source": str(coordinate_source) if coordinate_source else "inline_xyz",
    }


def _is_rohf(input_text: str) -> bool:
    return bool(re.search(r"(?i)\bROHF\b", input_text))


def build_plots_block(
    *,
    metadata: Dict[str, Any],
    requests: Iterable[str] | None,
    grid: int = 60,
    input_text: str = "",
) -> Dict[str, Any]:
    requested = normalize_plot_requests(requests)
    unknown = [item for item in requested if item not in _ALLOWED_REQUESTS]
    if unknown:
        raise ValueError(f"Unsupported visualization requests: {unknown}")
    if not requested:
        requested = ["frontier_orbitals", "electron_density"]

    grid = max(20, min(int(grid), 160))
    open_shell = bool(metadata.get("open_shell"))
    rohf = open_shell and _is_rohf(input_text)
    n_alpha = int(metadata["n_alpha"])
    n_beta = int(metadata["n_beta"])
    commands: list[str] = []
    files: list[dict[str, Any]] = []
    notes: list[str] = []
    unsupported: list[dict[str, str]] = []

    want_frontier = any(item in requested for item in ("homo", "lumo", "frontier_orbitals"))
    if want_frontier:
        if open_shell and not rohf:
            frontier = [
                ("HOMO_alpha.cube", n_alpha - 1, 0, "homo_alpha"),
                ("LUMO_alpha.cube", n_alpha, 0, "lumo_alpha"),
                ("HOMO_beta.cube", n_beta - 1, 1, "homo_beta"),
                ("LUMO_beta.cube", n_beta, 1, "lumo_beta"),
            ]
            notes.append("Open-shell frontier orbitals are emitted separately for alpha and beta operators.")
        else:
            highest_occupied = n_alpha - 1
            frontier = [
                ("HOMO.cube", highest_occupied, 0, "homo"),
                ("LUMO.cube", highest_occupied + 1, 0, "lumo"),
            ]
        for filename, orbital_index, operator, kind in frontier:
            commands.append(f'  MO("{filename}",{orbital_index},{operator});')
            files.append(
                {
                    "filename": filename,
                    "cube_kind": kind,
                    "orbital_index": orbital_index,
                    "operator": operator,
                }
            )

    if "electron_density" in requested:
        commands.append('  ElDens("electron_density.cube");')
        files.append({"filename": "electron_density.cube", "cube_kind": "electron_density"})

    if "spin_density" in requested:
        if open_shell:
            commands.append('  SpinDens("spin_density.cube");')
            files.append({"filename": "spin_density.cube", "cube_kind": "spin_density"})
        else:
            notes.append("Spin density was requested for a closed-shell system and was skipped as identically zero.")

    if "esp" in requested:
        unsupported.append(
            {
                "request": "esp",
                "reason": (
                    "The configured remote runtime is ORCA 6.0.0. This hotfix does not fabricate an ESP cube: "
                    "ORCA 6.0 orca_vpot evaluates ESP at user-supplied points, while direct ESP cube generation "
                    "through orca_plot is documented as an ORCA 6.1 feature."
                ),
            }
        )

    lines = [
        "%plots",
        "  Format Gaussian_Cube",
        f"  dim1 {grid}",
        f"  dim2 {grid}",
        f"  dim3 {grid}",
        *commands,
        "end",
    ]
    return {
        "plots_block": "\n".join(lines),
        "generated_files": files,
        "requested": requested,
        "unsupported": unsupported,
        "notes": notes,
        "grid": grid,
    }


def inject_plots_block(input_text: str, plots_block: str) -> str:
    if _PLOTS_BLOCK_RE.search(input_text):
        raise ValueError("ORCA input already contains a %plots block; refusing to merge it automatically.")
    coordinate_match = _XYZFILE_RE.search(input_text) or _INLINE_START_RE.search(input_text)
    if not coordinate_match:
        raise ValueError("Could not locate the ORCA coordinate block for safe %plots insertion.")
    before = input_text[: coordinate_match.start()].rstrip()
    after = input_text[coordinate_match.start() :].lstrip("\n")
    return before + "\n\n" + plots_block.strip() + "\n\n" + after.rstrip() + "\n"


def classify_cube_name(name: str) -> str:
    lower = Path(name).name.casefold()
    aliases = {
        "homo.cube": "homo",
        "lumo.cube": "lumo",
        "homo_alpha.cube": "homo_alpha",
        "lumo_alpha.cube": "lumo_alpha",
        "homo_beta.cube": "homo_beta",
        "lumo_beta.cube": "lumo_beta",
        "electron_density.cube": "electron_density",
        "density.cube": "electron_density",
        "eldens.cube": "electron_density",
        "electron-density.cube": "electron_density",
        "spin_density.cube": "spin_density",
        "spindensity.cube": "spin_density",
        "spin-density.cube": "spin_density",
    }
    if lower in aliases:
        return aliases[lower]
    if "esp" in lower and lower.endswith((".cube", ".cub")):
        return "esp"
    if lower.endswith((".cube", ".cub")):
        return "cube"
    return ""
