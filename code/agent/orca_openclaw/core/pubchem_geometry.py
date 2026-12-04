from __future__ import annotations

import http.client
import json
import re
import socket
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Optional

from .json_io import write_json
from .paths import project_root, xyz_dir

PUBCHEM_BASE = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
PUBCHEM_USER_AGENT = "openclaw-orca-geometry/0.6.16"
_INCHIKEY_RE = re.compile(r"^[A-Z]{14}-[A-Z]{10}-[A-Z]$")
_SMILES_HINT_RE = re.compile(r"[=#@\[\]()/\\]")
_SAFE_NAME_RE = re.compile(r"[^a-z0-9]+")


@dataclass(frozen=True)
class ResolvedPubChemGeometry:
    xyz_text: str
    filename: str
    atom_count: int
    source: str
    cid: int
    formula: str = ""
    label: str = ""
    cache_relpath: str = ""


def safe_molecule_name(value: str, default: str = "molecule") -> str:
    """Return a stable lowercase ASCII filename stem for a molecule label."""
    text = (value or "").strip().lower()
    text = _SAFE_NAME_RE.sub("_", text).strip("_")
    return text[:96] or default


def resolve_pubchem_geometry(
    search_terms: Iterable[str],
    *,
    preferred_label: Optional[str] = None,
    overwrite: bool = False,
    timeout: int = 45,
) -> ResolvedPubChemGeometry:
    """Resolve a PubChem compound to a cached XYZ geometry.

    This function is deliberately a geometry resolver, not a workflow planner:
    it tries the provided terms in order, fetches a PubChem 3D conformer when
    available, and falls back to RDKit-based 3D generation from PubChem SMILES
    only if RDKit is installed.
    """

    terms = _dedupe_terms(search_terms)
    if not terms:
        raise RuntimeError("At least one PubChem search term is required.")

    errors: list[str] = []
    for term in terms:
        try:
            cid = _cid_from_term(term, timeout=timeout)
            props = _properties(cid, timeout=timeout)
            label = _choose_label(preferred_label=preferred_label, successful_term=term, props=props, cid=cid)
            stem = safe_molecule_name(label, default=f"cid_{cid}")
            cache_path = xyz_dir() / f"{stem}.xyz"
            meta_path = xyz_dir() / "_sources" / f"{stem}.json"

            if cache_path.exists() and not overwrite:
                xyz_text = cache_path.read_text(encoding="utf-8", errors="ignore")
                atom_count = _xyz_atom_count(xyz_text)
                return ResolvedPubChemGeometry(
                    xyz_text=xyz_text,
                    filename=cache_path.name,
                    atom_count=atom_count,
                    source="local_cached_pubchem",
                    cid=cid,
                    formula=str(props.get("MolecularFormula") or ""),
                    label=label,
                    cache_relpath=_relpath(cache_path),
                )

            xyz_text, atom_count, source, sdf_text = _xyz_from_pubchem(cid, props, timeout=timeout)
            xyz_dir().mkdir(parents=True, exist_ok=True)
            cache_path.write_text(xyz_text.strip() + "\n", encoding="utf-8")
            if sdf_text:
                sdf_dir = project_root() / "data" / "sdf"
                sdf_dir.mkdir(parents=True, exist_ok=True)
                (sdf_dir / f"{stem}.sdf").write_text(sdf_text, encoding="utf-8")
            meta_path.parent.mkdir(parents=True, exist_ok=True)
            write_json(meta_path, {
                "provider": "pubchem",
                "cid": cid,
                "label": label,
                "successful_term": term,
                "formula": str(props.get("MolecularFormula") or ""),
                "source": source,
                "xyz_relpath": _relpath(cache_path),
            })
            return ResolvedPubChemGeometry(
                xyz_text=xyz_text,
                filename=cache_path.name,
                atom_count=atom_count,
                source=source,
                cid=cid,
                formula=str(props.get("MolecularFormula") or ""),
                label=label,
                cache_relpath=_relpath(cache_path),
            )
        except Exception as exc:  # keep trying the next user/model-provided term
            errors.append(f"{term}: {exc}")

    raise RuntimeError("PubChem geometry resolution failed for all provided search terms: " + "; ".join(errors[-5:]))


def resolve_pubchem_geometry_typed(
    identifier_type: str,
    value: str,
    *,
    preferred_label: Optional[str] = None,
    overwrite: bool = False,
    timeout: int = 45,
    cache: bool = True,
) -> ResolvedPubChemGeometry:
    """Resolve a PubChem geometry using an explicit identifier namespace.

    Unlike resolve_pubchem_geometry(), this does not infer SMILES from punctuation
    in a mixed string. Callers must pass a clean name, CID, InChIKey, or SMILES
    through the correct namespace.
    """
    kind = str(identifier_type or "name").strip().lower()
    if kind not in {"name", "cid", "smiles", "inchikey"}:
        raise RuntimeError("identifier_type must be name, cid, smiles, or inchikey")
    term = str(value or "").strip()
    if not term:
        raise RuntimeError("identifier value is required")
    cid = _cid_from_identifier(kind, term, timeout=timeout)
    props = _properties(cid, timeout=timeout)
    label = _choose_label(preferred_label=preferred_label, successful_term=term, props=props, cid=cid)
    stem = safe_molecule_name(label, default=f"cid_{cid}")
    cache_path = xyz_dir() / f"{stem}.xyz"
    meta_path = xyz_dir() / "_sources" / f"{stem}.json"
    if cache and cache_path.exists() and not overwrite:
        xyz_text = cache_path.read_text(encoding="utf-8", errors="ignore")
        atom_count = _xyz_atom_count(xyz_text)
        return ResolvedPubChemGeometry(
            xyz_text=xyz_text,
            filename=cache_path.name,
            atom_count=atom_count,
            source="local_cached_pubchem",
            cid=cid,
            formula=str(props.get("MolecularFormula") or ""),
            label=label,
            cache_relpath=_relpath(cache_path),
        )
    xyz_text, atom_count, source, sdf_text = _xyz_from_pubchem(cid, props, timeout=timeout)
    cache_relpath = ""
    if cache:
        xyz_dir().mkdir(parents=True, exist_ok=True)
        cache_path.write_text(xyz_text.strip() + "\n", encoding="utf-8")
        if sdf_text:
            sdf_dir = project_root() / "data" / "sdf"
            sdf_dir.mkdir(parents=True, exist_ok=True)
            (sdf_dir / f"{stem}.sdf").write_text(sdf_text, encoding="utf-8")
        meta_path.parent.mkdir(parents=True, exist_ok=True)
        write_json(meta_path, {
            "provider": "pubchem",
            "cid": cid,
            "label": label,
            "identifier_type": kind,
            "identifier_value": term,
            "formula": str(props.get("MolecularFormula") or ""),
            "source": source,
            "xyz_relpath": _relpath(cache_path),
        })
        cache_relpath = _relpath(cache_path)
    return ResolvedPubChemGeometry(
        xyz_text=xyz_text,
        filename=cache_path.name,
        atom_count=atom_count,
        source=source,
        cid=cid,
        formula=str(props.get("MolecularFormula") or ""),
        label=label,
        cache_relpath=cache_relpath,
    )


def _dedupe_terms(terms: Iterable[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for term in terms:
        text = str(term or "").strip()
        if not text:
            continue
        key = text.casefold()
        if key in seen:
            continue
        seen.add(key)
        out.append(text)
    return out


def _cid_from_term(term: str, *, timeout: int) -> int:
    stripped = term.strip()
    if stripped.isdigit():
        return int(stripped)
    namespace = "name"
    if _INCHIKEY_RE.match(stripped):
        namespace = "inchikey"
    elif _SMILES_HINT_RE.search(stripped):
        namespace = "smiles"
    data = _get_json(f"{PUBCHEM_BASE}/compound/{namespace}/{urllib.parse.quote(stripped, safe='')}/cids/JSON", timeout=timeout)
    cids = data.get("IdentifierList", {}).get("CID") or []
    if not cids:
        raise RuntimeError("no CID returned")
    return int(cids[0])


def _cid_from_identifier(namespace: str, value: str, *, timeout: int) -> int:
    ns = str(namespace or "name").strip().lower()
    stripped = str(value or "").strip()
    if ns == "cid":
        if not stripped.isdigit():
            raise RuntimeError("CID identifier must be numeric")
        return int(stripped)
    if ns not in {"name", "smiles", "inchikey"}:
        raise RuntimeError("unsupported PubChem namespace")
    data = _get_json(f"{PUBCHEM_BASE}/compound/{ns}/{urllib.parse.quote(stripped, safe='')}/cids/JSON", timeout=timeout)
    cids = data.get("IdentifierList", {}).get("CID") or []
    if not cids:
        raise RuntimeError("no CID returned")
    return int(cids[0])


def _properties(cid: int, *, timeout: int) -> dict[str, Any]:
    props = "MolecularFormula,CanonicalSMILES,IsomericSMILES,MolecularWeight,IUPACName"
    data = _get_json(f"{PUBCHEM_BASE}/compound/cid/{cid}/property/{props}/JSON", timeout=timeout)
    rows = data.get("PropertyTable", {}).get("Properties") or []
    if not rows:
        return {"CID": cid}
    return dict(rows[0])


def _xyz_from_pubchem(cid: int, props: dict[str, Any], *, timeout: int) -> tuple[str, int, str, str]:
    sdf_text = ""
    try:
        sdf_text = _get_text(f"{PUBCHEM_BASE}/compound/cid/{cid}/SDF?record_type=3d", timeout=timeout)
        atoms = _parse_sdf_atom_block(sdf_text)
        xyz_text = _xyz_text(atoms, comment=_comment(cid, props, "pubchem_3d_sdf"))
        return xyz_text, len(atoms), "pubchem_3d_sdf", sdf_text
    except Exception:
        smiles = str(props.get("IsomericSMILES") or props.get("CanonicalSMILES") or "")
        if not smiles:
            raise RuntimeError("PubChem 3D SDF unavailable and no SMILES fallback was present")
        xyz_text, atom_count = _xyz_from_smiles_with_rdkit(smiles, cid=cid, props=props)
        return xyz_text, atom_count, "rdkit_from_pubchem_smiles", ""


def _parse_sdf_atom_block(sdf_text: str) -> list[tuple[str, float, float, float]]:
    lines = (sdf_text or "").splitlines()
    if len(lines) < 4:
        raise RuntimeError("SDF text is too short")
    counts = lines[3]
    atom_count = 0
    try:
        atom_count = int(counts[0:3])
    except Exception:
        parts = counts.split()
        if parts:
            atom_count = int(parts[0])
    if atom_count <= 0:
        raise RuntimeError("SDF atom count is missing or zero")
    atoms: list[tuple[str, float, float, float]] = []
    for line in lines[4:4 + atom_count]:
        parts = line.split()
        if len(parts) < 4:
            raise RuntimeError("SDF atom line is malformed")
        x = float(parts[0]); y = float(parts[1]); z = float(parts[2])
        sym = parts[3]
        if not re.match(r"^[A-Z][a-z]?$", sym):
            raise RuntimeError(f"Invalid element symbol in SDF atom block: {sym}")
        atoms.append((sym, x, y, z))
    if len(atoms) != atom_count:
        raise RuntimeError("SDF atom block ended early")
    return atoms


def _xyz_from_smiles_with_rdkit(smiles: str, *, cid: int, props: dict[str, Any]) -> tuple[str, int]:
    try:
        from rdkit import Chem  # type: ignore
        from rdkit.Chem import AllChem  # type: ignore
    except Exception as exc:
        raise RuntimeError("PubChem 3D SDF unavailable and RDKit is not installed for SMILES-to-3D fallback") from exc

    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise RuntimeError("RDKit failed to parse PubChem SMILES")
    mol = Chem.AddHs(mol)
    params = AllChem.ETKDGv3()
    params.randomSeed = 0xF00D
    params.useRandomCoords = True
    status = AllChem.EmbedMolecule(mol, params)
    if status != 0:
        raise RuntimeError("RDKit 3D embedding failed")
    try:
        if AllChem.MMFFHasAllMoleculeParams(mol):
            AllChem.MMFFOptimizeMolecule(mol, maxIters=1000)
        else:
            AllChem.UFFOptimizeMolecule(mol, maxIters=1000)
    except Exception:
        pass
    conf = mol.GetConformer()
    atoms: list[tuple[str, float, float, float]] = []
    for atom in mol.GetAtoms():
        pos = conf.GetAtomPosition(atom.GetIdx())
        atoms.append((atom.GetSymbol(), float(pos.x), float(pos.y), float(pos.z)))
    return _xyz_text(atoms, comment=_comment(cid, props, "rdkit_from_pubchem_smiles")), len(atoms)


def _xyz_text(atoms: list[tuple[str, float, float, float]], *, comment: str) -> str:
    lines = [str(len(atoms)), comment]
    for sym, x, y, z in atoms:
        lines.append(f"{sym:2s}  {x: .8f}  {y: .8f}  {z: .8f}")
    return "\n".join(lines) + "\n"


def _comment(cid: int, props: dict[str, Any], source: str) -> str:
    formula = str(props.get("MolecularFormula") or "")
    pieces = [f"cid={cid}", f"source={source}"]
    if formula:
        pieces.append(f"formula={formula}")
    return "; ".join(pieces)


def _choose_label(*, preferred_label: Optional[str], successful_term: str, props: dict[str, Any], cid: int) -> str:
    for value in (preferred_label, successful_term, props.get("IUPACName"), f"cid_{cid}"):
        text = str(value or "").strip()
        if safe_molecule_name(text, default=""):
            return text
    return f"cid_{cid}"


def _get_json(url: str, *, timeout: int) -> dict[str, Any]:
    text = _get_text(url, timeout=timeout)
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise RuntimeError("PubChem returned non-JSON response") from exc


def _get_text(url: str, *, timeout: int) -> str:
    """Fetch PubChem text robustly without truncating the response body.

    PubChem SDF files are small enough that the resolver should read the full
    response. Some Python/OpenSSL/PubChem/proxy combinations occasionally raise
    SSLEOFError when the remote side closes the TLS stream without a close-notify
    after the payload has already been sent. We retry empty failures, and if EOF
    occurs after at least one body chunk has been received, we treat it as end of
    body rather than truncating deliberately.
    """

    last_error: Optional[BaseException] = None
    for attempt in range(3):
        req = urllib.request.Request(url, headers={
            "User-Agent": PUBCHEM_USER_AGENT,
            "Accept": "application/json,text/plain,chemical/x-mdl-sdfile,*/*",
            "Connection": "close",
        })
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = getattr(resp, "status", 200)
                if status != 200:
                    raise RuntimeError(f"HTTP {status}")
                body = _read_response_body(resp)
                return body.decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"HTTP {exc.code}") from exc
        except urllib.error.URLError as exc:
            last_error = exc.reason if getattr(exc, "reason", None) is not None else exc
        except (ssl.SSLError, socket.timeout, TimeoutError, ConnectionResetError, http.client.IncompleteRead) as exc:
            last_error = exc
        if attempt < 2:
            time.sleep(0.5 * (2 ** attempt))

    raise RuntimeError(f"network error after 3 attempts: {last_error}")


def _read_response_body(resp: Any) -> bytes:
    chunks: list[bytes] = []
    while True:
        try:
            chunk = resp.read(64 * 1024)
        except http.client.IncompleteRead as exc:
            partial = exc.partial or b""
            if partial:
                chunks.append(partial)
            if chunks:
                break
            raise
        except ssl.SSLError as exc:
            if "UNEXPECTED_EOF" in str(exc) and chunks:
                break
            raise
        if not chunk:
            break
        chunks.append(chunk)
    return b"".join(chunks)


def _xyz_atom_count(xyz_text: str) -> int:
    first = (xyz_text or "").splitlines()[0:1]
    if not first:
        return 0
    try:
        return int(first[0].strip())
    except Exception:
        return 0


def _relpath(path: Path) -> str:
    try:
        return str(path.resolve().relative_to(project_root().resolve()))
    except ValueError:
        return str(path)
