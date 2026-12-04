from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.json_io import write_json


_LEASE_INTERVAL_SECONDS = 2.0
_CHILD_START_STABILIZE_SECONDS = 0.2
_CHILD_RESULT_GRACE_SECONDS = 1.0


def _utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _write_lease(path: Path, **updates: Any) -> None:
    payload: dict[str, Any] = {}
    if path.exists():
        try:
            current = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(current, dict):
                payload.update(current)
        except Exception:
            pass
    payload.update(updates)
    payload["updated_at"] = time.time()
    payload["updated_at_utc"] = _utc_now()
    write_json(path, payload)


def _terminate_child(child: Optional[subprocess.Popen[Any]], sig: int) -> None:
    if child is None or child.poll() is not None:
        return
    try:
        child.send_signal(sig)
    except Exception:
        pass


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Supervise one recoverable ORCA background worker.")
    parser.add_argument("--worker-module", required=True)
    parser.add_argument("--input-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--debug-dir", required=True)
    parser.add_argument("--lease-file", required=True)
    parser.add_argument("--worker-instance-id", required=True)
    args = parser.parse_args(argv)

    lease_file = Path(args.lease_file)
    output_file = Path(args.output_file)
    lease_file.parent.mkdir(parents=True, exist_ok=True)

    worker_cmd = [
        sys.executable,
        "-m",
        str(args.worker_module),
        "--input-file",
        str(args.input_file),
        "--output-file",
        str(args.output_file),
        "--debug-dir",
        str(args.debug_dir),
    ]
    env = dict(os.environ)
    env["ORCA_BACKGROUND_WORKER_INSTANCE_ID"] = str(args.worker_instance_id)
    env["ORCA_BACKGROUND_SUPERVISOR_PID"] = str(os.getpid())

    child: Optional[subprocess.Popen[Any]] = None

    def _handle_signal(signum: int, _frame: Any) -> None:
        _write_lease(
            lease_file,
            status="terminating",
            signal=signum,
            supervisor_pid=os.getpid(),
            child_pid=child.pid if child is not None else None,
        )
        _terminate_child(child, signum)

    signal.signal(signal.SIGTERM, _handle_signal)
    signal.signal(signal.SIGINT, _handle_signal)

    _write_lease(
        lease_file,
        status="starting",
        worker_instance_id=str(args.worker_instance_id),
        worker_module=str(args.worker_module),
        supervisor_pid=os.getpid(),
        child_pid=None,
        started_at=time.time(),
        started_at_utc=_utc_now(),
        output_file=str(output_file),
        worker_command=worker_cmd,
    )

    try:
        child = subprocess.Popen(
            worker_cmd,
            cwd=None,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=None,
            stderr=None,
            close_fds=True,
        )
    except Exception as exc:
        _write_lease(
            lease_file,
            status="spawn_failed",
            error_type=type(exc).__name__,
            error=str(exc),
            finished_at=time.time(),
        )
        return 126

    # Catch import/argument failures before advertising a healthy supervisor.
    # A recovered monitor is not considered attached merely because Popen()
    # returned a PID.
    stabilize_deadline = time.monotonic() + _CHILD_START_STABILIZE_SECONDS
    while child.poll() is None and time.monotonic() < stabilize_deadline:
        time.sleep(0.02)
    if child.poll() is not None:
        deadline = time.monotonic() + _CHILD_RESULT_GRACE_SECONDS
        while not output_file.exists() and time.monotonic() < deadline:
            time.sleep(0.05)
        result_exists = output_file.exists()
        _write_lease(
            lease_file,
            status="completed" if result_exists else "child_exited_without_result",
            child_pid=child.pid,
            child_alive=False,
            child_return_code=child.returncode,
            result_exists=result_exists,
            finished_at=time.time(),
            finished_at_utc=_utc_now(),
        )
        return 0 if result_exists else int(child.returncode or 1)

    _write_lease(
        lease_file,
        status="running",
        child_pid=child.pid,
        child_started_at=time.time(),
        child_alive=True,
    )

    while True:
        return_code = child.poll()
        if return_code is not None:
            break
        _write_lease(
            lease_file,
            status="running",
            supervisor_pid=os.getpid(),
            child_pid=child.pid,
            child_alive=True,
        )
        time.sleep(_LEASE_INTERVAL_SECONDS)

    deadline = time.monotonic() + _CHILD_RESULT_GRACE_SECONDS
    while not output_file.exists() and time.monotonic() < deadline:
        time.sleep(0.05)

    result_exists = output_file.exists()
    _write_lease(
        lease_file,
        status="completed" if result_exists else "child_exited_without_result",
        child_alive=False,
        child_return_code=return_code,
        result_exists=result_exists,
        finished_at=time.time(),
        finished_at_utc=_utc_now(),
    )
    if result_exists:
        return 0
    return int(return_code or 1)


if __name__ == "__main__":
    raise SystemExit(main())
