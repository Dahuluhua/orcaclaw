from __future__ import annotations

import hashlib
import json
import os
import time
from pathlib import Path
from typing import Optional

from orca_openclaw.core.paths import outputs_root


class HostLock:
    """Simple cross-process lock to avoid opening many SSH sessions to one host."""

    def __init__(self, host_key: str, *, stale_seconds: int = 1800):
        self.host_key = host_key
        self.stale_seconds = int(stale_seconds or 1800)
        self.path = outputs_root() / "remote_locks" / (hashlib.sha1(host_key.encode("utf-8")).hexdigest() + ".lock")
        self.acquired = False

    def acquire(self) -> bool:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        now = time.time()
        if self.path.exists():
            try:
                data = json.loads(self.path.read_text(encoding="utf-8"))
                ts = float(data.get("timestamp") or 0)
                pid = int(data.get("pid") or -1)
                if now - ts < self.stale_seconds and _pid_alive(pid):
                    return False
            except Exception:
                pass
            try:
                self.path.unlink()
            except Exception:
                return False
        payload = {"host_key": self.host_key, "pid": os.getpid(), "timestamp": now}
        self.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        self.acquired = True
        return True

    def heartbeat(self) -> None:
        if not self.acquired:
            return
        payload = {"host_key": self.host_key, "pid": os.getpid(), "timestamp": time.time()}
        self.path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    def release(self) -> None:
        if self.acquired:
            try:
                self.path.unlink()
            except FileNotFoundError:
                pass
            self.acquired = False

    def __enter__(self):
        if not self.acquire():
            raise RuntimeError(f"Remote host lock is already held for {self.host_key}")
        return self

    def __exit__(self, exc_type, exc, tb):
        self.release()
        return False


def _pid_alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return True
    except Exception:
        return False
