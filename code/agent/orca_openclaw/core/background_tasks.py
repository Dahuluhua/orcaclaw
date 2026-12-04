from __future__ import annotations

import hashlib
import json
import os
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Optional

from orca_openclaw.core.json_io import json_file_lock, read_json, write_json
from orca_openclaw.core.paths import outputs_root, project_root
from orca_openclaw.core.run_store import artifact_root, require_existing_run, safe_slug

BACKGROUND_TASK_ACTIVE_STATES = frozenset({"running", "recovering"})
BACKGROUND_TASK_TERMINAL_STATES = frozenset({"completed", "failed", "cancelled"})
BACKGROUND_TASK_KNOWN_STATES = frozenset({"missing", *BACKGROUND_TASK_ACTIVE_STATES, *BACKGROUND_TASK_TERMINAL_STATES})

# Backward-compatible private alias used by older internal code.  New code
# should call the helpers below so every background kind shares one lifecycle
# vocabulary.
_TERMINAL = BACKGROUND_TASK_TERMINAL_STATES


def normalize_task_state(value: Any) -> str:
    return str(value or "missing").strip().casefold() or "missing"


def task_state_is_active(value: Any) -> bool:
    return normalize_task_state(value) in BACKGROUND_TASK_ACTIVE_STATES


def task_state_is_terminal(value: Any) -> bool:
    return normalize_task_state(value) in BACKGROUND_TASK_TERMINAL_STATES


def task_state_is_known(value: Any) -> bool:
    return normalize_task_state(value) in BACKGROUND_TASK_KNOWN_STATES
_MAX_RECOVERY_ATTEMPTS = 5
_LEASE_STARTUP_GRACE_SECONDS = 30.0
_LEASE_STALE_SECONDS = 90.0
_RECOVERY_STOP_GRACE_SECONDS = 5.0
_RECOVERY_FAILURE_LEASE_STATES = {"spawn_failed", "child_exited_without_result"}
_SUPERVISOR_MODULE = "orca_openclaw.core.background_worker_supervisor_once"


def _slug(value: str, default: str = "task") -> str:
    return safe_slug(str(value or default), default=default)[:64]


def _required_run_id(run_id: Optional[str]) -> str:
    rid = str(run_id or "").strip()
    if not rid:
        raise ValueError("run_id is required for every background task. Call create_orca_run first.")
    require_existing_run(rid)
    return rid


def task_id_for(kind: str, task_key: str) -> str:
    digest = hashlib.sha1(f"{kind}\0{task_key}".encode("utf-8", errors="replace")).hexdigest()[:16]
    return f"bg_{_slug(kind, 'task')}_{digest}"


def tasks_root(run_id: str, *, create: bool = False) -> Path:
    rid = _required_run_id(run_id)
    root = artifact_root(rid, create=create) / "background_tasks"
    if create:
        root.mkdir(parents=True, exist_ok=True)
    return root


def task_dir(run_id: str, task_id: str, *, create: bool = False) -> Path:
    path = tasks_root(run_id, create=create) / _slug(task_id, "task")
    if create:
        path.mkdir(parents=True, exist_ok=True)
    return path


def _state_path(run_id: str, task_id: str, *, create: bool = False) -> Path:
    return task_dir(run_id, task_id, create=create) / "state.json"


def read_state(run_id: str, task_id: str) -> dict[str, Any]:
    path = _state_path(run_id, task_id, create=False)
    if not path.exists():
        return {"task_id": task_id, "run_id": run_id, "state": "missing"}
    data = read_json(path)
    if not isinstance(data, dict):
        return {"task_id": task_id, "run_id": run_id, "state": "missing"}
    data.setdefault("task_id", task_id)
    data.setdefault("run_id", run_id)
    data.setdefault("state", "missing")
    return data


def write_state(run_id: str, task_id: str, **updates: Any) -> dict[str, Any]:
    cur = read_state(run_id, task_id)
    cur.update(updates)
    cur.setdefault("task_id", task_id)
    cur.setdefault("run_id", run_id)
    cur["updated_at"] = time.time()
    write_json(_state_path(run_id, task_id, create=True), cur)
    return cur


def append_event(run_id: str, task_id: str, event: dict[str, Any]) -> None:
    path = task_dir(run_id, task_id, create=True) / "events.jsonl"
    payload = dict(event)
    payload.setdefault("timestamp", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    payload.setdefault("task_id", task_id)
    payload.setdefault("run_id", run_id)
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False, default=str) + "\n")


def _utc_now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def completion_event_path(run_id: str, task_id: str, *, create: bool = False) -> Path:
    return task_dir(run_id, task_id, create=create) / "completion_event.json"


def delivery_state_path(run_id: str, task_id: str, *, create: bool = False) -> Path:
    return task_dir(run_id, task_id, create=create) / "delivery_state.json"


def binding_path(run_id: str, task_id: str, *, create: bool = False) -> Path:
    return task_dir(run_id, task_id, create=create) / "openclaw_binding.json"


def recovery_notice_path(run_id: str, task_id: str, *, create: bool = False) -> Path:
    return task_dir(run_id, task_id, create=create) / "recovery_notice.json"


def read_recovery_notice(run_id: str, task_id: str) -> dict[str, Any]:
    path = recovery_notice_path(run_id, task_id, create=False)
    if not path.exists():
        return {}
    data = read_json(path)
    return data if isinstance(data, dict) else {}


def write_recovery_notice(run_id: str, task_id: str, **updates: Any) -> dict[str, Any]:
    current = read_recovery_notice(run_id, task_id)
    current.update(updates)
    current.setdefault("task_id", task_id)
    current.setdefault("run_id", run_id)
    current.setdefault("notification_id", f"recovery-{uuid.uuid4().hex[:12]}")
    current["updated_at"] = _utc_now()
    write_json(recovery_notice_path(run_id, task_id, create=True), current)
    return current


def _completion_event_payload(
    run_id: str,
    task_id: str,
    state: Optional[dict[str, Any]] = None,
    result_payload: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    state = dict(state or read_state(run_id, task_id))
    result_payload = result_payload if isinstance(result_payload, dict) else None
    output_file = str(state.get("output_file") or task_dir(run_id, task_id, create=False) / "result.json")
    status = str(state.get("state") or "missing")
    payload_status = result_payload.get("status") if result_payload else state.get("result_status")
    payload = result_payload.get("payload") if result_payload and isinstance(result_payload.get("payload"), dict) else {}
    summary = ""
    if isinstance(payload, dict):
        summary = str(payload.get("summary") or payload.get("message") or "")
    if not summary:
        summary = str(result_payload.get("summary") or state.get("error") or "") if result_payload else str(state.get("error") or "")
    event = {
        "event": "background_task.terminal",
        "task_id": task_id,
        "kind": state.get("kind"),
        "run_id": run_id,
        "state": status,
        "status": payload_status or status,
        "summary": summary,
        "result_file": output_file,
        "state_file": str(_state_path(run_id, task_id, create=False)),
        "stdout_file": state.get("stdout_file"),
        "stderr_file": state.get("stderr_file"),
        "finished_at": state.get("finished_at") or time.time(),
        "created_at": _utc_now(),
    }
    return event


def write_completion_event(
    run_id: str,
    task_id: str,
    state: Optional[dict[str, Any]] = None,
    result_payload: Optional[dict[str, Any]] = None,
) -> dict[str, Any]:
    event = _completion_event_payload(
        run_id,
        task_id,
        state=state,
        result_payload=result_payload,
    )
    write_json(completion_event_path(run_id, task_id, create=True), event)
    return event


def read_completion_event(
    run_id: str,
    task_id: str,
    *,
    state: Optional[dict[str, Any]] = None,
    result_payload: Optional[dict[str, Any]] = None,
    task_path: Optional[Path] = None,
) -> dict[str, Any]:
    path = (
        Path(task_path) / "completion_event.json"
        if task_path is not None
        else completion_event_path(run_id, task_id, create=False)
    )
    if path.exists():
        data = read_json(path)
        if isinstance(data, dict):
            return data
    state = dict(state or read_state(run_id, task_id))
    if state.get("state") in _TERMINAL:
        if result_payload is None:
            try:
                fallback_dir = (
                    Path(task_path)
                    if task_path is not None
                    else task_dir(run_id, task_id, create=False)
                )
                output_file = Path(str(state.get("output_file") or fallback_dir / "result.json"))
                if output_file.exists():
                    loaded = json.loads(output_file.read_text(encoding="utf-8"))
                    result_payload = loaded if isinstance(loaded, dict) else None
            except Exception:
                result_payload = None
        # Scanning and inspection are read paths. Older tasks may predate the
        # durable completion event, but reconstructing it must not turn every
        # tree scan into a locked/fsynced write across the outputs directory.
        return _completion_event_payload(
            run_id,
            task_id,
            state=state,
            result_payload=result_payload if isinstance(result_payload, dict) else None,
        )
    return {"event": "background_task.not_terminal", "task_id": task_id, "run_id": run_id, "state": state.get("state")}


def write_binding(run_id: str, task_id: str, binding: dict[str, Any]) -> dict[str, Any]:
    payload = dict(binding or {})
    payload.setdefault("task_id", task_id)
    payload.setdefault("run_id", run_id)
    payload.setdefault("bound_at", _utc_now())
    write_json(binding_path(run_id, task_id, create=True), payload)
    append_event(
        run_id,
        task_id,
        {"event": "openclaw_binding_written", "sessionKey": bool(payload.get("sessionKey")), "toolName": payload.get("toolName")},
    )
    return payload


def read_binding(run_id: str, task_id: str) -> dict[str, Any]:
    path = binding_path(run_id, task_id, create=False)
    if not path.exists():
        return {}
    data = read_json(path)
    return data if isinstance(data, dict) else {}


def read_delivery_state(run_id: str, task_id: str) -> dict[str, Any]:
    path = delivery_state_path(run_id, task_id, create=False)
    if not path.exists():
        return {}
    data = read_json(path)
    return data if isinstance(data, dict) else {}


def write_delivery_state(run_id: str, task_id: str, **updates: Any) -> dict[str, Any]:
    cur = read_delivery_state(run_id, task_id)
    cur.update(updates)
    cur.setdefault("task_id", task_id)
    cur.setdefault("run_id", run_id)
    cur["updated_at"] = _utc_now()
    write_json(delivery_state_path(run_id, task_id, create=True), cur)
    return cur




def iter_all_tasks(root: Optional[Path] = None):
    """Yield every durable run-owned background task, bound or unbound."""

    base = root or outputs_root()
    valid_runs: dict[str, bool] = {}
    for spath in base.glob("runs/*/artifacts/background_tasks/*/state.json"):
        tdir = spath.parent
        run_id = tdir.parents[2].name
        if run_id not in valid_runs:
            try:
                require_existing_run(run_id)
                valid_runs[run_id] = True
            except Exception:
                valid_runs[run_id] = False
        if not valid_runs[run_id]:
            continue
        yield run_id, tdir.name, spath


def iter_bound_tasks(root: Optional[Path] = None):
    """Yield only run-owned tasks. Legacy global background folders are ignored."""
    base = root or outputs_root()
    valid_runs: dict[str, bool] = {}
    for bpath in base.glob("runs/*/artifacts/background_tasks/*/openclaw_binding.json"):
        tdir = bpath.parent
        run_id = tdir.parents[2].name
        if run_id not in valid_runs:
            try:
                require_existing_run(run_id)
                valid_runs[run_id] = True
            except Exception:
                valid_runs[run_id] = False
        if not valid_runs[run_id]:
            continue
        yield run_id, tdir.name, bpath


def list_session_tasks(
    run_id: str,
    session_key_hash: str,
    *,
    include_task_ids: Optional[list[str] | set[str] | tuple[str, ...]] = None,
    refresh: bool = True,
) -> list[dict[str, Any]]:
    """Return compact background-task lifecycle rows for one session/run.

    This is a read-oriented bridge for Session monitoring: missing tasks are
    ignored and no directory is
    created.  ``include_task_ids`` lets a caller follow a just-started task
    during the short interval before the OpenClaw after-tool hook writes its
    session binding. ``refresh=False`` is reserved for destructive teardown: it
    reads durable state without starting or recovering a worker that is about
    to be cancelled and deleted.
    """

    rid = _required_run_id(run_id)
    expected = {str(item).strip() for item in (include_task_ids or []) if str(item).strip()}
    session_hash = str(session_key_hash or "").strip()
    root = tasks_root(rid, create=False)
    if not root.exists():
        return []

    rows: list[dict[str, Any]] = []
    for directory in sorted(root.iterdir(), key=lambda item: item.name):
        if not directory.is_dir():
            continue
        task_id = directory.name
        binding = read_binding(rid, task_id)
        bound_key = str(binding.get("sessionKey") or "")
        bound_hash = (
            hashlib.sha256(bound_key.encode("utf-8", errors="replace")).hexdigest()[:16]
            if bound_key
            else ""
        )
        if task_id not in expected and (not session_hash or bound_hash != session_hash):
            continue

        state = inspect(rid, task_id) if refresh else read_state(rid, task_id)
        if state.get("state") == "missing":
            continue
        delivery = read_delivery_state(rid, task_id)
        debug = delivery.get("delivery_debug") if isinstance(delivery.get("delivery_debug"), dict) else {}
        wake_agent_run_id = str(
            delivery.get("wake_agent_run_id")
            or debug.get("runId")
            or debug.get("run_id")
            or ""
        ).strip()
        wake_message_seq = delivery.get("wake_message_seq")
        if wake_message_seq is None:
            wake_message_seq = debug.get("messageSeq")
        rows.append(
            {
                "task_id": task_id,
                "kind": str(state.get("kind") or binding.get("kind") or "background_task"),
                "state": str(state.get("state") or "missing"),
                "delivery_enqueued": bool(
                    delivery.get("gateway_sessions_send_enqueued")
                    or delivery.get("delivered")
                    or delivery.get("delivery_suppressed")
                ),
                "delivery_error": delivery.get("delivery_error"),
                "wake_agent_run_id": wake_agent_run_id or None,
                "wake_message_seq": wake_message_seq,
                "model_turn_confirmed": bool(delivery.get("model_turn_confirmed")),
            }
        )
    return rows

def _pid_alive(pid: Any) -> bool:
    try:
        p = int(pid)
    except Exception:
        return False
    if p <= 0:
        return False
    try:
        os.kill(p, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False


def _owned_worker_process(state: dict[str, Any]) -> bool:
    """Return true only when ``pid`` still belongs to this supervisor instance."""

    pid = state.get("pid")
    if not _pid_alive(pid):
        return False
    try:
        p = int(pid)
        stat_path = Path(f"/proc/{p}/stat")
        if stat_path.exists():
            fields = stat_path.read_text(encoding="utf-8", errors="replace").split()
            if len(fields) >= 3 and fields[2] == "Z":
                return False
        instance_id = str(state.get("worker_instance_id") or "").strip()
        cmdline_path = Path(f"/proc/{p}/cmdline")
        if instance_id and cmdline_path.exists():
            cmdline = cmdline_path.read_bytes().replace(b"\x00", b" ").decode("utf-8", errors="replace")
            if instance_id not in cmdline:
                return False
    except Exception:
        # On non-Linux systems or restricted /proc mounts, kill(0) remains the
        # best available ownership signal.
        pass
    return True


def _lease_is_fresh(state: dict[str, Any]) -> bool:
    """Validate the supervisor lease independently from Agent heartbeat."""

    now = time.time()
    started_at = float(
        state.get("recovery_attempt_started_at")
        or state.get("recovered_at")
        or state.get("started_at")
        or now
    )
    lease_path = Path(str(state.get("lease_file") or "")) if state.get("lease_file") else None
    if lease_path is None or not lease_path.exists():
        return now - started_at <= _LEASE_STARTUP_GRACE_SECONDS
    try:
        lease = read_json(lease_path)
        if not isinstance(lease, dict):
            return False
        expected = str(state.get("worker_instance_id") or "").strip()
        observed = str(lease.get("worker_instance_id") or "").strip()
        if expected and observed and expected != observed:
            return False
        updated_at = float(lease.get("updated_at") or lease_path.stat().st_mtime)
        return now - updated_at <= _LEASE_STALE_SECONDS
    except Exception:
        return False


def _worker_process_alive(state: dict[str, Any]) -> bool:
    return _owned_worker_process(state) and _lease_is_fresh(state)


def _signal_owned_worker(state: dict[str, Any], sig: int = signal.SIGKILL) -> bool:
    """Signal only the supervisor process group owned by this task.

    Recovery scans must stay fast.  They never wait for process shutdown; a
    later scan observes the new process state and advances the durable state
    machine.
    """

    if not _owned_worker_process(state):
        return False
    pid = int(state.get("pid") or 0)
    if pid <= 0:
        return False
    try:
        os.killpg(pid, sig)
        return True
    except Exception:
        return False


def _tail(path: Path, limit: int = 4000) -> str:
    try:
        if not path.exists():
            return ""
        return path.read_bytes()[-limit:].decode("utf-8", errors="replace")
    except Exception:
        return ""


def _result_status(result_file: Path) -> tuple[str, dict[str, Any]]:
    if not result_file.exists():
        return "missing", {}
    try:
        data = json.loads(result_file.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            return "failed", {"status": "failed", "error_type": "InvalidResult", "error": "Worker result is not a JSON object."}
        return ("completed" if data.get("status") == "completed" else "failed"), data
    except Exception as exc:
        return "failed", {"status": "failed", "error_type": type(exc).__name__, "error": str(exc)}


def _apply_result_state(
    rid: str,
    task_id: str,
    state: dict[str, Any],
    output_file: Path,
) -> Optional[dict[str, Any]]:
    """Materialize a finished worker result without doing task-specific work."""

    result_state, result_payload = _result_status(output_file)
    if result_state not in {"completed", "failed"}:
        return None
    if state.get("state") != result_state:
        state = write_state(
            rid,
            task_id,
            state=result_state,
            finished_at=state.get("finished_at") or time.time(),
            result_status=result_payload.get("status"),
            error_type=result_payload.get("error_type"),
            error=result_payload.get("error"),
            recovery_phase=None,
            recovery_attempt_started_at=None,
        )
        append_event(rid, task_id, {"event": "background_task_finished", "state": result_state})
    try:
        write_completion_event(rid, task_id, state=state, result_payload=result_payload)
    except Exception as exc:
        append_event(
            rid,
            task_id,
            {"event": "completion_event_write_warning", "error_type": type(exc).__name__, "error": str(exc)},
        )
    return {**state, "result": result_payload}


def _worker_runtime_paths(
    rid: str,
    task_id: str,
    state: Optional[dict[str, Any]] = None,
) -> dict[str, Path]:
    directory = task_dir(rid, task_id, create=True)
    state = state or {}
    return {
        "directory": directory,
        "input_file": Path(str(state.get("input_file") or directory / "input.json")),
        "output_file": Path(str(state.get("output_file") or directory / "result.json")),
        "stdout_file": Path(str(state.get("stdout_file") or directory / "stdout.log")),
        "stderr_file": Path(str(state.get("stderr_file") or directory / "stderr.log")),
        "lease_file": Path(str(state.get("lease_file") or directory / "worker_lease.json")),
    }


def _spawn_supervised_worker(
    *,
    rid: str,
    task_id: str,
    worker_module: str,
    python_executable: Optional[str],
    state: Optional[dict[str, Any]] = None,
) -> tuple[subprocess.Popen[Any], list[str], list[str], str, dict[str, Path]]:
    paths = _worker_runtime_paths(rid, task_id, state)
    py = python_executable or sys.executable
    instance_id = uuid.uuid4().hex
    worker_cmd = [
        py,
        "-m",
        worker_module,
        "--input-file",
        str(paths["input_file"]),
        "--output-file",
        str(paths["output_file"]),
        "--debug-dir",
        str(paths["directory"]),
    ]
    command = [
        py,
        "-m",
        _SUPERVISOR_MODULE,
        "--worker-module",
        worker_module,
        "--input-file",
        str(paths["input_file"]),
        "--output-file",
        str(paths["output_file"]),
        "--debug-dir",
        str(paths["directory"]),
        "--lease-file",
        str(paths["lease_file"]),
        "--worker-instance-id",
        instance_id,
    ]
    env = dict(os.environ)
    root = str(project_root())
    env["PYTHONPATH"] = root if not env.get("PYTHONPATH") else root + os.pathsep + env["PYTHONPATH"]
    env["ORCA_OPENCLAW_MCP_DEBUG_LOG"] = str(paths["directory"] / "mcp_debug.jsonl")
    env["ORCA_OPENCLAW_PAPERQA_DEBUG_DIR"] = str(paths["directory"])
    with paths["stdout_file"].open("ab") as out_fp, paths["stderr_file"].open("ab") as err_fp:
        proc = subprocess.Popen(
            command,
            cwd=str(project_root()),
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=out_fp,
            stderr=err_fp,
            start_new_session=True,
            close_fds=True,
        )
    return proc, command, worker_cmd, instance_id, paths


def _read_matching_lease(paths: dict[str, Path], instance_id: str) -> dict[str, Any]:
    path = paths["lease_file"]
    if not path.exists():
        return {}
    try:
        lease = read_json(path)
    except Exception:
        return {}
    if not isinstance(lease, dict):
        return {}
    if str(lease.get("worker_instance_id") or "") != str(instance_id or ""):
        return {}
    return lease


def _read_input_payload(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    data = read_json(path)
    return data if isinstance(data, dict) else {}


def _background_status_snapshot(state: dict[str, Any], input_payload: dict[str, Any]) -> dict[str, Any]:
    worker_module = str(state.get("worker_module") or "")
    snapshot: dict[str, Any] = {
        "background_status": str(state.get("state") or "running"),
        "worker_module": worker_module,
    }
    if worker_module == "orca_openclaw.remote.remote_submission_monitor_worker_once":
        run_id = str(input_payload.get("run_id") or state.get("run_id") or "")
        submission_id = str(input_payload.get("submission_id") or "")
        if run_id and submission_id:
            try:
                from orca_openclaw.remote.submission_store import read_submission_state

                remote = read_submission_state(run_id, submission_id)
                remote_state = str(remote.get("submission_state") or "missing")
                snapshot.update(
                    {
                        "submission_id": submission_id,
                        "remote_status": remote_state,
                        "remote_scheduler_status": str(remote.get("scheduler_state") or ""),
                        "remote_terminal": remote_state in _TERMINAL,
                    }
                )
            except Exception as exc:
                snapshot.update(
                    {
                        "submission_id": submission_id,
                        "remote_status": "unknown",
                        "remote_status_error": f"{type(exc).__name__}: {exc}",
                        "remote_terminal": False,
                    }
                )
    return snapshot


def _recovery_failure_notice(
    rid: str,
    task_id: str,
    state: dict[str, Any],
    paths: dict[str, Path],
    snapshot: dict[str, Any],
    *,
    error_type: str,
    error: str,
) -> dict[str, Any]:
    attempts = int(state.get("recovery_attempts") or 0)
    errors = state.get("recovery_errors") if isinstance(state.get("recovery_errors"), list) else []
    failed = write_state(
        rid,
        task_id,
        state="failed",
        finished_at=time.time(),
        error_type="WorkerRecoveryFailed",
        error=f"{error_type}: {error}",
        recovery_errors=errors,
        recovery_phase=None,
        recovery_attempt_started_at=None,
        stdout_tail=_tail(paths["stdout_file"]),
        stderr_tail=_tail(paths["stderr_file"]),
    )
    write_recovery_notice(
        rid,
        task_id,
        **{
            **snapshot,
            # A later recovery failure is a new notification even if an
            # earlier successful recovery notice was already delivered.
            "notification_id": f"recovery-{uuid.uuid4().hex[:12]}",
            "status": "failed",
            "background_status": "failed",
            "recovered": False,
            "recovery_attempts": attempts,
            "summary": f"Background worker recovery failed after {attempts} attempt(s): {error_type}: {error}",
            "error_type": error_type,
            "error": error,
        },
    )
    append_event(
        rid,
        task_id,
        {
            "event": "background_worker_recovery_failed",
            "attempts": attempts,
            "error_type": error_type,
            "error": error,
        },
    )
    return failed


def _record_recovery_attempt_failure(
    rid: str,
    task_id: str,
    state: dict[str, Any],
    paths: dict[str, Path],
    snapshot: dict[str, Any],
    *,
    error_type: str,
    error: str,
) -> dict[str, Any]:
    errors = list(state.get("recovery_errors") or [])
    errors.append({"error_type": error_type, "error": error})
    attempts = int(state.get("recovery_attempts") or 0)
    updated = write_state(
        rid,
        task_id,
        state="recovering",
        pid=None,
        worker_instance_id=None,
        recovery_phase="retry_pending",
        recovery_attempt_started_at=None,
        recovery_last_error_type=error_type,
        recovery_last_error=error,
        recovery_errors=errors,
    )
    append_event(
        rid,
        task_id,
        {
            "event": "background_worker_recovery_attempt_failed",
            "attempt": attempts,
            "error_type": error_type,
            "error": error,
        },
    )
    if attempts >= _MAX_RECOVERY_ATTEMPTS:
        return _recovery_failure_notice(
            rid,
            task_id,
            updated,
            paths,
            snapshot,
            error_type=error_type,
            error=error,
        )
    return updated


def _mark_recovery_attached(
    rid: str,
    task_id: str,
    state: dict[str, Any],
    snapshot: dict[str, Any],
) -> dict[str, Any]:
    successful_attempt = int(state.get("recovery_attempts") or 0)
    recovered = write_state(
        rid,
        task_id,
        state="running",
        recovery_phase=None,
        recovery_attempt_started_at=None,
        # The limit applies to consecutive startup failures, not to the number
        # of successful recoveries over a long-running remote calculation.
        recovery_attempts=0,
        recovery_errors=[],
        recovery_count=int(state.get("recovery_count") or 0) + 1,
        recovered_at=time.time(),
        finished_at=None,
        error_type=None,
        error=None,
        recovery_last_error_type=None,
        recovery_last_error=None,
    )
    append_event(
        rid,
        task_id,
        {
            "event": "background_worker_recovered",
            "attempt": successful_attempt,
            "pid": recovered.get("pid"),
            **snapshot,
        },
    )
    # Result materialization always wins over the non-terminal notice.  This
    # function is reached only after the supervisor has published a live lease,
    # so the callback itself does not perform task-specific or remote work.
    if not bool(recovered.get("recovery_notice_created")) and not bool(snapshot.get("remote_terminal")):
        remote_text = f" Remote status: {snapshot.get('remote_status')}." if snapshot.get("remote_status") else ""
        notice = write_recovery_notice(
            rid,
            task_id,
            **{
                **snapshot,
                "status": "recovered",
                "recovered": True,
                "recovery_attempts": successful_attempt,
                "background_status": "running",
                "summary": f"Background worker was lost and has been recovered.{remote_text}",
            },
        )
        recovered = write_state(
            rid,
            task_id,
            recovery_notice_created=True,
            recovery_notification_id=notice.get("notification_id"),
        )
    return recovered


def _start_recovery_attempt(
    rid: str,
    task_id: str,
    state: dict[str, Any],
    paths: dict[str, Path],
    snapshot: dict[str, Any],
) -> dict[str, Any]:
    attempts = int(state.get("recovery_attempts") or 0)
    worker_module = str(state.get("worker_module") or "").strip()
    if not worker_module or not paths["input_file"].exists():
        error = "Worker recovery prerequisites are missing."
        unavailable = write_state(
            rid,
            task_id,
            state="recovering",
            recovery_attempts=max(attempts, _MAX_RECOVERY_ATTEMPTS),
            recovery_errors=[*(state.get("recovery_errors") or []), {"error_type": "WorkerRecoveryUnavailable", "error": error}],
        )
        return _recovery_failure_notice(
            rid,
            task_id,
            unavailable,
            paths,
            snapshot,
            error_type="WorkerRecoveryUnavailable",
            error=error,
        )
    if attempts >= _MAX_RECOVERY_ATTEMPTS:
        return _recovery_failure_notice(
            rid,
            task_id,
            state,
            paths,
            snapshot,
            error_type=str(state.get("recovery_last_error_type") or "WorkerRecoveryUnavailable"),
            error=str(state.get("recovery_last_error") or "Recovery attempt limit reached."),
        )

    attempt = attempts + 1
    try:
        proc, command, worker_cmd, instance_id, paths = _spawn_supervised_worker(
            rid=rid,
            task_id=task_id,
            worker_module=worker_module,
            python_executable=str(state.get("python_executable") or "") or None,
            state=state,
        )
    except Exception as exc:
        failed_attempt = write_state(
            rid,
            task_id,
            state="recovering",
            recovery_attempts=attempt,
        )
        return _record_recovery_attempt_failure(
            rid,
            task_id,
            failed_attempt,
            paths,
            snapshot,
            error_type=type(exc).__name__,
            error=str(exc),
        )

    started = write_state(
        rid,
        task_id,
        state="recovering",
        pid=int(proc.pid),
        worker_instance_id=instance_id,
        lease_file=str(paths["lease_file"]),
        command=command,
        worker_command=worker_cmd,
        recovery_attempts=attempt,
        recovery_phase="starting",
        recovery_attempt_started_at=time.time(),
        recovery_previous_pid=state.get("pid"),
        finished_at=None,
        error_type=None,
        error=None,
    )
    append_event(
        rid,
        task_id,
        {
            "event": "background_worker_recovery_started",
            "attempt": attempt,
            "previous_pid": state.get("pid"),
            "pid": int(proc.pid),
            "worker_instance_id": instance_id,
        },
    )
    return started


def _recover_worker(rid: str, task_id: str, state: dict[str, Any]) -> dict[str, Any]:
    """Advance one lightweight step of the durable recovery state machine.

    No startup polling, remote inspection, download, parsing, or task-specific
    work occurs here.  A scan either observes state, sends one signal, or starts
    one supervisor and returns immediately.  The supervisor/worker owns every
    potentially slow operation.
    """

    paths = _worker_runtime_paths(rid, task_id, state)
    recovery_guard = paths["directory"] / "recovery_guard.json"
    with json_file_lock(recovery_guard):
        latest = read_state(rid, task_id)
        paths = _worker_runtime_paths(rid, task_id, latest)
        finished = _apply_result_state(rid, task_id, latest, paths["output_file"])
        if finished is not None:
            return finished
        if latest.get("state") in _TERMINAL:
            return latest

        input_payload = _read_input_payload(paths["input_file"])
        snapshot = _background_status_snapshot(latest, input_payload)
        now = time.time()
        phase = str(latest.get("recovery_phase") or "")

        if str(latest.get("state") or "") == "recovering":
            if phase == "awaiting_stale_stop":
                if _owned_worker_process(latest):
                    started = float(latest.get("recovery_stop_requested_at") or now)
                    if now - started >= _RECOVERY_STOP_GRACE_SECONDS:
                        _signal_owned_worker(latest, signal.SIGKILL)
                    return latest
                return _start_recovery_attempt(rid, task_id, latest, paths, snapshot)

            if phase == "starting":
                instance_id = str(latest.get("worker_instance_id") or "")
                lease = _read_matching_lease(paths, instance_id)
                lease_status = str(lease.get("status") or "")
                if lease_status == "running" and bool(lease.get("child_alive")) and _owned_worker_process(latest):
                    # Re-check result precedence at the exact recovery boundary.
                    # A very short task may finish between the scan's initial
                    # result check and publication of the healthy lease.
                    finished = _apply_result_state(rid, task_id, latest, paths["output_file"])
                    if finished is not None:
                        return finished
                    return _mark_recovery_attached(rid, task_id, latest, snapshot)
                if lease_status in _RECOVERY_FAILURE_LEASE_STATES:
                    return _record_recovery_attempt_failure(
                        rid,
                        task_id,
                        latest,
                        paths,
                        snapshot,
                        error_type="WorkerStartupFailed",
                        error=str(lease.get("error") or lease_status),
                    )
                attempt_started = float(latest.get("recovery_attempt_started_at") or now)
                if _owned_worker_process(latest) and now - attempt_started <= _LEASE_STARTUP_GRACE_SECONDS:
                    return latest
                if _owned_worker_process(latest):
                    _signal_owned_worker(latest, signal.SIGKILL)
                    return _record_recovery_attempt_failure(
                        rid,
                        task_id,
                        latest,
                        paths,
                        snapshot,
                        error_type="WorkerStartupTimeout",
                        error=(
                            "Replacement supervisor did not establish a healthy lease "
                            f"within {_LEASE_STARTUP_GRACE_SECONDS:.0f} seconds."
                        ),
                    )
                return _record_recovery_attempt_failure(
                    rid,
                    task_id,
                    latest,
                    paths,
                    snapshot,
                    error_type="WorkerStartupFailed",
                    error=(
                        f"Replacement supervisor exited before becoming ready"
                        + (f" (lease status: {lease_status})." if lease_status else ".")
                    ),
                )

            # retry_pending or a legacy recovering row starts exactly one new
            # attempt during this scan.  Repeated scans are serialized by the
            # per-task guard, so parallel Sessions cannot duplicate the worker.
            return _start_recovery_attempt(rid, task_id, latest, paths, snapshot)

        if _worker_process_alive(latest):
            return latest

        # A live process with a stale lease is stopped asynchronously.  Do not
        # wait for exit while the Gateway scan lock or an MCP tool call is held.
        if _owned_worker_process(latest):
            _signal_owned_worker(latest, signal.SIGTERM)
            stopping = write_state(
                rid,
                task_id,
                state="recovering",
                recovery_phase="awaiting_stale_stop",
                recovery_stop_requested_at=now,
                recovery_previous_pid=latest.get("pid"),
            )
            append_event(
                rid,
                task_id,
                {
                    "event": "background_worker_stale_stop_requested",
                    "pid": latest.get("pid"),
                },
            )
            return stopping

        return _start_recovery_attempt(rid, task_id, latest, paths, snapshot)


def start_once(
    *,
    run_id: str,
    kind: str,
    task_key: str,
    worker_module: str,
    payload: dict[str, Any],
    python_executable: Optional[str] = None,
) -> dict[str, Any]:
    rid = _required_run_id(run_id)
    task_id = task_id_for(kind, task_key)
    directory = task_dir(rid, task_id, create=True)

    start_guard = directory / "start_guard.json"
    with json_file_lock(start_guard):
        # ``start_once`` is an MCP/tool-side reservation primitive.  It must
        # stay fast and must never run the recovery state machine while the
        # caller is waiting for the tool response.  Existing durable tasks are
        # returned as-is; the Gateway watcher advances liveness/recovery in the
        # background.  This also keeps concurrent calls with the same task key
        # strictly single-spawn under the start guard.
        state = read_state(rid, task_id)
        if task_state_is_known(state.get("state")) and normalize_task_state(state.get("state")) != "missing":
            return state

        paths = _worker_runtime_paths(rid, task_id, state)
        input_payload = dict(payload or {})
        input_payload["run_id"] = rid
        input_payload.setdefault("background_task_id", task_id)
        write_json(paths["input_file"], input_payload)

        proc, command, worker_cmd, instance_id, paths = _spawn_supervised_worker(
            rid=rid,
            task_id=task_id,
            worker_module=worker_module,
            python_executable=python_executable,
            state=state,
        )
        state = write_state(
            rid,
            task_id,
            state="running",
            kind=kind,
            task_key=task_key,
            worker_module=worker_module,
            python_executable=python_executable,
            pid=int(proc.pid),
            worker_instance_id=instance_id,
            started_at=time.time(),
            finished_at=None,
            input_file=str(paths["input_file"]),
            output_file=str(paths["output_file"]),
            stdout_file=str(paths["stdout_file"]),
            stderr_file=str(paths["stderr_file"]),
            lease_file=str(paths["lease_file"]),
            command=command,
            worker_command=worker_cmd,
            parent_run_id=rid,
            recovery_attempts=0,
            recovery_count=0,
            recovery_notice_created=False,
        )
        append_event(rid, task_id, {"event": "background_task_started", "kind": kind, "pid": int(proc.pid), "worker_instance_id": instance_id})
        return state


def inspect(run_id: str, task_id: str) -> dict[str, Any]:
    rid = _required_run_id(run_id)
    state = read_state(rid, task_id)
    if state.get("state") == "missing":
        return state

    directory = task_dir(rid, task_id, create=False)
    output_file = Path(str(state.get("output_file") or directory / "result.json"))
    finished = _apply_result_state(rid, task_id, state, output_file)
    if finished is not None:
        return finished

    if state.get("state") in _TERMINAL:
        return state

    # Recovering is a first-class non-terminal state.  It must be advanced by
    # the recovery state machine instead of being promoted to running merely
    # because the replacement supervisor PID exists.
    if state.get("state") == "recovering":
        return _recover_worker(rid, task_id, state)

    if _worker_process_alive(state):
        return state

    # A missing local worker is not evidence that the durable background task
    # failed. The Gateway-side watcher calls inspect() after restart, which
    # atomically reattaches a supervised worker to the same task input/result.
    return _recover_worker(rid, task_id, state)


def read_result(run_id: str, task_id: str) -> dict[str, Any]:
    rid = _required_run_id(run_id)
    state = inspect(rid, task_id)
    if state.get("state") == "missing":
        return {"status": "missing", "task_id": task_id, "run_id": rid}
    output_file = Path(str(state.get("output_file") or task_dir(rid, task_id, create=False) / "result.json"))
    if not output_file.exists():
        return {"status": "missing", "task_id": task_id, "run_id": rid}
    data = json.loads(output_file.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return data
    return {"status": "failed", "error_type": "InvalidResult", "error": "Worker result is not a JSON object."}



def cancel_for_session_deletion(
    run_id: str,
    task_id: str,
    *,
    reason: str = "session_deleted",
) -> dict[str, Any]:
    """Suppress delivery and stop one local monitor before deleting its run.

    This is a teardown operation, not an archive state.  The caller deletes the
    physical OpenClaw Session, transcript, binding, and run directory
    immediately afterwards.  No tombstone or superseded-task record is kept.
    """

    rid = _required_run_id(run_id)
    clean_reason = str(reason or "session_deleted")
    state = read_state(rid, task_id)
    if state.get("state") == "missing":
        return state

    # Prevent a completion wake from racing with physical Session deletion.
    # Suppression is teardown, not evidence that a model turn responded.
    delivery = write_delivery_state(
        rid,
        task_id,
        delivery_suppressed=True,
        delivery_mode="session_deletion",
        deletion_reason=clean_reason,
        deletion_started_at=_utc_now(),
    )

    current_state = str(state.get("state") or "missing").lower()
    cancel_signal_sent = False
    if current_state not in _TERMINAL:
        pid = state.get("pid")
        try:
            if _pid_alive(pid):
                os.killpg(int(pid), signal.SIGTERM)
                cancel_signal_sent = True
        except Exception as exc:
            append_event(
                rid,
                task_id,
                {
                    "event": "background_task_session_delete_warning",
                    "error_type": type(exc).__name__,
                    "error": str(exc),
                },
            )
        state = write_state(
            rid,
            task_id,
            state="cancelled",
            finished_at=time.time(),
            cancel_reason=clean_reason,
        )

    append_event(
        rid,
        task_id,
        {
            "event": "background_task_cancelled_for_session_deletion",
            "reason": clean_reason,
            "previous_state": current_state,
            "cancel_signal_sent": cancel_signal_sent,
            "delivery_suppressed": True,
        },
    )
    return {
        **state,
        "delivery_state": delivery,
        "cancel_signal_sent": cancel_signal_sent,
    }

def cancel(run_id: str, task_id: str, reason: str = "cancelled") -> dict[str, Any]:
    rid = _required_run_id(run_id)
    state = read_state(rid, task_id)
    if state.get("state") == "missing":
        return state
    pid = state.get("pid")
    cancelled = False
    try:
        if _pid_alive(pid):
            os.killpg(int(pid), signal.SIGTERM)
            cancelled = True
    except Exception as exc:
        append_event(
            rid,
            task_id,
            {"event": "background_task_cancel_warning", "error_type": type(exc).__name__, "error": str(exc)},
        )
    state = write_state(rid, task_id, state="cancelled", finished_at=time.time(), cancel_reason=reason)
    append_event(rid, task_id, {"event": "background_task_cancelled", "reason": reason, "cancel_signal_sent": cancelled})
    try:
        write_completion_event(rid, task_id, state=state)
    except Exception as exc:
        append_event(
            rid,
            task_id,
            {"event": "completion_event_write_warning", "error_type": type(exc).__name__, "error": str(exc)},
        )
    return state


def start_or_inspect_once(
    *,
    run_id: str,
    task_id: Optional[str] = None,
    kind: str,
    task_key: str,
    worker_module: str,
    payload: dict[str, Any],
    python_executable: Optional[str] = None,
) -> dict[str, Any]:
    if task_id:
        return inspect(run_id, task_id)
    return start_once(
        run_id=run_id,
        kind=kind,
        task_key=task_key,
        worker_module=worker_module,
        payload=payload,
        python_executable=python_executable,
    )
