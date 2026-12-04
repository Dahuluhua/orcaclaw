from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

try:  # Linux/WSL production path.
    import fcntl
except ImportError:  # pragma: no cover - non-POSIX fallback
    fcntl = None

from orca_openclaw.core import background_tasks
from orca_openclaw.core.background_task_envelope import BACKGROUND_TASK_ENVELOPE_PROTOCOL
from orca_openclaw.core.json_io import read_json
from orca_openclaw.core.paths import outputs_root
from orca_openclaw.core.run_store import read_manifest, run_exists

_TERMINAL_STATES = background_tasks.BACKGROUND_TASK_TERMINAL_STATES


@contextmanager
def _single_scan_lock():
    """Prevent overlapping full-tree scans across plugin instances/processes.

    The JavaScript watcher already prevents re-entry inside one Gateway
    process. This small POSIX flock closes the remaining gap when a plugin is
    registered twice, two Gateway processes overlap during restart, or a manual
    diagnostic scan runs at the same time. The lock lives in the OS temp
    directory and is released automatically when the process exits.
    """

    if fcntl is None:
        yield True
        return

    root = str(outputs_root().resolve())
    digest = hashlib.sha256(root.encode("utf-8", errors="replace")).hexdigest()[:16]
    lock_path = Path(tempfile.gettempdir()) / f"orca_background_wake_scan_{digest}.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    handle = lock_path.open("a+")
    acquired = False
    try:
        try:
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            acquired = True
        except BlockingIOError:
            acquired = False
        yield acquired
    finally:
        if acquired:
            try:
                fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
            except Exception:
                pass
        handle.close()


def _stdin_json() -> dict[str, Any]:
    text = sys.stdin.read()
    if not text.strip():
        return {}
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except Exception as exc:
        return {"_stdin_error": f"{type(exc).__name__}: {exc}"}


def _json_out(payload: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(payload, ensure_ascii=False, default=str))
    sys.stdout.write("\n")
    sys.stdout.flush()


def _context(event: dict[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for key in ("trustedContext", "_trusted_openclaw_context", "hookCtx", "hookContext", "context", "ctx"):
        val = event.get(key)
        if isinstance(val, dict):
            merged.update({k: v for k, v in val.items() if v not in (None, "")})
    return merged


def _trusted_session_fields(event: dict[str, Any]) -> dict[str, Any]:
    ctx = _context(event)
    out = {
        "sessionKey": ctx.get("sessionKey") or ctx.get("session_key"),
        "originRunId": ctx.get("runId") or ctx.get("run_id"),
        "agentId": ctx.get("agentId") or ctx.get("agent_id"),
        "messageId": ctx.get("messageId") or ctx.get("message_id"),
        "traceId": ctx.get("traceId") or ctx.get("trace_id"),
        "sessionId": ctx.get("sessionId") or ctx.get("session_id"),
        "toolCallId": ctx.get("toolCallId") or ctx.get("tool_call_id"),
    }
    return {k: v for k, v in out.items() if v not in (None, "")}


def _session_key_is_main(value: Any) -> bool:
    key = str(value or "").strip()
    if key == "main":
        return True
    parts = key.split(":")
    return len(parts) == 3 and parts[0] == "agent" and parts[2] == "main"


def _tool_name(event: dict[str, Any]) -> str:
    for key in ("toolName", "tool", "name"):
        if event.get(key):
            return str(event.get(key))
    for key in ("toolCall", "call"):
        obj = event.get(key)
        if isinstance(obj, dict):
            for k in ("toolName", "name", "tool"):
                if obj.get(k):
                    return str(obj.get(k))
    return "unknown_tool"


def _maybe_tool_result(obj: Any) -> dict[str, Any]:
    if isinstance(obj, dict) and ("status" in obj or "data" in obj or "summary" in obj):
        return obj
    if isinstance(obj, str):
        text = obj.strip()
        if text.startswith("{") and text.endswith("}"):
            try:
                parsed = json.loads(text)
                if isinstance(parsed, dict) and ("status" in parsed or "data" in parsed or "summary" in parsed):
                    return parsed
            except Exception:
                return {}
    return {}


def _candidate_result(event: dict[str, Any]) -> dict[str, Any]:
    for key in ("result", "toolResult", "response", "output", "structuredContent"):
        direct = _maybe_tool_result(event.get(key))
        if direct:
            return direct
    for container_key in ("result", "toolResult", "response", "output"):
        obj = event.get(container_key)
        content = obj.get("content") if isinstance(obj, dict) else None
        if isinstance(content, list):
            for item in content:
                if isinstance(item, dict):
                    direct = _maybe_tool_result(item.get("text") or item.get("content") or item.get("value"))
                    if direct:
                        return direct
    if "status" in event and ("data" in event or "summary" in event):
        return event
    return {}


def _tool_result_status(tool_result: dict[str, Any]) -> str:
    value = tool_result.get("status")
    if value is None:
        data = tool_result.get("data") if isinstance(tool_result.get("data"), dict) else {}
        value = data.get("status")
    return str(value or "").strip().lower()


def _run_id_from_result(tool_result: dict[str, Any], envelope: dict[str, Any]) -> Optional[str]:
    for obj in (envelope, tool_result, tool_result.get("data") if isinstance(tool_result.get("data"), dict) else {}):
        if isinstance(obj, dict) and obj.get("run_id"):
            return str(obj.get("run_id"))
    return None


def _envelope_objects(tool_result: dict[str, Any]) -> list[dict[str, Any]]:
    data = tool_result.get("data") if isinstance(tool_result.get("data"), dict) else {}
    raw: list[Any] = []
    if isinstance(data.get("background_task"), dict):
        raw.append(data.get("background_task"))
    if isinstance(data.get("background_tasks"), list):
        raw.extend(data.get("background_tasks") or [])
    return [x for x in raw if isinstance(x, dict)]


def _normalize_envelope(envelope: dict[str, Any], *, tool_result: dict[str, Any]) -> tuple[Optional[dict[str, Any]], Optional[str]]:
    protocol = str(envelope.get("protocol") or "").strip()
    if protocol and protocol != BACKGROUND_TASK_ENVELOPE_PROTOCOL:
        return None, "unsupported_background_task_protocol"
    task_id = str(envelope.get("task_id") or "").strip()
    kind = str(envelope.get("kind") or "").strip()
    inspect_tool = str(envelope.get("inspect_tool") or envelope.get("first_tool") or "").strip()
    id_arg_name = str(envelope.get("id_arg_name") or "").strip()
    if not task_id:
        return None, "missing_task_id"
    if not kind:
        return None, "missing_kind"
    if not inspect_tool:
        return None, "missing_inspect_tool"
    if not id_arg_name:
        return None, "missing_id_arg_name"
    inspect_args = envelope.get("inspect_args") if isinstance(envelope.get("inspect_args"), dict) else {}
    inspect_args = dict(inspect_args or {})
    inspect_args.setdefault(id_arg_name, task_id)
    run_id = _run_id_from_result(tool_result, envelope)
    if run_id:
        inspect_args.setdefault("run_id", run_id)
    state = str(envelope.get("state") or _tool_result_status(tool_result) or "running").strip().lower()
    label = str(envelope.get("label") or kind).strip()
    normalized = {
        "task_id": task_id,
        "kind": kind,
        "run_id": run_id,
        "state": state,
        "first_tool": inspect_tool,
        "inspect_tool": inspect_tool,
        "id_arg_name": id_arg_name,
        "inspect_args": {str(k): v for k, v in inspect_args.items() if v is not None},
        "label": label,
        "metadata": envelope.get("metadata") if isinstance(envelope.get("metadata"), dict) else {},
        "protocol": protocol or BACKGROUND_TASK_ENVELOPE_PROTOCOL,
    }
    return normalized, None


def _binding_payload(*, event: dict[str, Any], tool_result: dict[str, Any], task: dict[str, Any]) -> dict[str, Any]:
    session = _trusted_session_fields(event)
    payload = {
        "task_id": task["task_id"],
        "kind": task["kind"],
        "run_id": task.get("run_id"),
        "sessionKey": session.get("sessionKey"),
        "originRunId": session.get("originRunId"),
        "sessionId": session.get("sessionId"),
        "agentId": session.get("agentId"),
        "messageId": session.get("messageId"),
        "traceId": session.get("traceId"),
        "toolCallId": session.get("toolCallId"),
        "toolName": _tool_name(event),
        "startedToolStatus": tool_result.get("status"),
        "startedToolSummary": tool_result.get("summary"),
        "first_tool": task.get("first_tool"),
        "inspect_tool": task.get("inspect_tool") or task.get("first_tool"),
        "id_arg_name": task.get("id_arg_name"),
        "inspect_args": task.get("inspect_args") or {},
        "label": task.get("label") or task.get("kind"),
        "metadata": task.get("metadata") or {},
        "protocol": BACKGROUND_TASK_ENVELOPE_PROTOCOL,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    return {k: v for k, v in payload.items() if v is not None}


def bind_from_tool_event(event: dict[str, Any]) -> dict[str, Any]:
    tool_result = _candidate_result(event)
    envelopes = _envelope_objects(tool_result)
    if not envelopes:
        return {"ok": True, "bound": [], "reason": "no_background_task_envelope"}

    normalized: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for envelope in envelopes:
        task, reason = _normalize_envelope(envelope, tool_result=tool_result)
        if task is None:
            rejected.append({"reason": reason, "envelope_keys": sorted(envelope.keys())})
        else:
            normalized.append(task)
    if not normalized:
        return {"ok": False, "bound": [], "reason": "invalid_background_task_envelope", "rejected": rejected}

    # Only starter/observer calls with non-terminal envelopes are bound. Inspecting
    # a finished task must not overwrite the original session binding.
    normalized = [t for t in normalized if not background_tasks.task_state_is_terminal(t.get("state"))]
    if not normalized:
        return {"ok": True, "bound": [], "reason": "terminal_envelope_not_bound", "rejected": rejected}

    session = _trusted_session_fields(event)
    if not session.get("sessionKey") or _session_key_is_main(session.get("sessionKey")):
        return {
            "ok": False,
            "bound": [],
            "reason": "missing_or_main_trusted_sessionKey",
            "context_keys": sorted(_context(event).keys()),
            "event_keys": sorted(event.keys()),
            "tool_name": _tool_name(event),
            "envelope_count": len(envelopes),
            "rejected": rejected,
        }

    bound = []
    for task in normalized:
        task_id = str(task["task_id"])
        run_id = task.get("run_id")
        existing = background_tasks.read_binding(run_id, task_id)
        if existing.get("sessionKey"):
            bound.append({
                "task_id": task_id,
                "kind": task["kind"],
                "run_id": run_id,
                "sessionKey": True,
                "skipped": True,
                "reason": "existing_binding_preserved",
            })
            continue
        binding = _binding_payload(event=event, tool_result=tool_result, task=task)
        try:
            background_tasks.write_binding(run_id, task_id, binding)
            bound.append({"task_id": task_id, "kind": task["kind"], "run_id": run_id, "sessionKey": bool(binding.get("sessionKey"))})
        except Exception as exc:
            bound.append({"task_id": task_id, "kind": task["kind"], "run_id": run_id, "error_type": type(exc).__name__, "error": str(exc)})
    return {"ok": True, "bound": bound, "reason": "bound_background_tasks", "rejected": rejected}


def _load_json_object(path: Path) -> dict[str, Any]:
    try:
        data = read_json(path)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _terminal_result_summary(
    run_id: Optional[str],
    task_id: str,
    state: dict[str, Any],
    *,
    task_path: Optional[Path] = None,
) -> dict[str, Any]:
    raw_result: Optional[dict[str, Any]] = None
    try:
        fallback_dir = (
            Path(task_path)
            if task_path is not None
            else background_tasks.task_dir(run_id, task_id, create=False)
        )
        output_file = Path(str(state.get("output_file") or fallback_dir / "result.json"))
        if output_file.exists():
            loaded = json.loads(output_file.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                raw_result = loaded
    except Exception:
        raw_result = None
    result_payload = raw_result or {"status": "missing", "task_id": task_id, "run_id": run_id}
    completion = background_tasks.read_completion_event(
        run_id,
        task_id,
        state=state,
        result_payload=raw_result or {},
        task_path=task_path,
    )
    return {"result": result_payload, "completion_event": completion, "state": state}


def _terminal_delivery_already_dispatched(delivery: dict[str, Any]) -> bool:
    return bool(
        delivery.get("gateway_sessions_send_enqueued")
        or delivery.get("delivered")
        or delivery.get("delivery_suppressed")
    )


def _recovery_delivery_already_dispatched(delivery: dict[str, Any], notification_id: str) -> bool:
    delivered = delivery.get("recovery_delivered_ids")
    if not isinstance(delivered, list):
        delivered = []
    return notification_id in {str(item) for item in delivered}


def _timestamp_epoch(value: Any) -> Optional[float]:
    text = str(value or "").strip()
    if not text:
        return None
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.timestamp()
    except (TypeError, ValueError, OverflowError):
        return None


def _pending_advisory_candidate(
    run_id: Optional[str],
    task_id: str,
    binding: dict[str, Any],
    state: dict[str, Any],
    delivery: dict[str, Any],
    *,
    interval_seconds: Optional[int] = None,
    max_count: Optional[int] = None,
    now_epoch: Optional[float] = None,
    user_goal: Optional[str] = None,
) -> Optional[dict[str, Any]]:
    """Return one model advisory for a continuously Slurm-PENDING calculation.

    The remote monitor owns scheduler observation. This bridge reads its
    durable aggregate and only sends advice; it never cancels or resubmits.
    """

    if str(binding.get("kind") or state.get("kind") or "") != "remote_submission_monitor":
        return None
    if not run_id:
        return None

    metadata = binding.get("metadata") if isinstance(binding.get("metadata"), dict) else {}
    inspect_args = binding.get("inspect_args") if isinstance(binding.get("inspect_args"), dict) else {}
    submission_id = str(metadata.get("submission_id") or inspect_args.get("submission_id") or "").strip()
    if not submission_id:
        return None

    from orca_openclaw.remote.config import pending_advisory_settings
    from orca_openclaw.remote.submission_store import read_submission_state

    if interval_seconds is None or max_count is None:
        config_path = str(inspect_args.get("config_path") or "").strip() or None
        settings = pending_advisory_settings(config_path)
        interval_seconds = settings["interval_seconds"]
        max_count = settings["max_notifications"]
    if int(max_count) <= 0 or int(interval_seconds) <= 0:
        return None

    remote = read_submission_state(run_id, submission_id)
    remote_state = str(remote.get("submission_state") or "missing").strip().lower()
    pending_count = int(remote.get("pending_job_count") or 0)
    pending_since = str(remote.get("pending_since") or "").strip()
    pending_epoch = _timestamp_epoch(pending_since)
    if remote_state not in {"pending", "running"} or pending_count <= 0 or pending_epoch is None:
        return None

    elapsed_seconds = max(0, int((time.time() if now_epoch is None else now_epoch) - pending_epoch))
    due_number = min(int(max_count), elapsed_seconds // int(interval_seconds))
    if due_number < 1:
        return None

    # Count across the immutable background task, not per queue episode. A job
    # that is requeued or an array whose earliest pending member changes must
    # still never exceed the configured notification maximum.
    delivered_count = int(delivery.get("pending_advisory_count") or 0)
    if delivered_count >= due_number:
        return None

    reasons = remote.get("pending_reasons") if isinstance(remote.get("pending_reasons"), dict) else {}
    reason_text = ", ".join(
        f"{str(reason)} ({int(count)})"
        for reason, count in list(reasons.items())[:4]
        if str(reason).strip()
    )
    base = _base_delivery_payload(run_id, task_id, binding, state, user_goal=user_goal)
    summary = f"{pending_count} remote ORCA job(s) have remained Slurm PENDING for {elapsed_seconds} seconds."
    if reason_text:
        summary += f" Scheduler reason(s): {reason_text}."
    return {
        **base,
        "event_type": "pending_advisory",
        "notification_id": f"pending:{submission_id}:{pending_since}:{due_number}",
        "idempotency_key": f"orca-bg-pending:{task_id}:{pending_since}:{due_number}",
        "state": "pending",
        "status": "pending",
        "summary": summary,
        "submission_id": submission_id,
        "pending_since": pending_since,
        "pending_elapsed_seconds": elapsed_seconds,
        "pending_job_count": pending_count,
        "pending_reasons": reasons,
        "pending_advisory_number": due_number,
        "pending_advisory_max_count": int(max_count),
        "pending_advisory_interval_seconds": int(interval_seconds),
    }


def _base_delivery_payload(
    run_id: Optional[str],
    task_id: str,
    binding: dict[str, Any],
    state: dict[str, Any],
    *,
    user_goal: Optional[str] = None,
) -> dict[str, Any]:
    inspect_args = binding.get("inspect_args") if isinstance(binding.get("inspect_args"), dict) else {}
    if not inspect_args:
        id_arg = binding.get("id_arg_name") or "task_id"
        inspect_args = {str(id_arg): task_id}
        if run_id:
            inspect_args["run_id"] = run_id
    payload = {
        "kind": binding.get("kind") or state.get("kind"),
        "label": binding.get("label") or binding.get("kind") or state.get("kind"),
        "task_id": task_id,
        "run_id": run_id,
        "sessionKey": binding.get("sessionKey"),
        "sessionId": binding.get("sessionId"),
        "originRunId": binding.get("originRunId"),
        "agentId": binding.get("agentId"),
        "first_tool": binding.get("first_tool") or binding.get("inspect_tool"),
        "inspect_args": inspect_args,
        "id_arg_name": binding.get("id_arg_name") or "task_id",
        "metadata": binding.get("metadata") if isinstance(binding.get("metadata"), dict) else {},
    }
    if user_goal is None and run_id and run_exists(run_id):
        user_goal = str(read_manifest(run_id).get("user_goal") or "").strip()
    if user_goal:
        payload["user_goal"] = user_goal
    return payload


def _candidate_delivery(
    run_id: Optional[str],
    task_id: str,
    binding: dict[str, Any],
    state: Optional[dict[str, Any]] = None,
    *,
    delivery: Optional[dict[str, Any]] = None,
    notice: Optional[dict[str, Any]] = None,
    task_path: Optional[Path] = None,
    user_goal: Optional[str] = None,
    pending_advisory_interval_seconds: Optional[int] = None,
    pending_advisory_max_count: Optional[int] = None,
    now_epoch: Optional[float] = None,
) -> Optional[dict[str, Any]]:
    if not binding.get("sessionKey"):
        return None
    delivery = delivery if isinstance(delivery, dict) else background_tasks.read_delivery_state(run_id, task_id)
    if state is None:
        state = background_tasks.inspect(run_id, task_id)

    base = _base_delivery_payload(run_id, task_id, binding, state, user_goal=user_goal)
    notice = notice if isinstance(notice, dict) else background_tasks.read_recovery_notice(run_id, task_id)
    notification_id = str(notice.get("notification_id") or "").strip()

    # WorkerRecoveryFailed describes failure of the local recovery mechanism,
    # not necessarily failure of the durable remote/background operation. Send
    # one explicit recovery-failure callback with the persisted remote state and
    # full error, then suppress a duplicate generic terminal callback.
    if (
        background_tasks.task_state_is_terminal(state.get("state"))
        and str(state.get("error_type") or "") == "WorkerRecoveryFailed"
        and notification_id
        and not _recovery_delivery_already_dispatched(delivery, notification_id)
    ):
        return {
            **base,
            "event_type": "recovery",
            "notification_id": notification_id,
            "state": "failed",
            "status": "failed",
            "summary": str(notice.get("summary") or state.get("error") or "Background monitor recovery failed."),
            "monitor_recovered": False,
            "background_status": notice.get("background_status") or "failed",
            "remote_status": notice.get("remote_status"),
            "remote_scheduler_status": notice.get("remote_scheduler_status"),
            "recovery_attempts": notice.get("recovery_attempts"),
            "error_type": notice.get("error_type") or state.get("error_type"),
            "error": notice.get("error") or state.get("error"),
            "idempotency_key": f"orca-bg-recovery:{task_id}:{notification_id}",
        }

    if background_tasks.task_state_is_terminal(state.get("state")):
        if _terminal_delivery_already_dispatched(delivery):
            return None
        detail = _terminal_result_summary(run_id, task_id, state, task_path=task_path)
        return {
            **base,
            "event_type": "terminal",
            "notification_id": f"terminal:{task_id}:{state.get('state')}",
            "state": state.get("state"),
            "status": detail["completion_event"].get("status") or state.get("state"),
            "summary": detail["completion_event"].get("summary") or state.get("error") or "Background task reached a terminal state.",
            "result_file": detail["completion_event"].get("result_file") or state.get("output_file"),
            "completion_event": detail["completion_event"],
            "recovery_count": state.get("recovery_count") or 0,
            "idempotency_key": f"orca-bg:{task_id}:{state.get('state')}",
        }

    if notification_id and not _recovery_delivery_already_dispatched(delivery, notification_id):
        return {
            **base,
            "event_type": "recovery",
            "notification_id": notification_id,
            "state": str(notice.get("status") or "recovered"),
            "status": str(notice.get("status") or "recovered"),
            "summary": str(notice.get("summary") or "Background monitor recovered."),
            "monitor_recovered": bool(notice.get("recovered")),
            "background_status": notice.get("background_status") or state.get("state"),
            "remote_status": notice.get("remote_status"),
            "remote_scheduler_status": notice.get("remote_scheduler_status"),
            "recovery_attempts": notice.get("recovery_attempts"),
            "error_type": notice.get("error_type"),
            "error": notice.get("error"),
            "idempotency_key": f"orca-bg-recovery:{task_id}:{notification_id}",
        }

    return _pending_advisory_candidate(
        run_id,
        task_id,
        binding,
        state,
        delivery,
        interval_seconds=pending_advisory_interval_seconds,
        max_count=pending_advisory_max_count,
        now_epoch=now_epoch,
        user_goal=user_goal,
    )


def _scan_bindings_unlocked() -> dict[str, Any]:
    deliveries = []
    binding_count = 0
    terminal_count = 0
    delivered_count = 0
    missing_session_count = 0
    error_count = 0
    state_cache: dict[tuple[str, str], dict[str, Any]] = {}
    user_goal_cache: dict[str, str] = {}

    # Recovery is a property of the durable background task, not of its chat
    # binding. Scan every non-terminal task so a Gateway restart between worker
    # start and after-tool binding cannot strand the worker forever. Only bound
    # tasks are eligible for a Session callback below.
    active_count = 0
    unbound_active_count = 0
    bound_keys = {
        (run_id, task_id)
        for run_id, task_id, _path in background_tasks.iter_bound_tasks(outputs_root())
    }
    for run_id, task_id, _spath in background_tasks.iter_all_tasks(outputs_root()):
        try:
            raw = _load_json_object(_spath)
            raw.setdefault("run_id", run_id)
            raw.setdefault("task_id", task_id)
            raw.setdefault("state", "missing")
            state = raw if background_tasks.task_state_is_terminal(raw.get("state")) else background_tasks.inspect(run_id, task_id)
            state_cache[(run_id, task_id)] = state
            if not background_tasks.task_state_is_terminal(state.get("state")):
                active_count += 1
                if (run_id, task_id) not in bound_keys:
                    unbound_active_count += 1
        except Exception:
            error_count += 1

    for run_id, task_id, bpath in background_tasks.iter_bound_tasks(outputs_root()):
        binding_count += 1
        binding = _load_json_object(bpath)
        if not binding.get("sessionKey"):
            missing_session_count += 1
            continue
        try:
            task_path = bpath.parent
            delivery = _load_json_object(task_path / "delivery_state.json")
            notice = _load_json_object(task_path / "recovery_notice.json")
            if _terminal_delivery_already_dispatched(delivery) and not notice:
                delivered_count += 1
                continue
            state = state_cache.get((run_id, task_id)) or background_tasks.inspect(run_id, task_id)
            if background_tasks.task_state_is_terminal(state.get("state")):
                terminal_count += 1
            if run_id not in user_goal_cache:
                try:
                    user_goal_cache[run_id] = str(read_manifest(run_id).get("user_goal") or "").strip()
                except Exception:
                    user_goal_cache[run_id] = ""
            candidate = _candidate_delivery(
                run_id,
                task_id,
                binding,
                state=state,
                delivery=delivery,
                notice=notice,
                task_path=task_path,
                user_goal=user_goal_cache[run_id],
            )
            if candidate:
                deliveries.append(candidate)
        except Exception:
            error_count += 1
    has_pending = bool(active_count or deliveries)
    reason = "pending_or_deliverable" if has_pending else ("no_bindings" if binding_count == 0 else "idle_no_pending_bindings")
    return {
        "ok": True,
        "deliveries": deliveries,
        "count": len(deliveries),
        "binding_count": binding_count,
        "active_count": active_count,
        "unbound_active_count": unbound_active_count,
        "terminal_count": terminal_count,
        "delivered_count": delivered_count,
        "missing_session_count": missing_session_count,
        "error_count": error_count,
        "has_pending": has_pending,
        "reason": reason,
    }


def scan_bindings() -> dict[str, Any]:
    with _single_scan_lock() as acquired:
        if not acquired:
            # Keep the watcher alive. Another process is already doing the
            # authoritative scan and will deliver any terminal tasks.
            return {
                "ok": True,
                "deliveries": [],
                "count": 0,
                "binding_count": 0,
                "active_count": 0,
                "terminal_count": 0,
                "delivered_count": 0,
                "missing_session_count": 0,
                "error_count": 0,
                "has_pending": True,
                "skipped": True,
                "reason": "scan_already_running",
            }
        return _scan_bindings_unlocked()


def suppress_deleted_session(session_key: str) -> dict[str, Any]:
    """Stop bound work and suppress callbacks for one deleted Gateway Session."""

    key = str(session_key or "").strip()
    if not key or _session_key_is_main(key):
        return {"ok": False, "reason": "missing_or_main_session_key"}

    task_outcomes: list[dict[str, Any]] = []
    run_ids: set[str] = set()
    for run_id, task_id, binding_path in background_tasks.iter_bound_tasks(outputs_root()):
        binding = _load_json_object(binding_path)
        if str(binding.get("sessionKey") or "") != key:
            continue
        run_ids.add(str(run_id))
        outcome = background_tasks.cancel_for_session_deletion(
            run_id,
            task_id,
            reason="OpenClaw Session deleted",
        )
        task_outcomes.append(
            {
                "run_id": run_id,
                "task_id": task_id,
                "state": outcome.get("state"),
            }
        )

    remote_outcomes: list[dict[str, Any]] = []
    if run_ids:
        from orca_openclaw.remote.service import cancel_remote_submission
        from orca_openclaw.remote.submission_store import iter_submission_states

        for run_id in sorted(run_ids):
            for submission in iter_submission_states(run_id):
                submission_id = str(submission.get("submission_id") or "").strip()
                if not submission_id:
                    continue
                outcome = cancel_remote_submission(
                    run_id,
                    submission_id,
                    reason="OpenClaw Session deleted",
                    profile=str(submission.get("profile") or "default"),
                )
                backend_status = str(outcome.get("status") or "observed")
                operation_status = (
                    "success" if backend_status == "completed"
                    else "failed" if backend_status in {"failed", "missing"}
                    else "in_progress"
                )
                remote_outcomes.append(
                    {
                        "run_id": run_id,
                        "submission_id": submission_id,
                        "operation_status": operation_status,
                        "submission_state": str(
                            (outcome.get("submission") or {}).get("submission_state")
                            or submission.get("submission_state")
                            or "missing"
                        ),
                    }
                )

    return {
        "ok": not any(item.get("operation_status") == "failed" for item in remote_outcomes),
        "run_count": len(run_ids),
        "background_task_count": len(task_outcomes),
        "remote_submission_count": len(remote_outcomes),
        "tasks": task_outcomes,
        "remote_submissions": remote_outcomes,
    }


def mark_delivered(
    run_id: Optional[str],
    task_id: str,
    *,
    delivery_mode: str = "gateway_sessions_send",
    error: Optional[str] = None,
    debug: Optional[dict[str, Any]] = None,
    event_type: str = "terminal",
    notification_id: Optional[str] = None,
    pending_since: Optional[str] = None,
    pending_advisory_number: Optional[int] = None,
) -> dict[str, Any]:
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    success = not bool(error)
    debug_payload = debug if isinstance(debug, dict) else {}
    wake_agent_run_id = str(debug_payload.get("runId") or debug_payload.get("run_id") or "").strip()
    wake_message_seq = debug_payload.get("messageSeq")
    if str(event_type or "terminal") == "pending_advisory":
        current = background_tasks.read_delivery_state(run_id, task_id)
        epoch = str(pending_since or "").strip()
        previous_count = int(current.get("pending_advisory_count") or 0)
        advisory_number = max(0, int(pending_advisory_number or 0))
        payload = background_tasks.write_delivery_state(
            run_id,
            task_id,
            pending_advisory_epoch=epoch or None,
            pending_advisory_count=max(previous_count, advisory_number) if success else previous_count,
            pending_advisory_last_id=str(notification_id or "") or None,
            pending_advisory_delivery_error=error,
            pending_advisory_delivery_mode="gateway_sessions_send" if success else "gateway_sessions_send_failed",
            pending_advisory_wake_agent_run_id=wake_agent_run_id or None,
            pending_advisory_wake_message_seq=wake_message_seq,
            pending_advisory_delivered_at=now if success else None,
            pending_advisory_last_attempt_at=now,
            pending_advisory_delivery_debug=debug_payload or None,
        )
        return {"ok": True, "delivery_state": payload}
    if str(event_type or "terminal") == "recovery":
        current = background_tasks.read_delivery_state(run_id, task_id)
        delivered_ids = current.get("recovery_delivered_ids") if isinstance(current.get("recovery_delivered_ids"), list) else []
        clean_id = str(notification_id or "").strip()
        if success and clean_id and clean_id not in delivered_ids:
            delivered_ids = [*delivered_ids, clean_id]
        notice = background_tasks.read_recovery_notice(run_id, task_id)
        recovery_failed = bool(notice) and not bool(notice.get("recovered"))
        updates: dict[str, Any] = {
            "recovery_delivered_ids": delivered_ids,
            "recovery_delivery_error": error,
            "recovery_delivery_mode": "gateway_sessions_send" if success else "gateway_sessions_send_failed",
            "recovery_wake_agent_run_id": wake_agent_run_id or None,
            "recovery_wake_message_seq": wake_message_seq,
            "recovery_delivered_at": now if success else None,
            "recovery_last_attempt_at": now,
            "recovery_delivery_debug": debug_payload or None,
        }
        if success and recovery_failed:
            updates.update(
                delivery_suppressed=True,
                delivery_mode="recovery_failure_callback",
            )
        payload = background_tasks.write_delivery_state(run_id, task_id, **updates)
        return {"ok": True, "delivery_state": payload}

    payload = background_tasks.write_delivery_state(
        run_id,
        task_id,
        delivered=success,
        dispatch_recorded=success,
        gateway_sessions_send_enqueued=success,
        model_turn_confirmed=False,
        delivery_mode="gateway_sessions_send" if success else "gateway_sessions_send_failed",
        delivery_error=error,
        delivery_debug=debug_payload or None,
        wake_agent_run_id=wake_agent_run_id or None,
        wake_message_seq=wake_message_seq,
        delivered_at=now if success else None,
        gateway_sessions_send_at=now if success else None,
        last_attempt_at=now,
    )
    return {"ok": True, "delivery_state": payload}


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="OpenClaw plugin bridge for ORCA background completion wake bindings.")
    parser.add_argument("--stdin-json", action="store_true")
    parser.add_argument("--bind-from-tool-event", action="store_true")
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--mark-delivered", action="store_true")
    parser.add_argument("--suppress-deleted-session", action="store_true")
    parser.add_argument("--session-key")
    parser.add_argument("--task-id")
    parser.add_argument("--run-id")
    parser.add_argument("--delivery-mode", default="gateway_sessions_send")
    parser.add_argument("--error")
    parser.add_argument("--debug-json")
    parser.add_argument("--event-type", default="terminal")
    parser.add_argument("--notification-id")
    parser.add_argument("--pending-since")
    parser.add_argument("--pending-advisory-number", type=int)
    args = parser.parse_args(argv)
    if args.bind_from_tool_event:
        event = _stdin_json() if args.stdin_json else {}
        _json_out(bind_from_tool_event(event))
        return 0
    if args.scan:
        _json_out(scan_bindings())
        return 0
    if args.suppress_deleted_session:
        outcome = suppress_deleted_session(str(args.session_key or ""))
        _json_out(outcome)
        return 0 if outcome.get("ok") else 2
    if args.mark_delivered:
        if not args.task_id:
            _json_out({"ok": False, "reason": "task_id_required"})
            return 2
        debug_payload = None
        if args.debug_json:
            try:
                parsed = json.loads(args.debug_json)
                debug_payload = parsed if isinstance(parsed, dict) else {"value": parsed}
            except Exception as exc:
                debug_payload = {"parse_error": f"{type(exc).__name__}: {exc}", "raw_tail": str(args.debug_json)[-2000:]}
        _json_out(
            mark_delivered(
                args.run_id,
                args.task_id,
                delivery_mode=args.delivery_mode,
                error=args.error,
                debug=debug_payload,
                event_type=args.event_type,
                notification_id=args.notification_id,
                pending_since=args.pending_since,
                pending_advisory_number=args.pending_advisory_number,
            )
        )
        return 0
    _json_out({"ok": False, "reason": "no_action"})
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
