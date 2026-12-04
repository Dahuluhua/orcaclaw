from __future__ import annotations

import json
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

import matplotlib

# Rendering is a background scientific-output step.  It must not require WSLg.
matplotlib.use("Agg", force=True)

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from skimage.measure import marching_cubes


BOHR_TO_ANGSTROM = 0.529177210903
DEFAULT_PROFILE_PATH = Path(__file__).resolve().parents[2] / "configs" / "visualization.avogadro.json"


# Small CPK/covalent-radius table covering the systems used by the ORCA benchmarks.
# Unknown elements remain renderable using neutral fallback values.
_ELEMENT_STYLE: Dict[int, tuple[str, float]] = {
    1: ("#FFFFFF", 0.31),   # H
    5: ("#FFB5B5", 0.84),   # B
    6: ("#505050", 0.76),   # C
    7: ("#3050F8", 0.71),   # N
    8: ("#FF0D0D", 0.66),   # O
    9: ("#90E050", 0.57),   # F
    14: ("#F0C8A0", 1.11),  # Si
    15: ("#FF8000", 1.07),  # P
    16: ("#FFFF30", 1.05),  # S
    17: ("#1FF01F", 1.02),  # Cl
    35: ("#A62929", 1.20),  # Br
    53: ("#940094", 1.39),  # I
}


@dataclass(frozen=True)
class CubeAtom:
    atomic_number: int
    nuclear_charge: float
    position: np.ndarray


@dataclass(frozen=True)
class GaussianCube:
    path: Path
    comments: tuple[str, str]
    origin: np.ndarray
    axes: np.ndarray
    shape: tuple[int, int, int]
    atoms: tuple[CubeAtom, ...]
    values: np.ndarray
    units: str
    natoms_signed: int
    dataset_ids: tuple[int, ...]

    @property
    def min_value(self) -> float:
        return float(np.nanmin(self.values))

    @property
    def max_value(self) -> float:
        return float(np.nanmax(self.values))

    @property
    def max_abs_value(self) -> float:
        return float(np.nanmax(np.abs(self.values)))


def load_visualization_profile(path: str | Path | None = None) -> Dict[str, Any]:
    config_path = Path(path or DEFAULT_PROFILE_PATH).expanduser().resolve()
    payload = json.loads(config_path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"Visualization profile must be a JSON object: {config_path}")
    profiles = payload.get("profiles")
    if not isinstance(profiles, dict) or not profiles:
        raise ValueError(f"Visualization profile file has no profiles: {config_path}")
    return payload


def resolve_profile(
    *,
    profile_name: str = "benchmark_v1",
    config_path: str | Path | None = None,
) -> Dict[str, Any]:
    payload = load_visualization_profile(config_path)
    profiles = payload["profiles"]
    profile = profiles.get(str(profile_name))
    if not isinstance(profile, dict):
        raise ValueError(
            f"Unknown visualization profile {profile_name!r}; available: {', '.join(sorted(profiles))}"
        )
    result = dict(profile)
    result["profile_name"] = str(profile_name)
    result["schema_version"] = payload.get("schema_version")
    result["config_path"] = str(Path(config_path or DEFAULT_PROFILE_PATH).expanduser().resolve())
    return result


def read_gaussian_cube(path: str | Path) -> GaussianCube:
    cube_path = Path(path).expanduser().resolve()
    if not cube_path.is_file() or cube_path.stat().st_size <= 0:
        raise FileNotFoundError(f"Gaussian cube file is missing or empty: {cube_path}")

    lines = cube_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if len(lines) < 7:
        raise ValueError(f"Gaussian cube file is too short: {cube_path}")

    comments = (lines[0], lines[1])
    header = lines[2].split()
    if len(header) < 4:
        raise ValueError(f"Invalid cube origin/atom-count line: {lines[2]!r}")

    natoms_signed = int(header[0])
    if natoms_signed == 0:
        raise ValueError("Gaussian cube atom count must be non-zero.")
    natoms = abs(natoms_signed)
    origin = np.asarray([float(x) for x in header[1:4]], dtype=float)

    # A positive NATOMS cube may optionally carry NVAL on the origin line.
    # The standardized renderer intentionally accepts one volumetric value per
    # voxel only; multi-value positive-NATOMS cubes require an explicit selector.
    nval = 1
    if len(header) >= 5:
        try:
            nval = int(header[4])
        except Exception as exc:
            raise ValueError(f"Invalid Gaussian cube NVAL field: {header[4]!r}") from exc
    if natoms_signed > 0 and nval != 1:
        raise ValueError(
            f"Gaussian cube contains NVAL={nval} values per voxel; "
            "the standardized renderer requires exactly one field."
        )

    counts: list[int] = []
    vectors: list[list[float]] = []
    count_signs: list[int] = []
    for index in range(3):
        parts = lines[3 + index].split()
        if len(parts) < 4:
            raise ValueError(f"Invalid cube axis line: {lines[3 + index]!r}")
        raw_count = int(parts[0])
        count_signs.append(-1 if raw_count < 0 else 1)
        counts.append(abs(raw_count))
        vectors.append([float(parts[1]), float(parts[2]), float(parts[3])])

    if any(count <= 1 for count in counts):
        raise ValueError(f"Cube grid dimensions must all be >1: {counts}")
    if len(set(count_signs)) != 1:
        raise ValueError("Mixed-sign Gaussian cube grid counts are ambiguous and are not supported.")

    # Gaussian cube convention: positive voxel counts use Bohr; negative counts use Å.
    units = "angstrom" if count_signs[0] < 0 else "bohr"
    axes = np.asarray(vectors, dtype=float)

    atom_start = 6
    atom_end = atom_start + natoms
    if len(lines) < atom_end:
        raise ValueError("Gaussian cube ended before the atom table was complete.")

    atoms: list[CubeAtom] = []
    for line in lines[atom_start:atom_end]:
        parts = line.split()
        if len(parts) < 5:
            raise ValueError(f"Invalid cube atom line: {line!r}")
        atoms.append(
            CubeAtom(
                atomic_number=int(float(parts[0])),
                nuclear_charge=float(parts[1]),
                position=np.asarray([float(parts[2]), float(parts[3]), float(parts[4])], dtype=float),
            )
        )

    # Gaussian orbital cubes conventionally use a negative NATOMS value.
    # In that case a DSET_IDS record follows the atom table. ORCA %plots writes
    # one MO per requested file as, e.g.:
    #
    #   -4  origin...
    #   ...
    #    1  4
    #   <voxel data>
    #
    # Here |NATOMS| is still the atom count; the first integer on DSET_IDS is
    # the number of volumetric datasets and the remaining integers are their
    # identifiers (often MO indices). A negative NATOMS value therefore does
    # NOT, by itself, mean that the file contains several fields.
    dataset_ids: tuple[int, ...] = ()
    data_start = atom_end
    dataset_count = 1

    if natoms_signed < 0:
        dset_tokens: list[int] = []
        dataset_count_expected: Optional[int] = None
        while data_start < len(lines):
            stripped = lines[data_start].strip()
            data_start += 1
            if not stripped:
                continue
            parts = stripped.split()
            try:
                ints = [int(token) for token in parts]
            except Exception as exc:
                raise ValueError(
                    "Negative-NATOMS Gaussian cube is missing a valid DSET_IDS integer record "
                    f"after the atom table; got {stripped!r}."
                ) from exc

            dset_tokens.extend(ints)
            if dataset_count_expected is None:
                dataset_count_expected = int(dset_tokens[0])
                if dataset_count_expected <= 0:
                    raise ValueError(
                        f"Gaussian cube DSET_IDS count must be positive; got {dataset_count_expected}."
                    )

            needed = 1 + dataset_count_expected
            if len(dset_tokens) >= needed:
                if len(dset_tokens) > needed:
                    raise ValueError(
                        "Gaussian cube DSET_IDS record contains unexpected extra integer fields."
                    )
                dataset_count = dataset_count_expected
                dataset_ids = tuple(int(x) for x in dset_tokens[1:needed])
                break

        if not dataset_ids:
            raise ValueError("Negative-NATOMS Gaussian cube ended before DSET_IDS was complete.")

        # ORCA's %plots MO("file", ...) path produces one orbital dataset per
        # file. Support that valid case directly. A genuinely multi-dataset file
        # remains ambiguous without a caller-provided dataset selector, so refuse
        # it rather than silently drawing the wrong orbital.
        if dataset_count != 1:
            raise ValueError(
                "Gaussian cube contains multiple volumetric datasets "
                f"(DSET_IDS={list(dataset_ids)}); standardized rendering requires exactly one dataset."
            )

    expected = int(np.prod(counts)) * dataset_count
    tokens: list[str] = []
    for line in lines[data_start:]:
        tokens.extend(line.split())
    if len(tokens) < expected:
        raise ValueError(f"Cube has {len(tokens)} scalar values; expected {expected}.")
    if len(tokens) > expected:
        tokens = tokens[:expected]

    raw_values = np.asarray(
        [float(token.replace("D", "E").replace("d", "e")) for token in tokens],
        dtype=float,
    )
    if dataset_count == 1:
        values = raw_values.reshape(tuple(counts), order="C")
    else:
        values = raw_values.reshape((*tuple(counts), dataset_count), order="C")[..., 0]

    return GaussianCube(
        path=cube_path,
        comments=comments,
        origin=origin,
        axes=axes,
        shape=(counts[0], counts[1], counts[2]),
        atoms=tuple(atoms),
        values=values,
        units=units,
        natoms_signed=natoms_signed,
        dataset_ids=dataset_ids,
    )


def _to_angstrom(cube: GaussianCube) -> tuple[np.ndarray, np.ndarray, tuple[CubeAtom, ...]]:
    scale = BOHR_TO_ANGSTROM if cube.units == "bohr" else 1.0
    origin = cube.origin * scale
    axes = cube.axes * scale
    atoms = tuple(
        CubeAtom(atom.atomic_number, atom.nuclear_charge, atom.position * scale)
        for atom in cube.atoms
    )
    return origin, axes, atoms


def _surface_mesh(cube: GaussianCube, level: float, *, step_size: int = 1) -> tuple[np.ndarray, np.ndarray]:
    values = cube.values
    minimum = float(np.nanmin(values))
    maximum = float(np.nanmax(values))
    if not (minimum <= level <= maximum):
        raise ValueError(f"Requested isovalue {level:g} lies outside cube range [{minimum:g}, {maximum:g}].")

    vertices, faces, _normals, _values = marching_cubes(
        values,
        level=float(level),
        step_size=max(1, int(step_size)),
        allow_degenerate=False,
    )

    origin, axes, _atoms = _to_angstrom(cube)
    # marching_cubes vertices are voxel-index coordinates.  Cube axis vectors
    # are the Cartesian displacement for one voxel step along each index axis.
    xyz = origin + vertices @ axes
    return xyz, faces


def _atom_color_radius(atomic_number: int) -> tuple[str, float]:
    return _ELEMENT_STYLE.get(int(atomic_number), ("#B0B0B0", 0.77))


def _draw_atoms_and_bonds(ax: Any, atoms: Iterable[CubeAtom]) -> list[np.ndarray]:
    atoms_list = list(atoms)
    if not atoms_list:
        return []
    positions = [np.asarray(atom.position, dtype=float) for atom in atoms_list]

    # Deterministic covalent-radius bond inference for visualization only.
    for i, atom_i in enumerate(atoms_list):
        _color_i, radius_i = _atom_color_radius(atom_i.atomic_number)
        for j in range(i + 1, len(atoms_list)):
            atom_j = atoms_list[j]
            _color_j, radius_j = _atom_color_radius(atom_j.atomic_number)
            distance = float(np.linalg.norm(positions[i] - positions[j]))
            if 0.25 < distance <= 1.24 * (radius_i + radius_j):
                xs = [positions[i][0], positions[j][0]]
                ys = [positions[i][1], positions[j][1]]
                zs = [positions[i][2], positions[j][2]]
                ax.plot(xs, ys, zs, color="#5F6368", linewidth=2.8, alpha=0.98, zorder=8)

    for atom, position in zip(atoms_list, positions):
        color, radius = _atom_color_radius(atom.atomic_number)
        size = 190.0 * max(0.45, radius) ** 2
        ax.scatter(
            [position[0]], [position[1]], [position[2]],
            s=size,
            color=color,
            edgecolors="#333333",
            linewidths=0.45,
            depthshade=False,
            zorder=10,
        )
    return positions


def _add_surface(
    ax: Any,
    cube: GaussianCube,
    *,
    level: float,
    color: str,
    alpha: float,
    step_size: int,
) -> tuple[int, np.ndarray]:
    vertices, faces = _surface_mesh(cube, level, step_size=step_size)
    mesh = Poly3DCollection(vertices[faces], linewidths=0.0, alpha=float(alpha), zorder=1)
    mesh.set_facecolor(color)
    mesh.set_edgecolor("none")
    ax.add_collection3d(mesh)
    return int(len(faces)), vertices


def _set_equal_3d_limits(ax: Any, points: np.ndarray, *, padding_fraction: float = 0.08) -> None:
    if points.size == 0:
        return
    mins = np.nanmin(points, axis=0)
    maxs = np.nanmax(points, axis=0)
    centers = (mins + maxs) / 2.0
    span = float(max(maxs - mins))
    if not math.isfinite(span) or span <= 0.0:
        span = 1.0
    half = 0.5 * span * (1.0 + 2.0 * float(padding_fraction))
    ax.set_xlim(centers[0] - half, centers[0] + half)
    ax.set_ylim(centers[1] - half, centers[1] + half)
    ax.set_zlim(centers[2] - half, centers[2] + half)
    try:
        ax.set_box_aspect((1.0, 1.0, 1.0))
    except Exception:
        pass


def _render_mode_for_kind(cube_kind: str) -> str:
    kind = str(cube_kind or "").strip().casefold().replace("-", "_")
    if kind.startswith("homo") or kind.startswith("lumo") or kind in {"orbital", "mo"}:
        return "signed_orbital"
    if kind == "spin_density":
        return "signed_spin_density"
    if kind == "electron_density":
        return "positive_density"
    if kind == "esp":
        return "esp"
    return ""


def render_cube_standardized(
    cube_path: str | Path,
    output_png: str | Path,
    *,
    cube_kind: str,
    profile_name: str = "benchmark_v1",
    config_path: str | Path | None = None,
    isovalue: Optional[float] = None,
    dpi: Optional[int] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Render an ORCA Gaussian cube with an explicit reproducible convention.

    This is deliberately independent of Avogadro GUI state.  Avogadro remains
    the native interactive renderer; this deterministic path is used when the
    paper/benchmark requires fixed isovalues and sign colors that Avogadro's
    current public RPC does not expose reliably.
    """

    cube = read_gaussian_cube(cube_path)
    mode = _render_mode_for_kind(cube_kind)
    if mode == "esp":
        raise ValueError("ESP standardized rendering requires the separate ORCA 6.0 orca_vpot adapter.")
    if not mode:
        raise ValueError(f"No standardized rendering mode is defined for cube_kind={cube_kind!r}.")

    profile = resolve_profile(profile_name=profile_name, config_path=config_path)
    style = profile.get(mode)
    if not isinstance(style, dict):
        raise ValueError(f"Profile {profile_name!r} has no style section for {mode!r}.")

    level = float(isovalue if isovalue is not None else style.get("isovalue"))
    if not math.isfinite(level) or level <= 0:
        raise ValueError("isovalue must be a positive finite number.")

    figure = profile.get("figure") if isinstance(profile.get("figure"), dict) else {}
    resolved_dpi = int(dpi if dpi is not None else figure.get("dpi", 220))
    width = float(figure.get("width_inches", 8.0))
    height = float(figure.get("height_inches", 6.4))
    elevation = float(figure.get("elevation_degrees", 20.0))
    azimuth = float(figure.get("azimuth_degrees", 35.0))
    step_size = int(figure.get("marching_cubes_step_size", 1))

    output = Path(output_png).expanduser().resolve()
    if output.suffix.casefold() != ".png":
        raise ValueError("output_png must end with .png")
    output.parent.mkdir(parents=True, exist_ok=True)

    origin_ang, axes_ang, atoms_ang = _to_angstrom(cube)
    del origin_ang, axes_ang

    fig = plt.figure(figsize=(width, height), dpi=resolved_dpi)
    fig.patch.set_facecolor("white")
    try:
        ax = fig.add_subplot(111, projection="3d", computed_zorder=False)
    except TypeError:  # compatibility with older Matplotlib
        ax = fig.add_subplot(111, projection="3d")
        try:
            ax.computed_zorder = False
        except Exception:
            pass
    ax.set_facecolor("white")
    ax.view_init(elev=elevation, azim=azimuth)
    ax.set_axis_off()

    all_points: list[np.ndarray] = []
    atom_points = [np.asarray(atom.position, dtype=float) for atom in atoms_ang]
    if atom_points:
        all_points.append(np.vstack(atom_points))

    surfaces: list[Dict[str, Any]] = []
    warnings: list[str] = []

    if mode in {"signed_orbital", "signed_spin_density"}:
        positive_color = str(style.get("positive_color", "#2563EB"))
        negative_color = str(style.get("negative_color", "#DC2626"))
        alpha = float(style.get("alpha", 0.70))

        if cube.max_value >= level:
            faces_count, vertices = _add_surface(
                ax, cube, level=level, color=positive_color, alpha=alpha, step_size=step_size
            )
            all_points.append(vertices)
            surfaces.append({"sign": "positive", "level": level, "color": positive_color, "faces": faces_count})
        else:
            warnings.append(f"No positive isosurface exists at +{level:g}; cube maximum is {cube.max_value:g}.")

        if cube.min_value <= -level:
            faces_count, vertices = _add_surface(
                ax, cube, level=-level, color=negative_color, alpha=alpha, step_size=step_size
            )
            all_points.append(vertices)
            surfaces.append({"sign": "negative", "level": -level, "color": negative_color, "faces": faces_count})
        else:
            warnings.append(f"No negative isosurface exists at -{level:g}; cube minimum is {cube.min_value:g}.")

        if not surfaces:
            raise ValueError(
                f"Neither +{level:g} nor -{level:g} is present in the cube range "
                f"[{cube.min_value:g}, {cube.max_value:g}]. Override isovalue explicitly if scientifically justified."
            )

        # Explicit legend makes the sign convention machine- and human-auditable.
        if mode == "signed_orbital":
            positive_label = f"+ phase  ψ = +{level:g}"
            negative_label = f"− phase  ψ = −{level:g}"
        else:
            positive_label = f"+ spin density  +{level:g}"
            negative_label = f"− spin density  −{level:g}"
        fig.text(0.025, 0.055, positive_label, color=positive_color, fontsize=9, weight="bold")
        fig.text(0.025, 0.025, negative_label, color=negative_color, fontsize=9, weight="bold")

    elif mode == "positive_density":
        color = str(style.get("color", "#10B981"))
        alpha = float(style.get("alpha", 0.32))
        if cube.max_value < level:
            raise ValueError(
                f"Electron-density isovalue {level:g} exceeds cube maximum {cube.max_value:g}. "
                "Override isovalue explicitly if scientifically justified."
            )
        faces_count, vertices = _add_surface(
            ax, cube, level=level, color=color, alpha=alpha, step_size=step_size
        )
        all_points.append(vertices)
        surfaces.append({"sign": "positive", "level": level, "color": color, "faces": faces_count})
        fig.text(0.025, 0.025, f"ρ = {level:g}", color=color, fontsize=10, weight="bold")

    # Draw the molecular scaffold after translucent surfaces. With computed
    # z-order disabled this keeps atoms/bonds readable in report figures rather
    # than letting a large isosurface visually erase the molecule.
    _draw_atoms_and_bonds(ax, atoms_ang)

    if all_points:
        _set_equal_3d_limits(ax, np.vstack(all_points), padding_fraction=float(figure.get("padding_fraction", 0.08)))

    plt.tight_layout(pad=0.0)
    fig.savefig(
        str(output),
        bbox_inches="tight",
        pad_inches=float(figure.get("pad_inches", 0.03)),
        facecolor="white",
        transparent=False,
    )
    plt.close(fig)

    payload: Dict[str, Any] = {
        "source_cube": str(cube.path),
        "image_path": str(output),
        "cube_kind": str(cube_kind),
        "render_mode": mode,
        "renderer": "ORCACLAW deterministic cube renderer (matplotlib + scikit-image)",
        "interactive_viewer": "Avogadro 2",
        "profile_name": profile.get("profile_name"),
        "profile_schema_version": profile.get("schema_version"),
        "profile_config_path": profile.get("config_path"),
        "isovalue": level,
        "cube_units": cube.units,
        "cube_shape": list(cube.shape),
        "cube_natoms_signed": cube.natoms_signed,
        "cube_dataset_ids": list(cube.dataset_ids),
        "cube_min": cube.min_value,
        "cube_max": cube.max_value,
        "surfaces": surfaces,
        "warnings": warnings,
        "figure": {
            "dpi": resolved_dpi,
            "width_inches": width,
            "height_inches": height,
            "elevation_degrees": elevation,
            "azimuth_degrees": azimuth,
            "marching_cubes_step_size": step_size,
        },
    }
    if metadata:
        payload.update({str(k): v for k, v in metadata.items() if v is not None})

    manifest_path = output.with_suffix(".json")
    manifest_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    payload["manifest_path"] = str(manifest_path)
    return payload
