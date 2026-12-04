from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class SshConfig:
    host: str
    user: str
    port: int = 22
    key_path: Optional[str] = None
    password: Optional[str] = None


def load_ssh_config(path: Path) -> SshConfig:
    if not path.exists():
        raise FileNotFoundError(f"SSH config not found: {path}")
    cfg = json.loads(path.read_text(encoding="utf-8"))
    host = os.environ.get("ORCA_SSH_HOST") or cfg.get("host") or cfg.get("hostname")
    user = os.environ.get("ORCA_SSH_USER") or cfg.get("user") or cfg.get("username")
    if not host or not user:
        raise ValueError("SSH config must include host and user/username, or ORCA_SSH_HOST/ORCA_SSH_USER.")
    key_path = (
        os.environ.get("ORCA_SSH_KEY_PATH")
        or cfg.get("key_path")
        or cfg.get("key_filename")
        or cfg.get("private_key")
    )
    password = os.environ.get("ORCA_SSH_PASSWORD") or cfg.get("password") or os.environ.get("SSH_PASSWORD")
    port = int(os.environ.get("ORCA_SSH_PORT") or cfg.get("port") or 22)
    return SshConfig(
        host=str(host),
        user=str(user),
        port=port,
        key_path=str(key_path) if key_path else None,
        password=str(password) if password else None,
    )


def safe_host_key(user: str, host: str, port: int) -> str:
    raw = f"{user}@{host}:{port}"
    return "".join(ch if ch.isalnum() or ch in "_.-@" else "_" for ch in raw)
