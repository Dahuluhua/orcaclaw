from __future__ import annotations

import os
import posixpath
import shlex
import threading
import time
from pathlib import Path
from typing import Optional, Tuple

from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.ssh_config import SshConfig, load_ssh_config, safe_host_key


class SshSession:
    """One reusable Paramiko session per remote profile/host in this process.

    SSH and SFTP operations are serialized with a per-session lock. Remote jobs
    run in the background on the cluster; the lock is only held during short
    transport operations. Cross-process host exclusion is intentionally not done
    here: separate OpenClaw processes may open their own SSH connection and
    manage separate run_id/job_id workspaces.
    """

    def __init__(self, profile: RemoteProfile):
        self.profile = profile
        self.ssh_config: Optional[SshConfig] = None
        self.host_key = profile.host_key
        self.client = None
        self.sftp = None
        self.remote_home: Optional[str] = None
        self.opened = False
        self.open_count = 0
        self.lock = threading.RLock()
        self.connect_attempts = []

    def is_healthy(self) -> bool:
        """Return whether the cached SSH transport is currently usable.

        This is deliberately a transport fact, not a job/workflow judgement. It
        prevents stale Paramiko client objects from being treated as live just
        because Python objects still exist after a network disconnect.
        """
        if not self.opened or self.client is None or self.sftp is None:
            return False
        try:
            transport = self.client.get_transport()
            return bool(transport and transport.is_active())
        except Exception:
            return False

    def open(self) -> "SshSession":
        with self.lock:
            if self.is_healthy():
                return self
            if self.client is not None or self.sftp is not None or self.opened:
                self.close()
            self.ssh_config = load_ssh_config(self.profile.absolute_ssh_config_path)
            if not self.host_key or self.host_key == self.profile.name:
                self.host_key = safe_host_key(self.ssh_config.user, self.ssh_config.host, self.ssh_config.port)
            retries = int(self.profile.ssh.get("connect_retries") or 5)
            delay = float(self.profile.ssh.get("retry_delay_seconds") or 3.0)
            backoff = float(self.profile.ssh.get("backoff_factor") or 1.5)
            last_error = None
            for i in range(retries):
                row = {
                    "attempt": i + 1,
                    "retry": retries,
                    "host": self.ssh_config.host,
                    "user": self.ssh_config.user,
                    "port": self.ssh_config.port,
                    "status": "started",
                    "timestamp": time.time(),
                }
                self.connect_attempts.append(row)
                try:
                    self._connect_once()
                    row.update({"status": "success", "remote_home": self.remote_home, "timestamp": time.time()})
                    self.opened = True
                    self.open_count += 1
                    return self
                except Exception as exc:
                    last_error = exc
                    row.update({"status": "failed", "error_type": type(exc).__name__, "error": str(exc), "timestamp": time.time()})
                    self.close()
                    if i < retries - 1:
                        time.sleep(delay)
                        delay *= backoff
            raise RuntimeError(f"SSH connection failed after {retries} attempts: {last_error}")

    def _connect_once(self) -> None:
        try:
            import paramiko
        except Exception as exc:
            raise RuntimeError("paramiko is required for remote ORCA execution. Install requirements.txt.") from exc
        assert self.ssh_config is not None
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        kwargs = {
            "hostname": self.ssh_config.host,
            "port": self.ssh_config.port,
            "username": self.ssh_config.user,
            "timeout": float(self.profile.ssh.get("connect_timeout_seconds") or 15),
            "banner_timeout": float(self.profile.ssh.get("banner_timeout_seconds") or 60),
            "auth_timeout": float(self.profile.ssh.get("auth_timeout_seconds") or 60),
            "look_for_keys": False,
            "allow_agent": False,
        }
        if self.ssh_config.key_path:
            kwargs["pkey"] = _load_private_key(paramiko, self.ssh_config.key_path)
        elif self.ssh_config.password:
            kwargs["password"] = self.ssh_config.password
        else:
            raise ValueError("SSH config must contain key_path or password/SSH_PASSWORD.")
        client.connect(**kwargs)
        transport = client.get_transport()
        if transport is not None:
            transport.set_keepalive(int(self.profile.ssh.get("keepalive_seconds") or 30))
        self.client = client
        self.sftp = client.open_sftp()

        # IMPORTANT: do not call self.exec() here. self.exec() calls
        # ensure_open(), and self.opened is still False while _connect_once()
        # is establishing the session. Calling self.exec() here would recurse
        # back into open() and repeatedly reconnect. Use the freshly connected
        # Paramiko client directly to initialize remote_home.
        stdin, stdout, stderr = client.exec_command("pwd -P")
        out = stdout.read().decode("utf-8", errors="replace")
        err = stderr.read().decode("utf-8", errors="replace")
        code = int(stdout.channel.recv_exit_status())
        if code != 0:
            raise RuntimeError(f"remote pwd failed code={code} stderr={err}")
        self.remote_home = out.strip()

    def close(self) -> None:
        with self.lock:
            try:
                if self.sftp is not None:
                    self.sftp.close()
            except Exception:
                pass
            try:
                if self.client is not None:
                    self.client.close()
            except Exception:
                pass
            self.sftp = None
            self.client = None
            self.opened = False

    def ensure_open(self) -> None:
        if not self.is_healthy():
            self.open()

    def _reopen_after_transport_failure(self) -> None:
        self.close()
        self.open()

    def _operation_attempts(self) -> int:
        return max(1, int(self.profile.ssh.get("operation_attempts") or 5))

    def _run_with_reconnect(self, operation):
        attempts = self._operation_attempts()
        delay = float(self.profile.ssh.get("retry_delay_seconds") or 3.0)
        backoff = float(self.profile.ssh.get("backoff_factor") or 1.5)
        last_error = None
        for index in range(attempts):
            try:
                self.ensure_open()
                return operation()
            except Exception as exc:
                if getattr(exc, "errno", None) == 2 or isinstance(exc, FileNotFoundError):
                    raise
                last_error = exc
                self.close()
                if index < attempts - 1:
                    time.sleep(delay)
                    delay *= backoff
        raise RuntimeError(f"SSH operation failed after {attempts} attempts: {last_error}") from last_error

    def _exec_once(self, command: str, *, timeout: Optional[float] = None) -> Tuple[int, str, str]:
        with self.lock:
            assert self.client is not None
            stdin, stdout, stderr = self.client.exec_command(command, timeout=timeout)
            out = stdout.read().decode("utf-8", errors="replace")
            err = stderr.read().decode("utf-8", errors="replace")
            code = int(stdout.channel.recv_exit_status())
        return code, out, err

    def exec(
        self,
        command: str,
        *,
        check: bool = False,
        timeout: Optional[float] = None,
        retry_transport: bool = True,
    ) -> Tuple[int, str, str]:
        """Execute one remote command.

        Transport retries are safe for read-only/idempotent commands and are
        enabled by default. Callers issuing a non-idempotent command such as
        ``sbatch`` must pass ``retry_transport=False`` so a lost response cannot
        create duplicate remote work.
        """

        if retry_transport:
            code, out, err = self._run_with_reconnect(lambda: self._exec_once(command, timeout=timeout))
        else:
            self.ensure_open()
            code, out, err = self._exec_once(command, timeout=timeout)
        if check and code != 0:
            raise RuntimeError(f"remote command failed code={code}\nCMD:\n{command}\nSTDOUT:\n{out}\nSTDERR:\n{err}")
        return code, out, err

    def remote_abspath(self, path: str) -> str:
        if path.startswith("/"):
            return path
        home = self.remote_home or "~"
        return posixpath.join(home, path)

    def mkdir_p(self, remote_path: str) -> None:
        self.ensure_open()
        self.exec("mkdir -p " + shlex.quote(self.remote_abspath(remote_path)), check=True)

    def put_file(self, local: Path, remote_path: str) -> None:
        self.ensure_open()
        absolute = self.remote_abspath(remote_path)
        self.mkdir_p(posixpath.dirname(absolute))
        def operation():
            with self.lock:
                assert self.sftp is not None
                self.sftp.put(str(local), absolute)
        self._run_with_reconnect(operation)

    def get_file(self, remote_path: str, local: Path) -> None:
        self.ensure_open()
        absolute = self.remote_abspath(remote_path)
        local.parent.mkdir(parents=True, exist_ok=True)
        def operation():
            with self.lock:
                assert self.sftp is not None
                self.sftp.get(absolute, str(local))
        self._run_with_reconnect(operation)

    def exists(self, remote_path: str) -> bool:
        self.ensure_open()
        absolute = self.remote_abspath(remote_path)
        def operation():
            with self.lock:
                assert self.sftp is not None
                self.sftp.stat(absolute)
            return True
        try:
            return bool(self._run_with_reconnect(operation))
        except Exception as exc:
            cause = exc.__cause__ if isinstance(exc, RuntimeError) else exc
            if getattr(cause, "errno", None) == 2 or isinstance(cause, FileNotFoundError):
                return False
            raise

    def listdir(self, remote_path: str) -> list[str]:
        self.ensure_open()
        absolute = self.remote_abspath(remote_path)
        def operation():
            with self.lock:
                assert self.sftp is not None
                return list(self.sftp.listdir(absolute))
        return list(self._run_with_reconnect(operation))


def _load_private_key(paramiko, key_path: str):
    key_path = os.path.expanduser(str(key_path))
    last_error = None
    for cls in [paramiko.RSAKey, paramiko.Ed25519Key, paramiko.ECDSAKey]:
        try:
            return cls.from_private_key_file(key_path)
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f"Could not load private key {key_path}: {last_error}")
