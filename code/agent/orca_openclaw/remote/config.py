from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from orca_openclaw.core.paths import project_root


@dataclass
class RemoteProfile:
    name: str
    ssh_config_path: str
    host_key: str
    remote_root: str
    ssh: Dict[str, Any] = field(default_factory=dict)
    scheduler: Dict[str, Any] = field(default_factory=dict)
    runner: Dict[str, Any] = field(default_factory=dict)
    download: Dict[str, Any] = field(default_factory=dict)
    remote_cleanup: Dict[str, Any] = field(default_factory=dict)
    queue: Dict[str, Any] = field(default_factory=dict)
    resources: Dict[str, Any] = field(default_factory=dict)

    @property
    def absolute_ssh_config_path(self) -> Path:
        p = Path(self.ssh_config_path).expanduser()
        if not p.is_absolute():
            p = project_root() / p
        return p.resolve()


def default_remote_config_path() -> Path:
    return project_root() / "configs" / "remote_execution.default.json"


def load_remote_config(config_path: Optional[str] = None) -> Dict[str, Any]:
    path = Path(config_path).expanduser() if config_path else default_remote_config_path()
    if not path.is_absolute():
        path = (project_root() / path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"Remote execution config not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def pending_advisory_settings(config_path: Optional[str] = None) -> Dict[str, int]:
    raw = load_remote_config(config_path).get("pending_advisory") or {}
    interval_seconds = int(raw.get("interval_seconds", 600))
    max_notifications = int(raw.get("max_notifications", 2))
    if interval_seconds < 60:
        raise ValueError("pending_advisory.interval_seconds must be at least 60")
    if max_notifications < 0:
        raise ValueError("pending_advisory.max_notifications must be non-negative")
    return {
        "interval_seconds": interval_seconds,
        "max_notifications": max_notifications,
    }


def get_profile(profile: str = "default", config_path: Optional[str] = None) -> RemoteProfile:
    cfg = load_remote_config(config_path)
    profiles = cfg.get("profiles") or {}
    if profile not in profiles:
        raise KeyError(f"Remote execution profile not found: {profile}")
    p = dict(profiles[profile] or {})
    return RemoteProfile(
        name=profile,
        ssh_config_path=str(p.get("ssh_config_path") or "configs/ssh_config.json"),
        host_key=str(p.get("host_key") or profile),
        remote_root=str(p.get("remote_root") or "orca_workflow_OCruns2"),
        ssh=dict(p.get("ssh") or {}),
        scheduler=dict(p.get("scheduler") or {}),
        runner=dict(p.get("runner") or {}),
        download=dict(p.get("download") or {}),
        remote_cleanup=dict(p.get("remote_cleanup") or {}),
        queue=dict(p.get("queue") or {}),
        resources=dict(p.get("resources") or {}),
    )


def list_profiles(config_path: Optional[str] = None) -> List[str]:
    cfg = load_remote_config(config_path)
    return sorted((cfg.get("profiles") or {}).keys())
