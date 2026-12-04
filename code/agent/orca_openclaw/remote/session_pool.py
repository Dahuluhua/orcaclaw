from __future__ import annotations

import threading
from typing import Dict, Optional

from orca_openclaw.remote.config import RemoteProfile, get_profile
from orca_openclaw.remote.ssh_session import SshSession

_SESSIONS: Dict[str, SshSession] = {}
_LOCK = threading.RLock()


def get_session(profile: RemoteProfile) -> SshSession:
    """Return the reusable process-local SSH session for one profile.

    Paramiko clients cannot be shared across processes. The remote workflow
    therefore transfers ownership by phase: probe/upload/idempotent submit reuse
    one main-process session, that session is closed before the background
    monitor starts, and the monitor reuses one of its own sessions for marker
    checks, Slurm inspection, download, and cleanup. Jobs are isolated by the
    immutable submission_id/job_id hierarchy.
    """
    key = profile.host_key or profile.name
    with _LOCK:
        sess = _SESSIONS.get(key)
        if sess is None:
            sess = SshSession(profile)
            _SESSIONS[key] = sess
    sess.open()
    return sess


def get_session_for_profile(profile_name: str = "default", config_path: Optional[str] = None) -> SshSession:
    return get_session(get_profile(profile_name, config_path=config_path))




def close_session(profile: RemoteProfile) -> None:
    """Close and remove one process-local profile session."""

    key = profile.host_key or profile.name
    with _LOCK:
        session = _SESSIONS.pop(key, None)
    if session is not None:
        session.close()


def close_session_for_profile(profile_name: str = "default", config_path: Optional[str] = None) -> None:
    close_session(get_profile(profile_name, config_path=config_path))


def session_snapshot() -> list[dict]:
    with _LOCK:
        return [
            {
                "host_key": key,
                "opened": bool(s.opened),
                "healthy": bool(s.is_healthy()),
                "open_count": int(s.open_count),
                "connect_attempt_count": len(s.connect_attempts),
            }
            for key, s in sorted(_SESSIONS.items())
        ]


def close_all() -> None:
    with _LOCK:
        for sess in _SESSIONS.values():
            sess.close()
        _SESSIONS.clear()
