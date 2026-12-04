from __future__ import annotations

import contextlib
import fcntl
import json
import os
import shutil
import socket
import struct
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, Iterator, Optional

from orca_openclaw.visualization.avogadro import (
    AVOGADRO_FLATPAK_APP_ID,
    _launch_avogadro_process,
    inspect_avogadro,
    validate_visualization_source,
)


DEFAULT_SOCKET_NAME = "avogadro"
DEFAULT_STARTUP_TIMEOUT_SECONDS = 15.0
DEFAULT_GRAPHIC_TIMEOUT_SECONDS = 20.0


class AvogadroRpcError(RuntimeError):
    pass


def _flatpak_socket_path() -> Path:
    runtime = str(os.getenv("XDG_RUNTIME_DIR") or "").strip()
    runtime_root = Path(runtime) if runtime else Path("/run/user") / str(os.getuid())
    return runtime_root / ".flatpak" / AVOGADRO_FLATPAK_APP_ID / "tmp" / DEFAULT_SOCKET_NAME


def _socket_candidates(explicit: str | Path | None = None) -> list[Path]:
    if explicit is not None:
        return [Path(explicit).expanduser()]
    candidates = [Path(tempfile.gettempdir()) / DEFAULT_SOCKET_NAME, _flatpak_socket_path()]
    result: list[Path] = []
    for candidate in candidates:
        if candidate not in result:
            result.append(candidate)
    return result


def resolve_avogadro_socket_path(explicit: str | Path | None = None) -> Path:
    """Resolve a native socket first, then the current user's Flatpak socket."""

    candidates = _socket_candidates(explicit)
    if explicit is not None:
        return candidates[0]
    for candidate in candidates:
        if candidate.is_socket():
            return candidate
    return candidates[0]


def _is_flatpak_socket(path: str | Path) -> bool:
    return Path(path).expanduser() == _flatpak_socket_path()


class AvogadroRpcClient:
    """Small JSON-RPC client for Avogadro's QLocalSocket transport.

    Avogadro prefixes each UTF-8 JSON packet with a 4-byte big-endian payload
    length.  The socket is normally ``/tmp/avogadro`` on Linux/WSL.
    """

    def __init__(self, socket_path: str | Path | None = None, timeout: float = 10.0):
        self.socket_path = resolve_avogadro_socket_path(socket_path)
        self.timeout = float(timeout)

    def call(self, method: str, params: Optional[Dict[str, Any]] = None, *, request_id: int = 1) -> Dict[str, Any]:
        body = json.dumps(
            {
                "jsonrpc": "2.0",
                "id": int(request_id),
                "method": str(method),
                "params": dict(params or {}),
            },
            ensure_ascii=True,
            separators=(",", ":"),
        ).encode("ascii")
        packet = struct.pack(">I", len(body)) + body

        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        try:
            sock.connect(str(self.socket_path))
            sock.sendall(packet)
            header = _recv_exact(sock, 4)
            if len(header) != 4:
                raise AvogadroRpcError("Avogadro RPC returned an incomplete packet header.")
            size = struct.unpack(">I", header)[0]
            payload = _recv_exact(sock, size)
            if len(payload) != size:
                raise AvogadroRpcError("Avogadro RPC returned an incomplete packet payload.")
        except (OSError, socket.timeout) as exc:
            raise AvogadroRpcError(f"Avogadro RPC transport failed: {exc}") from exc
        finally:
            sock.close()

        text = payload.decode("utf-8", errors="replace")
        try:
            decoded = json.loads(text)
        except Exception:
            return {"raw_response": text}
        return decoded if isinstance(decoded, dict) else {"response": decoded}

    def probe(self) -> bool:
        sock = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        sock.settimeout(min(self.timeout, 1.0))
        try:
            sock.connect(str(self.socket_path))
            return True
        except OSError:
            return False
        finally:
            sock.close()

    def ping(self) -> bool:
        """Verify that the connected local socket is an Avogadro RPC server."""

        try:
            response = self.call("internalPing", {}, request_id=0)
        except AvogadroRpcError:
            return False
        return response.get("result") == "pong"


def _recv_exact(sock: socket.socket, size: int) -> bytes:
    chunks: list[bytes] = []
    remaining = int(size)
    while remaining > 0:
        chunk = sock.recv(remaining)
        if not chunk:
            break
        chunks.append(chunk)
        remaining -= len(chunk)
    return b"".join(chunks)


def _available_rpc_client() -> Optional[AvogadroRpcClient]:
    """Find a live native server first, with Flatpak as a strict fallback."""

    for socket_path in _socket_candidates():
        if not socket_path.is_socket():
            continue
        client = AvogadroRpcClient(socket_path)
        if not client.probe():
            continue
        # Preserve the original native compatibility contract. The Flatpak
        # fallback is additionally authenticated as Avogadro via internalPing.
        if _is_flatpak_socket(socket_path) and not client.ping():
            continue
        return client
    return None


def _flatpak_staging_roots() -> tuple[Path, Path]:
    """Return host and sandbox views of the Flatpak application's temp cache."""

    host = (
        Path.home()
        / ".var"
        / "app"
        / AVOGADRO_FLATPAK_APP_ID
        / "cache"
        / "tmp"
        / "orca-openclaw"
    )
    return host, Path("/var/tmp/orca-openclaw")


@contextlib.contextmanager
def _rpc_file_bridge(
    socket_path: str | Path,
    source: Path,
    output: Path,
) -> Iterator[tuple[Path, Path, Path]]:
    """Map host files into Flatpak without granting project-wide access.

    Native/AppImage RPC keeps the exact original paths. Flatpak maps its
    per-application host cache ``.../cache/tmp`` to ``/var/tmp`` inside the
    sandbox, so a private temporary directory gives both sides a safe view.
    """

    if not _is_flatpak_socket(socket_path):
        yield source, output, output
        return

    host_root, sandbox_root = _flatpak_staging_roots()
    host_root.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.TemporaryDirectory(prefix="render-", dir=host_root) as directory:
        host_directory = Path(directory)
        staged_source = host_directory / f"source{source.suffix.casefold()}"
        staged_output = host_directory / "render.png"
        shutil.copyfile(source, staged_source)
        staged_source.chmod(0o600)
        sandbox_directory = sandbox_root / host_directory.name
        yield (
            sandbox_directory / staged_source.name,
            sandbox_directory / staged_output.name,
            staged_output,
        )


def _copy_output_atomically(source: Path, destination: Path) -> None:
    descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{destination.name}.",
        suffix=".tmp",
        dir=destination.parent,
    )
    os.close(descriptor)
    temporary = Path(temporary_name)
    try:
        shutil.copyfile(source, temporary)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


@contextlib.contextmanager
def avogadro_render_lock(
    lock_path: str | Path | None = None,
    *,
    timeout_seconds: float = 60.0,
) -> Iterator[None]:
    """Serialize RPC render sequences across OpenClaw sessions with a deadline.

    One Avogadro GUI/RPC server owns one active scene. Holding a process-wide
    file lock prevents two sessions from interleaving openFile/saveGraphic and
    accidentally saving each other's images. The lock acquisition is bounded:
    a stale/long-running renderer must never block an MCP tool forever.
    """

    path = Path(lock_path or (Path(tempfile.gettempdir()) / "orca_openclaw_avogadro_render.lock"))
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + max(1.0, float(timeout_seconds))
    with path.open("a+") as handle:
        while True:
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= deadline:
                    raise AvogadroRpcError(
                        f"Timed out waiting for the shared Avogadro render lock after {float(timeout_seconds):g}s."
                    )
                time.sleep(0.1)
        try:
            yield
        finally:
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def ensure_avogadro_rpc(
    *,
    executable: Optional[str] = None,
    startup_timeout_seconds: float = DEFAULT_STARTUP_TIMEOUT_SECONDS,
) -> Dict[str, Any]:
    client = _available_rpc_client()
    if client is not None:
        return {
            "status": "completed",
            "summary": "Avogadro RPC is already available.",
            "socket_path": str(client.socket_path),
            "started": False,
        }

    status = inspect_avogadro(executable)
    if not status.available:
        return {
            "status": "blocked",
            "summary": "Avogadro 2 executable was not found.",
            "avogadro": status.to_dict(),
        }
    if not status.display_available:
        return {
            "status": "blocked",
            "summary": "Avogadro 2 needs a GUI display/WSLg for native RPC rendering.",
            "avogadro": status.to_dict(),
        }

    try:
        proc = _launch_avogadro_process(status.executable)
    except Exception as exc:
        return {
            "status": "failed",
            "summary": f"Failed to launch Avogadro 2 for RPC rendering: {exc}",
            "avogadro": status.to_dict(),
        }

    deadline = time.monotonic() + max(1.0, float(startup_timeout_seconds))
    while time.monotonic() < deadline:
        client = _available_rpc_client()
        if client is not None:
            return {
                "status": "completed",
                "summary": "Started Avogadro 2 and connected to its RPC socket.",
                "socket_path": str(client.socket_path),
                "started": True,
                "pid": proc.pid,
                "avogadro": status.to_dict(),
            }
        if proc.poll() not in (None, 0):
            return {
                "status": "failed",
                "summary": f"Avogadro 2 exited before RPC became ready (code {proc.returncode}).",
                "pid": proc.pid,
                "avogadro": status.to_dict(),
            }
        time.sleep(0.2)

    return {
        "status": "failed",
        "summary": "Timed out waiting for the Avogadro RPC socket.",
        "pid": proc.pid,
        "socket_path": str(resolve_avogadro_socket_path()),
        "avogadro": status.to_dict(),
    }


def render_file_to_png(
    source_path: str | Path,
    output_png: str | Path,
    *,
    executable: Optional[str] = None,
    scene_wait_seconds: float = 1.5,
    save_timeout_seconds: float = DEFAULT_GRAPHIC_TIMEOUT_SECONDS,
) -> Dict[str, Any]:
    """Open one Avogadro-supported file and save the active scene to PNG.

    This uses Avogadro's JSON-RPC ``openFile`` and ``saveGraphic`` messages.
    Runtime success is accepted only when the requested PNG appears and is
    non-empty; this intentionally guards against RPC extensions that may be
    unavailable in a particular Avogadro build.
    """

    source = Path(source_path).expanduser().resolve()
    output = Path(output_png).expanduser().resolve()
    ok, reason = validate_visualization_source(source)
    if not ok:
        return {"status": "missing_input", "summary": reason, "source_path": str(source)}
    if output.suffix.casefold() != ".png":
        return {"status": "missing_input", "summary": "Avogadro graphic output must end with .png."}
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        output.unlink(missing_ok=True)
    except Exception:
        pass

    try:
        with avogadro_render_lock(timeout_seconds=max(30.0, float(save_timeout_seconds) + 10.0)):
            readiness = ensure_avogadro_rpc(executable=executable)
            if str(readiness.get("status") or "") != "completed":
                return readiness

            socket_path = str(readiness.get("socket_path") or "") or None
            client = AvogadroRpcClient(socket_path=socket_path)
            with _rpc_file_bridge(client.socket_path, source, output) as (
                rpc_source,
                rpc_output,
                observed_output,
            ):
                try:
                    open_reply = client.call("openFile", {"fileName": str(rpc_source)}, request_id=101)
                except Exception as exc:
                    return {
                        "status": "failed",
                        "summary": f"Avogadro openFile RPC failed: {exc}",
                        "source_path": str(source),
                    }

                time.sleep(max(0.0, float(scene_wait_seconds)))
                try:
                    save_reply = client.call("saveGraphic", {"fileName": str(rpc_output)}, request_id=102)
                except Exception as exc:
                    return {
                        "status": "failed",
                        "summary": f"Avogadro saveGraphic RPC failed: {exc}",
                        "source_path": str(source),
                        "open_reply": open_reply,
                    }

                deadline = time.monotonic() + max(1.0, float(save_timeout_seconds))
                while time.monotonic() < deadline:
                    if observed_output.is_file() and observed_output.stat().st_size > 0:
                        if observed_output != output:
                            _copy_output_atomically(observed_output, output)
                        return {
                            "status": "completed",
                            "summary": "Saved a PNG from Avogadro 2 through JSON-RPC.",
                            "source_path": str(source),
                            "image_path": str(output),
                            "renderer": "Avogadro 2 JSON-RPC",
                            "open_reply": open_reply,
                            "save_reply": save_reply,
                            "rpc": readiness,
                        }
                    time.sleep(0.1)
    except (AvogadroRpcError, OSError) as exc:
        return {
            "status": "failed",
            "summary": str(exc),
            "source_path": str(source),
            "image_path": str(output),
        }

    return {
        "status": "failed",
        "summary": "Avogadro RPC returned, but the requested PNG was not created before timeout.",
        "source_path": str(source),
        "image_path": str(output),
    }
