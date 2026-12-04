from __future__ import annotations

import hashlib
import json
import os
import time
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

from orca_openclaw.core.paths import outputs_root

_OWNER_UUID = str(uuid.uuid4())


def lease_path(host_key: str) -> Path:
    return outputs_root() / "remote_locks" / (hashlib.sha1(host_key.encode("utf-8")).hexdigest() + ".lease.json")


def read_lease(host_key: str) -> Dict[str, Any]:
    p = lease_path(host_key)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def acquire_or_heartbeat_lease(host_key: str, *, stale_seconds: int = 1800, active_job_ids: Optional[List[str]] = None) -> Dict[str, Any]:
    p = lease_path(host_key)
    p.parent.mkdir(parents=True, exist_ok=True)
    now = time.time()
    existing = read_lease(host_key)
    if existing:
        owner_pid = int(existing.get("owner_pid") or -1)
        owner_uuid = str(existing.get("owner_uuid") or "")
        heartbeat = float(existing.get("heartbeat_at_epoch") or existing.get("timestamp") or 0)
        same_owner = owner_pid == os.getpid() and owner_uuid == _OWNER_UUID
        if not same_owner and now - heartbeat < int(stale_seconds or 1800) and _pid_alive(owner_pid):
            raise RuntimeError(f"Remote host lease is held by another live process for {host_key}.")
    payload = {
        "host_key": host_key,
        "owner_pid": os.getpid(),
        "owner_uuid": _OWNER_UUID,
        "heartbeat_at_epoch": now,
        "heartbeat_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "active_job_ids": active_job_ids or existing.get("active_job_ids") or [],
    }
    p.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload


def heartbeat_lease(host_key: str, *, active_job_ids: Optional[List[str]] = None) -> Dict[str, Any]:
    data = read_lease(host_key)
    return acquire_or_heartbeat_lease(host_key, stale_seconds=999999999, active_job_ids=active_job_ids or data.get("active_job_ids") or [])


def release_lease(host_key: str) -> None:
    p = lease_path(host_key)
    data = read_lease(host_key)
    if data.get("owner_pid") == os.getpid() and data.get("owner_uuid") == _OWNER_UUID:
        try:
            p.unlink()
        except FileNotFoundError:
            pass


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return True
    except Exception:
        return False
