from __future__ import annotations

import json
import math
import re
from pathlib import Path
from typing import Any, Dict, Optional


def _load_headless_renderer():
    try:
        import matplotlib

        matplotlib.use("Agg", force=True)
        import matplotlib.pyplot as plt
        import numpy as np
        from ase.data import covalent_radii
        from ase.data.colors import jmol_colors
        from ase.io import read
    except Exception as exc:
        raise RuntimeError(
            "Headless structure rendering requires the 'ase', 'numpy', and 'matplotlib' packages."
        ) from exc
    return plt, np, read, covalent_radii, jmol_colors


def _view_from_rotation(rotation: str) -> tuple[float, float]:
    """Map ASE-style '20x,25y,0z' text to a stable 3-D camera view."""

    values: dict[str, float] = {}
    for number, axis in re.findall(r"([-+]?\d+(?:\.\d+)?)\s*([xyzXYZ])", str(rotation or "")):
        values[axis.casefold()] = float(number)
    elevation = float(values.get("x", 20.0))
    azimuth = float(values.get("y", 25.0))
    return elevation, azimuth


def _set_equal_limits(ax: Any, points: Any, np: Any, padding: float = 0.16) -> None:
    if len(points) == 0:
        return
    arr = np.asarray(points, dtype=float)
    mins = np.nanmin(arr, axis=0)
    maxs = np.nanmax(arr, axis=0)
    center = (mins + maxs) / 2.0
    span = float(max(maxs - mins))
    if not math.isfinite(span) or span <= 0:
        span = 1.0
    half = span * 0.5 * (1.0 + 2.0 * padding)
    ax.set_xlim(center[0] - half, center[0] + half)
    ax.set_ylim(center[1] - half, center[1] + half)
    ax.set_zlim(center[2] - half, center[2] + half)
    try:
        ax.set_box_aspect((1, 1, 1))
    except Exception:
        pass


def export_structure_png(
    xyz_path: str | Path,
    output_png: str | Path,
    *,
    rotation: str = "20x,25y,0z",
    radii: float = 0.35,
    fig_size: tuple[float, float] = (5.2, 5.2),
    dpi: int = 220,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Render one XYZ geometry to a persistent bonded PNG and sidecar JSON.

    Result selection is intentionally outside this module. Callers must pass
    one explicit XYZ already selected by the retry-aware result resolver (or
    explicitly supplied by the user). The headless renderer is a fallback for
    native Avogadro RPC, but it still draws an interpretable molecular scaffold
    rather than an atom-only scatter plot.
    """

    xyz = Path(xyz_path).expanduser().resolve()
    if not xyz.is_file():
        raise FileNotFoundError(f"XYZ not found: {xyz}")
    if xyz.suffix.casefold() != ".xyz":
        raise ValueError("Persistent structure rendering currently accepts XYZ files only.")
    if xyz.stat().st_size <= 0:
        raise ValueError(f"XYZ is empty: {xyz}")

    out_png = Path(output_png).expanduser().resolve()
    if out_png.suffix.casefold() != ".png":
        raise ValueError("output_png must end with .png")
    out_png.parent.mkdir(parents=True, exist_ok=True)

    plt, np, read, covalent_radii, jmol_colors = _load_headless_renderer()
    atoms = read(str(xyz), format="xyz")
    if len(atoms) <= 0:
        raise ValueError(f"No atoms were read from XYZ: {xyz}")

    positions = np.asarray(atoms.positions, dtype=float)
    numbers = np.asarray(atoms.numbers, dtype=int)
    elevation, azimuth = _view_from_rotation(rotation)

    fig = plt.figure(figsize=fig_size, dpi=dpi)
    fig.patch.set_facecolor("white")
    try:
        ax = fig.add_subplot(111, projection="3d", computed_zorder=False)
    except TypeError:
        ax = fig.add_subplot(111, projection="3d")
        try:
            ax.computed_zorder = False
        except Exception:
            pass
    ax.set_facecolor("white")
    ax.view_init(elev=elevation, azim=azimuth)
    ax.set_axis_off()

    # Visualization-only bond inference. The coordinates remain the scientific
    # ORCA result; inferred bonds are presentation metadata, not new chemistry.
    bond_count = 0
    for i in range(len(atoms)):
        zi = int(numbers[i])
        ri = float(covalent_radii[zi]) if zi < len(covalent_radii) else 0.8
        for j in range(i + 1, len(atoms)):
            zj = int(numbers[j])
            rj = float(covalent_radii[zj]) if zj < len(covalent_radii) else 0.8
            distance = float(np.linalg.norm(positions[i] - positions[j]))
            cutoff = 1.24 * (ri + rj)
            if 0.25 < distance <= cutoff:
                ax.plot(
                    [positions[i, 0], positions[j, 0]],
                    [positions[i, 1], positions[j, 1]],
                    [positions[i, 2], positions[j, 2]],
                    color="#606060",
                    linewidth=2.8,
                    alpha=0.98,
                    zorder=5,
                )
                bond_count += 1

    for i, (position, z) in enumerate(zip(positions, numbers)):
        z = int(z)
        color = jmol_colors[z] if z < len(jmol_colors) else (0.65, 0.65, 0.65)
        cov = float(covalent_radii[z]) if z < len(covalent_radii) else 0.8
        # Keep the historical 'radii' knob as a global visual scale.
        size = 330.0 * max(0.34, cov) ** 2 * max(0.35, float(radii) / 0.35)
        ax.scatter(
            [position[0]], [position[1]], [position[2]],
            s=size,
            color=[color],
            edgecolors="#202020",
            linewidths=0.55,
            depthshade=False,
            zorder=8,
        )

    _set_equal_limits(ax, positions, np)
    plt.tight_layout(pad=0.0)
    fig.savefig(
        str(out_png),
        bbox_inches="tight",
        pad_inches=0.03,
        transparent=False,
        facecolor="white",
    )
    plt.close(fig)

    payload: Dict[str, Any] = {
        "source_xyz": str(xyz),
        "image_path": str(out_png),
        "rotation": rotation,
        "camera_elevation_degrees": elevation,
        "camera_azimuth_degrees": azimuth,
        "radii": radii,
        "dpi": int(dpi),
        "n_atoms": int(len(atoms)),
        "inferred_bond_count": int(bond_count),
        "renderer": "ASE geometry + matplotlib 3D bonded fallback",
        "interactive_viewer": "Avogadro 2",
    }
    if metadata:
        payload.update({str(k): v for k, v in metadata.items() if v is not None})

    manifest_path = out_png.with_suffix(".json")
    manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return {**payload, "manifest_path": str(manifest_path)}
