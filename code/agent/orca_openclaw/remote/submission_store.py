from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any, Dict, Iterable, Optional

from orca_openclaw.core.json_io import read_json, update_json, write_json
from orca_openclaw.core.run_store import artifact_root, record_artifact


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def submission_hash(run_id: str, mode: str, input_relpaths: Iterable[str], profile: str, stamp: Optional[str] = None) -> str:
    h = hashlib.sha1()
    h.update(run_id.encode("utf-8"))
    h.update(str(mode or "").encode("utf-8"))
    h.update(str(profile or "").encode("utf-8"))
    for item in input_relpaths:
        h.update(str(item).encode("utf-8"))
    h.update(str(stamp or time.time_ns()).encode("utf-8"))
    return "sub_" + h.hexdigest()[:12]


def submissions_root(run_id: str, *, create: bool = False) -> Path:
    root = artifact_root(run_id, create=False) / "remote" / "submissions"
    if create:
        root.mkdir(parents=True, exist_ok=True)
    return root


def submission_dir(run_id: str, submission_id: str, *, create: bool = False) -> Path:
    path = submissions_root(run_id, create=create) / str(submission_id)
    if create:
        path.mkdir(parents=True, exist_ok=True)
    return path


def state_path(run_id: str, submission_id: str, *, create: bool = False) -> Path:
    return submission_dir(run_id, submission_id, create=create) / "submission_state.json"


def event_path(run_id: str, submission_id: str, *, create: bool = False) -> Path:
    return submission_dir(run_id, submission_id, create=create) / "events.jsonl"


def append_submission_event(run_id: str, submission_id: str, event: Dict[str, Any]) -> None:
    p = event_path(run_id, submission_id, create=True)
    payload = dict(event)
    payload.setdefault("timestamp", now_iso())
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def read_submission_state(run_id: str, submission_id: str) -> Dict[str, Any]:
    p = state_path(run_id, submission_id, create=False)
    if p.exists():
        data = read_json(p)
        return data if isinstance(data, dict) else {"run_id": run_id, "submission_id": submission_id, "submission_state": "missing"}
    return {"run_id": run_id, "submission_id": submission_id, "submission_state": "missing"}


def write_submission_state(run_id: str, submission_id: str, **updates: Any) -> Dict[str, Any]:
    path = state_path(run_id, submission_id, create=True)

    def mutate(value: Any) -> Dict[str, Any]:
        state = dict(value) if isinstance(value, dict) else {}
        state.update(updates)
        state.setdefault("run_id", run_id)
        state.setdefault("submission_id", submission_id)
        state.setdefault("created_at", now_iso())
        state["updated_at"] = now_iso()
        return state

    state = update_json(path, mutate, default={})
    record_artifact(run_id, kind="remote_submission_state", relpath=f"remote/submissions/{submission_id}/submission_state.json", name="submission_state.json")
    return state


def iter_submission_states(run_id: str) -> list[dict[str, Any]]:
    root = submissions_root(run_id, create=False)
    if not root.exists():
        return []
    items: list[dict[str, Any]] = []
    for p in sorted(root.glob("*/submission_state.json")):
        try:
            data = read_json(p)
            if isinstance(data, dict):
                items.append(data)
        except Exception:
            pass
    return sorted(items, key=lambda item: str(item.get("updated_at") or item.get("created_at") or ""))
