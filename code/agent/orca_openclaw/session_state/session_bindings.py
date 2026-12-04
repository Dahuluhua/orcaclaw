from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.json_io import read_json, write_json
from orca_openclaw.core.paths import runs_root
from orca_openclaw.core.run_store import require_existing_run, run_exists
from orca_openclaw.core.redaction import redact_value


def now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def session_key_hash_from_event(event: dict[str, Any]) -> str:
    key = _session_key_from_event(event)
    if not key:
        return ""
    return hashlib.sha256(key.encode("utf-8", errors="replace")).hexdigest()[:16]


def session_binding_path(run_id: str) -> Path:
    return require_existing_run(run_id) / "logs" / "session_binding.json"


def bind_session_to_run(
    event: dict[str, Any],
    *,
    run_id: str,
    source: str,
    tool: Optional[str] = None,
) -> dict[str, Any]:
    """Bind exactly one OpenClaw session to exactly one initialized ORCA run.

    Binding is immutable for the session lifetime. It is persisted inside the
    run workspace; raw session keys are never written.
    """

    rid = str(run_id or "").strip()
    if not rid or not run_exists(rid):
        return {"status": "skipped", "reason": "invalid_run_id"}
    skh = session_key_hash_from_event(event)
    if not skh:
        return {"status": "skipped", "reason": "missing_session_key"}

    existing_run = _find_run_for_session_hash(skh)
    if existing_run and existing_run != rid:
        return {
            "status": "conflict",
            "reason": "session_already_bound",
            "run_id": existing_run,
            "requested_run_id": rid,
        }

    path = session_binding_path(rid)
    if path.exists():
        data = _read_binding_file(path)
        existing_hash = str(data.get("session_key_hash") or "")
        if existing_hash and existing_hash != skh:
            return {
                "status": "conflict",
                "reason": "run_already_bound_to_other_session",
                "run_id": rid,
            }
        return {"status": "already_bound", "session_key_hash": skh, "run_id": rid}

    entry: dict[str, Any] = {
        "session_key_hash": skh,
        "run_id": rid,
        "bound_at": now_iso(),
        "source": str(source or "unknown")[:120],
    }
    if tool:
        entry["tool"] = str(tool)[:120]
    write_json(path, entry)
    return {"status": "bound", "session_key_hash": skh, "run_id": rid}


def get_session_bound_run_id(event: dict[str, Any]) -> str:
    skh = session_key_hash_from_event(event)
    if not skh:
        return ""
    return _find_run_for_session_hash(skh)


def release_session_binding(event: dict[str, Any], *, reason: str = "session_end") -> dict[str, Any]:
    """Release a binding only at an explicit OpenClaw session lifecycle boundary."""

    skh = session_key_hash_from_event(event)
    if not skh:
        return {"status": "skipped", "reason": "missing_session_key"}
    rid = _find_run_for_session_hash(skh)
    if not rid:
        return {"status": "skipped", "reason": "not_bound"}
    path = session_binding_path(rid)
    try:
        path.unlink(missing_ok=True)
    except Exception as exc:
        return {"status": "failed", "run_id": rid, "reason": f"{type(exc).__name__}: {exc}"}
    return {"status": "released", "run_id": rid, "reason": reason}


def append_plugin_diagnostic(event: dict[str, Any], diagnostic: dict[str, Any]) -> None:
    """Write diagnostics only when a session is already bound to a run."""

    rid = get_session_bound_run_id(event)
    if not rid:
        return
    payload = {
        "timestamp": now_iso(),
        "session_key_hash": session_key_hash_from_event(event),
        **dict(redact_value(diagnostic, max_string_chars=1000) or {}),
    }
    path = require_existing_run(rid) / "logs" / "plugin_diagnostics.jsonl"
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def _find_run_for_session_hash(session_key_hash: str) -> str:
    if not session_key_hash:
        return ""
    root = runs_root()
    if not root.exists():
        return ""
    for path in root.glob("*/logs/session_binding.json"):
        data = _read_binding_file(path)
        if str(data.get("session_key_hash") or "") != session_key_hash:
            continue
        rid = str(data.get("run_id") or path.parents[1].name)
        if run_exists(rid):
            return rid
    return ""


def _read_binding_file(path: Path) -> dict[str, Any]:
    try:
        data = read_json(path)
    except Exception:
        return {}
    return data if isinstance(data, dict) else {}


def _session_key_from_event(event: dict[str, Any]) -> str:
    if not isinstance(event, dict):
        return ""
    trusted = event.get("trustedContext") or event.get("_trusted_openclaw_context")
    candidates = [trusted, event, event.get("context"), event.get("ctx"), event.get("session"), event.get("metadata"), event.get("meta")]
    for src in candidates:
        if not isinstance(src, dict):
            continue
        for key in ["sessionKey", "session_key", "sessionId", "session_id", "conversationId", "threadId", "thread_id", "key", "id"]:
            value = src.get(key)
            if value:
                return str(value)
    channel = event.get("channel") or event.get("channelId") or ""
    peer = event.get("peer") or event.get("sender") or event.get("user") or ""
    if channel or peer:
        return f"channel={channel}|peer={peer}"
    return ""
