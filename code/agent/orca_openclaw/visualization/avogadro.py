from __future__ import annotations

import os
import re
import shutil
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional


_DEFAULT_EXECUTABLES = (
    "avogadro2",
    "/home/openclaw/.local/bin/avogadro2",
    "/home/openclaw/Applications/avogadro/Avogadro2.AppImage",
)
AVOGADRO_FLATPAK_APP_ID = "org.openchemistry.Avogadro2"
_FLATPAK_EXPORTS = (
    f"~/.local/share/flatpak/exports/bin/{AVOGADRO_FLATPAK_APP_ID}",
    f"/var/lib/flatpak/exports/bin/{AVOGADRO_FLATPAK_APP_ID}",
)
_X11_SOCKET_DIRS = (Path("/tmp/.X11-unix"), Path("/mnt/wslg/.X11-unix"))
_SUPPORTED_SUFFIXES = {".xyz", ".out", ".log", ".cjson", ".cube", ".cub", ".mol", ".sdf", ".pdb"}


@dataclass(frozen=True)
class AvogadroStatus:
    executable: str
    available: bool
    display_available: bool
    display: str = ""
    wayland_display: str = ""
    xdg_runtime_dir: str = ""
    wslg_detected: bool = False
    version: str = ""
    version_probe_error: str = ""

    def to_dict(self) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "available": self.available,
            "display_available": self.display_available,
            "wslg_detected": self.wslg_detected,
        }
        if self.executable:
            payload["executable"] = self.executable
        if self.version:
            payload["version"] = self.version
        if self.display:
            payload["display"] = self.display
        if self.wayland_display:
            payload["wayland_display"] = self.wayland_display
        if self.xdg_runtime_dir:
            payload["xdg_runtime_dir"] = self.xdg_runtime_dir
        if self.version_probe_error:
            payload["version_probe_error"] = self.version_probe_error
        return payload


def resolve_avogadro_executable(explicit: Optional[str] = None) -> str:
    candidates: list[str] = []
    if explicit:
        candidates.append(str(explicit).strip())
    env_value = str(os.getenv("ORCA_OPENCLAW_AVOGADRO2") or "").strip()
    if env_value:
        candidates.append(env_value)
    candidates.extend(_DEFAULT_EXECUTABLES)
    # Keep native Linux/WSL discovery first. Flatpak is only a fallback for
    # desktop installations that do not export an `avogadro2` binary to PATH.
    candidates.append(AVOGADRO_FLATPAK_APP_ID)
    candidates.extend(_FLATPAK_EXPORTS)

    seen: set[str] = set()
    for item in candidates:
        if not item or item in seen:
            continue
        seen.add(item)
        if "/" not in item:
            resolved = shutil.which(item)
            if resolved:
                return str(Path(resolved).expanduser().resolve())
            continue
        path = Path(item).expanduser()
        if path.is_file() and os.access(path, os.X_OK):
            return str(path.resolve())
    return ""


def _is_flatpak_avogadro(executable: str) -> bool:
    return Path(str(executable or "")).name == AVOGADRO_FLATPAK_APP_ID


def _local_x11_display_number(display: str) -> Optional[str]:
    match = re.fullmatch(r":(\d+)(?:\.\d+)?", str(display or "").strip())
    return match.group(1) if match else None


def _local_x11_display_exists(display: str) -> bool:
    number = _local_x11_display_number(display)
    if number is None:
        return False
    return any((root / f"X{number}").is_socket() for root in _X11_SOCKET_DIRS)


def _flatpak_gui_environment(base: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """Repair a stale local X11 display only for the Flatpak fallback.

    Long-lived user services can retain ``DISPLAY=:0`` after the desktop has
    restarted on another local display. Native/WSL launch behavior remains
    untouched; for Flatpak, switch only when the configured local socket is
    absent and there is exactly one authoritative local X11 socket.
    """

    env = build_gui_environment(base)
    display = str(env.get("DISPLAY") or "").strip()
    if display and _local_x11_display_number(display) is None:
        return env
    if display and _local_x11_display_exists(display):
        return env

    available: set[str] = set()
    for root in _X11_SOCKET_DIRS:
        if not root.is_dir():
            continue
        for candidate in root.glob("X*"):
            number = candidate.name[1:]
            if number.isdigit() and candidate.is_socket():
                available.add(number)
    if len(available) == 1:
        env["DISPLAY"] = f":{next(iter(available))}"
    return env


def _flatpak_command(source_path: Optional[Path] = None) -> list[str]:
    flatpak = shutil.which("flatpak")
    if not flatpak:
        fallback = Path("/usr/bin/flatpak")
        if fallback.is_file() and os.access(fallback, os.X_OK):
            flatpak = str(fallback)
    if not flatpak:
        raise FileNotFoundError("Flatpak launcher was not found.")

    command = [flatpak, "run"]
    if source_path is not None:
        command.append("--file-forwarding")
    command.append(AVOGADRO_FLATPAK_APP_ID)
    if source_path is not None:
        command.extend(("@@", str(source_path), "@@"))
    return command


def _launch_avogadro_process(
    executable: str,
    source_path: Optional[Path] = None,
) -> subprocess.Popen[Any]:
    if _is_flatpak_avogadro(executable):
        command = _flatpak_command(source_path)
        env = _flatpak_gui_environment()
    else:
        command = [executable]
        if source_path is not None:
            command.append(str(source_path))
        env = build_gui_environment()

    return subprocess.Popen(
        command,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
        close_fds=True,
    )


def build_gui_environment(base: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """Return a GUI-capable environment without overriding a working caller env.

    OpenClaw commonly launches inside WSL.  Interactive shells already expose
    DISPLAY/WAYLAND_DISPLAY, but a long-lived Gateway may have been started with
    a reduced environment.  If WSLg is present, fill only missing variables.
    """

    env = dict(base or os.environ)
    wslg_root = Path("/mnt/wslg")
    runtime = wslg_root / "runtime-dir"
    if wslg_root.is_dir():
        env.setdefault("DISPLAY", ":0")
        if runtime.is_dir():
            env.setdefault("XDG_RUNTIME_DIR", str(runtime))
            if (runtime / "wayland-0").exists():
                env.setdefault("WAYLAND_DISPLAY", "wayland-0")
        pulse = wslg_root / "PulseServer"
        if pulse.exists():
            env.setdefault("PULSE_SERVER", f"unix:{pulse}")
    return env


def inspect_avogadro(executable: Optional[str] = None) -> AvogadroStatus:
    """Inspect executable/display readiness without launching a GUI process."""

    exe = resolve_avogadro_executable(executable)
    env = (
        _flatpak_gui_environment()
        if _is_flatpak_avogadro(exe)
        else build_gui_environment()
    )
    display = str(env.get("DISPLAY") or "")
    wayland = str(env.get("WAYLAND_DISPLAY") or "")
    xdg = str(env.get("XDG_RUNTIME_DIR") or "")
    wslg = Path("/mnt/wslg").is_dir()
    configured_version = str(os.getenv("ORCA_OPENCLAW_AVOGADRO_VERSION") or "").strip()

    return AvogadroStatus(
        executable=exe,
        available=bool(exe),
        display_available=bool(display or wayland),
        display=display,
        wayland_display=wayland,
        xdg_runtime_dir=xdg,
        wslg_detected=wslg,
        version=configured_version,
    )


def validate_visualization_source(path: Path) -> tuple[bool, str]:
    if not path.exists() or not path.is_file():
        return False, "The requested visualization source file does not exist."
    suffix = path.suffix.casefold()
    if suffix not in _SUPPORTED_SUFFIXES:
        return False, f"Unsupported Avogadro source extension {suffix or '<none>'}."
    if path.stat().st_size <= 0:
        return False, "The requested visualization source file is empty."
    return True, ""


def open_file_in_avogadro(
    source_path: str | Path,
    *,
    executable: Optional[str] = None,
    startup_wait_seconds: float = 1.0,
) -> Dict[str, Any]:
    path = Path(source_path).expanduser().resolve()
    ok, reason = validate_visualization_source(path)
    if not ok:
        return {"status": "missing_input", "summary": reason, "source_path": str(path)}

    status = inspect_avogadro(executable)
    if not status.available:
        return {
            "status": "blocked",
            "summary": "Avogadro 2 executable was not found. Install it or set ORCA_OPENCLAW_AVOGADRO2.",
            "avogadro": status.to_dict(),
        }
    if not status.display_available:
        return {
            "status": "blocked",
            "summary": "No DISPLAY or WAYLAND_DISPLAY is available for Avogadro 2. WSLg or another GUI display is required for interactive rendering.",
            "avogadro": status.to_dict(),
        }

    try:
        proc = _launch_avogadro_process(status.executable, path)
    except Exception as exc:
        return {
            "status": "failed",
            "summary": f"Failed to launch Avogadro 2: {exc}",
            "source_path": str(path),
            "avogadro": status.to_dict(),
        }

    wait_for = max(0.0, min(float(startup_wait_seconds or 0.0), 3.0))
    if wait_for:
        time.sleep(wait_for)
    return_code = proc.poll()
    if return_code is not None and return_code != 0:
        return {
            "status": "failed",
            "summary": f"Avogadro 2 exited during startup with code {return_code}.",
            "source_path": str(path),
            "pid": proc.pid,
            "return_code": return_code,
            "avogadro": status.to_dict(),
        }

    return {
        "status": "completed",
        "summary": "Opened the requested molecular artifact in Avogadro 2.",
        "source_path": str(path),
        "pid": proc.pid,
        "avogadro": status.to_dict(),
    }
