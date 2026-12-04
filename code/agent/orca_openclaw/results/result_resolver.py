from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

from orca_openclaw.core.geometry import validate_xyz_text
from orca_openclaw.core.json_io import read_json
from orca_openclaw.core.run_store import artifact_root, require_existing_run
from orca_openclaw.remote.job_store import iter_job_states


_INTENTS = {"optimized_geometry", "result_geometry", "output"}
_OPT_CONVERGED_MARKERS = (
    "THE OPTIMIZATION HAS CONVERGED",
    "OPTIMIZATION CONVERGED",
)
_NORMAL_MARKER = "ORCA TERMINATED NORMALLY"
_SAFE_TOKEN = re.compile(r"[^a-z0-9]+")


def _norm(value: str) -> str:
    return _SAFE_TOKEN.sub("", str(value or "").casefold())


def _state_time(state: Dict[str, Any]) -> str:
    return str(state.get("updated_at") or state.get("submitted_at") or state.get("created_at") or "")


def _receipt_path(root: Path, state: Dict[str, Any]) -> Path:
    sid = str(state.get("submission_id") or "")
    jid = str(state.get("job_id") or "")
    return root / "remote" / "submissions" / sid / "jobs" / jid / "execution_receipt.json"


def _bundle_manifest_path(root: Path, state: Dict[str, Any]) -> Path:
    sid = str(state.get("submission_id") or "")
    jid = str(state.get("job_id") or "")
    return root / "remote" / "submissions" / sid / "jobs" / jid / "remote_bundle_manifest.json"


def _read_receipt(root: Path, state: Dict[str, Any]) -> Dict[str, Any]:
    path = _receipt_path(root, state)
    if not path.is_file():
        return {}
    try:
        data = read_json(path)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _read_bundle(root: Path, state: Dict[str, Any]) -> Dict[str, Any]:
    path = _bundle_manifest_path(root, state)
    if not path.is_file():
        return {}
    try:
        data = read_json(path)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _downloaded_items(root: Path, state: Dict[str, Any], receipt: Dict[str, Any]) -> list[dict[str, Any]]:
    items = receipt.get("downloaded_files")
    if isinstance(items, list):
        return [item for item in items if isinstance(item, dict)]
    sid = str(state.get("submission_id") or "")
    jid = str(state.get("job_id") or "")
    path = root / "remote" / "submissions" / sid / "jobs" / jid / "download_manifest.json"
    if not path.is_file():
        return []
    try:
        data = read_json(path)
        items = data.get("downloaded") or []
        return [item for item in items if isinstance(item, dict)] if isinstance(items, list) else []
    except Exception:
        return []


def _primary_output_relpath(root: Path, state: Dict[str, Any], receipt: Dict[str, Any], items: list[dict[str, Any]]) -> str:
    existing = str(receipt.get("primary_output_relpath") or "")
    if existing and (root / existing).is_file():
        return existing

    out_items = [item for item in items if str(item.get("name") or "").casefold().endswith(".out")]
    if len(out_items) == 1:
        return str(out_items[0].get("relpath") or "")

    best: list[tuple[int, str]] = []
    for item in out_items:
        relpath = str(item.get("relpath") or "")
        if not relpath:
            continue
        score = 0
        name = str(item.get("name") or "").casefold()
        if name == "orca.out":
            score += 50
        if ".smd." in name:
            score -= 20
        path = root / relpath
        if path.is_file():
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except Exception:
                text = ""
            if _NORMAL_MARKER in text.upper():
                score += 100
        best.append((score, relpath))
    if not best:
        return ""
    top = max(score for score, _ in best)
    rows = [rel for score, rel in best if score == top]
    return rows[0] if len(rows) == 1 else ""


def _primary_geometry_relpath(
    root: Path,
    state: Dict[str, Any],
    receipt: Dict[str, Any],
    items: list[dict[str, Any]],
    primary_output_relpath: str,
) -> str:
    existing = str(receipt.get("primary_geometry_relpath") or "")
    if existing and (root / existing).is_file():
        return existing

    bundle = _read_bundle(root, state)
    sidecars = {str(item) for item in (bundle.get("sidecar_filenames") or []) if str(item)}
    output_stem = Path(primary_output_relpath).stem if primary_output_relpath else ""
    candidates: list[tuple[int, str]] = []
    for item in items:
        name = str(item.get("name") or "")
        relpath = str(item.get("relpath") or "")
        if not relpath or not name.casefold().endswith(".xyz"):
            continue
        path = root / relpath
        if not path.is_file():
            continue
        score = 0
        if name in sidecars:
            score -= 200
        lname = name.casefold()
        if output_stem and Path(name).stem.casefold() == output_stem.casefold():
            score += 150
        if lname == "orca.xyz":
            score += 100
        if any(token in lname for token in ("_trj", ".trj", "trajectory", "scan")):
            score -= 60
        if "/downloaded/" in f"/{relpath}":
            score += 10
        try:
            validation = validate_xyz_text(path.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            validation = {"valid": False}
        if validation.get("valid"):
            score += 20
        else:
            score -= 100
        candidates.append((score, relpath))
    if not candidates:
        return ""
    top = max(score for score, _ in candidates)
    rows = [rel for score, rel in candidates if score == top and score > 0]
    return rows[0] if len(rows) == 1 else ""


def _read_output_flags(root: Path, relpath: str) -> dict[str, bool]:
    if not relpath:
        return {"normal_termination": False, "optimization_converged": False}
    path = root / relpath
    if not path.is_file():
        return {"normal_termination": False, "optimization_converged": False}
    try:
        text = path.read_text(encoding="utf-8", errors="replace").upper()
    except Exception:
        return {"normal_termination": False, "optimization_converged": False}
    return {
        "normal_termination": _NORMAL_MARKER in text,
        "optimization_converged": any(marker in text for marker in _OPT_CONVERGED_MARKERS),
    }


def _record_for_job(root: Path, state: Dict[str, Any]) -> dict[str, str]:
    jid = str(state.get("job_id") or "")
    sid = str(state.get("submission_id") or "")
    parsed_root = root / "parsed" / "orca_outputs"
    if not parsed_root.is_dir():
        return {}
    for path in parsed_root.glob("*/output_record.json"):
        try:
            data = read_json(path)
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        if str(data.get("source_job_id") or "") != jid:
            continue
        if sid and str(data.get("source_submission_id") or "") not in {"", sid}:
            continue
        record_id = str(data.get("record_id") or path.parent.name)
        result = {"record_id": record_id}
        source = str(data.get("source_output_relpath") or "")
        if source:
            result["record_source_output_relpath"] = source
        return result
    return {}


def _operationally_successful(state: Dict[str, Any], flags: dict[str, bool]) -> bool:
    job_state = str(state.get("job_state") or "").casefold()
    transfer = str(state.get("transfer_state") or "").casefold()
    exit_code = state.get("exit_code")
    try:
        exit_ok = int(exit_code) == 0
    except Exception:
        exit_ok = exit_code in (None, "")
    state_normal = state.get("orca_terminated_normally") is True or str(state.get("execution_state") or "").casefold() == "orca_terminated_normally"
    return job_state == "completed" and transfer == "downloaded" and exit_ok and (state_normal or flags["normal_termination"])


def _candidate(root: Path, state: Dict[str, Any], intent: str) -> Dict[str, Any]:
    receipt = _read_receipt(root, state)
    items = _downloaded_items(root, state, receipt)
    output_relpath = _primary_output_relpath(root, state, receipt, items)
    geometry_relpath = _primary_geometry_relpath(root, state, receipt, items, output_relpath)
    flags = _read_output_flags(root, output_relpath)
    operational = _operationally_successful(state, flags)
    if intent == "output":
        accepted = operational and bool(output_relpath)
    else:
        accepted = operational and bool(geometry_relpath)
        if intent == "optimized_geometry":
            accepted = accepted and flags["optimization_converged"]

    row: Dict[str, Any] = {
        "submission_id": str(state.get("submission_id") or ""),
        "job_id": str(state.get("job_id") or ""),
        "input_relpath": str(state.get("input_relpath") or ""),
        "job_state": str(state.get("job_state") or ""),
        "execution_state": str(state.get("execution_state") or ""),
        "transfer_state": str(state.get("transfer_state") or ""),
        "exit_code": state.get("exit_code"),
        "updated_at": _state_time(state),
        "operational_success": operational,
        "normal_termination": flags["normal_termination"],
        "optimization_converged": flags["optimization_converged"],
        "accepted_for_intent": accepted,
    }
    if output_relpath:
        row["primary_output_relpath"] = output_relpath
    if geometry_relpath:
        row["primary_geometry_relpath"] = geometry_relpath
    row.update(_record_for_job(root, state))
    return row


def _filter_states(
    states: Iterable[Dict[str, Any]],
    *,
    input_relpath: Optional[str],
    job_id: Optional[str],
    molecule: Optional[str],
) -> list[Dict[str, Any]]:
    rows = list(states)
    if job_id:
        return [row for row in rows if str(row.get("job_id") or "") == str(job_id)]
    if input_relpath:
        wanted = str(input_relpath).replace("\\", "/").strip()
        return [row for row in rows if str(row.get("input_relpath") or "").replace("\\", "/") == wanted]
    if molecule:
        wanted = _norm(molecule)
        exact = [row for row in rows if _norm(Path(str(row.get("input_relpath") or "")).stem) == wanted]
        if exact:
            return exact
        # Conservative fallback for labels like acetylsalicylic-acid vs
        # acetylsalicylic_acid.  Do not use broad substring matching.
        return [row for row in rows if _norm(Path(str(row.get("input_relpath") or "")).stem) == wanted]
    return rows


def resolve_orca_result_artifacts(
    run_id: str,
    *,
    input_relpath: Optional[str] = None,
    job_id: Optional[str] = None,
    molecule: Optional[str] = None,
    intent: str = "optimized_geometry",
) -> Dict[str, Any]:
    """Resolve one accepted ORCA result without using last-written artifacts.

    Retries are grouped by input_relpath.  Failed attempts are retained in the
    provenance payload but never selected as the accepted result.  When a run
    has multiple logical inputs, the caller must supply input_relpath, job_id,
    or a molecule label that exactly normalizes to the input filename stem.
    """

    clean_intent = str(intent or "optimized_geometry").strip().casefold()
    if clean_intent not in _INTENTS:
        return {
            "status": "missing_input",
            "summary": f"intent must be one of {sorted(_INTENTS)}.",
            "run_id": run_id,
        }

    try:
        require_existing_run(run_id)
    except Exception as exc:
        return {"status": "missing", "summary": str(exc), "run_id": run_id}

    root = artifact_root(run_id, create=False)
    states = _filter_states(
        iter_job_states(run_id),
        input_relpath=input_relpath,
        job_id=job_id,
        molecule=molecule,
    )
    if not states:
        return {
            "status": "missing",
            "summary": "No remote ORCA job matched the requested result selector.",
            "run_id": run_id,
        }

    by_input: dict[str, list[Dict[str, Any]]] = defaultdict(list)
    for state in states:
        by_input[str(state.get("input_relpath") or "")].append(state)

    if not any((input_relpath, job_id, molecule)) and len(by_input) > 1:
        logical_inputs = sorted(key for key in by_input if key)
        return {
            "status": "missing_input",
            "summary": "This run contains multiple logical ORCA inputs. Select one input_relpath, job_id, or molecule before resolving a result.",
            "run_id": run_id,
            "logical_inputs": logical_inputs,
        }

    candidates = [_candidate(root, state, clean_intent) for state in states]
    accepted = [row for row in candidates if row.get("accepted_for_intent")]
    accepted.sort(key=lambda row: str(row.get("updated_at") or ""), reverse=True)

    if not accepted:
        return {
            "status": "missing",
            "summary": "Matching jobs were found, but none satisfied the requested result intent and execution/geometry validation.",
            "run_id": run_id,
            "intent": clean_intent,
            "attempts": sorted(candidates, key=lambda row: str(row.get("updated_at") or "")),
        }

    if job_id:
        chosen = accepted[0]
    else:
        # Select the newest accepted retry for the one logical input.  If a
        # molecule selector unexpectedly matched multiple exact input stems,
        # refuse ambiguity rather than choose by recency across scientific
        # branches.
        accepted_inputs = {str(row.get("input_relpath") or "") for row in accepted}
        if len(accepted_inputs) > 1:
            return {
                "status": "missing_input",
                "summary": "The selector matched more than one accepted logical ORCA input; use input_relpath or job_id.",
                "run_id": run_id,
                "intent": clean_intent,
                "matches": accepted,
            }
        chosen = accepted[0]

    chosen_input = str(chosen.get("input_relpath") or "")
    attempts = [row for row in candidates if str(row.get("input_relpath") or "") == chosen_input]
    attempts.sort(key=lambda row: str(row.get("updated_at") or ""))
    superseded = [
        {
            "submission_id": row.get("submission_id"),
            "job_id": row.get("job_id"),
            "job_state": row.get("job_state"),
            "exit_code": row.get("exit_code"),
            "accepted_for_intent": row.get("accepted_for_intent"),
        }
        for row in attempts
        if str(row.get("job_id") or "") != str(chosen.get("job_id") or "")
    ]

    payload: Dict[str, Any] = {
        "status": "completed",
        "summary": "Resolved an accepted ORCA result artifact without using run-level last-written geometry fields.",
        "run_id": run_id,
        "intent": clean_intent,
        "result": chosen,
        "attempt_count": len(attempts),
    }
    if superseded:
        payload["superseded_attempts"] = superseded
    return payload
