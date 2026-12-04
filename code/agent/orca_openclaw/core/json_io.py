from __future__ import annotations

import copy
import json
import os
import stat
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Callable, Iterator

try:
    import fcntl  # type: ignore
except ImportError:  # pragma: no cover - Windows fallback
    fcntl = None


def read_json(path: Path) -> Any:
    """Read one complete JSON document.

    Writers in this module publish through ``os.replace`` so readers never see a
    half-written file. Existing legacy-corrupted files still raise
    ``JSONDecodeError`` and should be repaired explicitly instead of guessed at.
    """

    return json.loads(path.read_text(encoding="utf-8"))


@contextmanager
def json_file_lock(path: Path) -> Iterator[None]:
    """Cross-process lock associated with one JSON path.

    A sidecar lock is used because the target itself is atomically replaced.
    Locking the target inode would therefore not protect later writers.
    """

    path.parent.mkdir(parents=True, exist_ok=True)
    lock_path = path.with_name(f".{path.name}.lock")
    with lock_path.open("a+") as handle:
        if fcntl is not None:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)


def _write_json_atomic(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o664
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent)
    )
    tmp_path = Path(tmp_name)
    try:
        os.chmod(tmp_path, mode)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, path)
        try:
            dir_fd = os.open(path.parent, os.O_RDONLY)
        except OSError:
            dir_fd = None
        if dir_fd is not None:
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


def write_json(path: Path, data: Any) -> None:
    """Atomically replace a JSON document while holding its sidecar lock."""

    with json_file_lock(path):
        _write_json_atomic(path, data)


def update_json(
    path: Path,
    updater: Callable[[Any], Any],
    *,
    default: Any = None,
) -> Any:
    """Lock, read, modify, and atomically replace one JSON document.

    This is the required primitive for shared read-modify-write state such as
    ``run_manifest.json``. Atomic writes alone prevent malformed JSON, but they
    do not prevent two processes from overwriting each other's logical update.
    """

    with json_file_lock(path):
        if path.exists():
            current = read_json(path)
        else:
            current = copy.deepcopy(default)
        updated = updater(current)
        if updated is None:
            updated = current
        _write_json_atomic(path, updated)
        return updated
