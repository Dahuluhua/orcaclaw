from __future__ import annotations

import base64
import getpass
import hashlib
import json
import locale as pylocale
import os
import platform
import re
import shutil
import socket
import ssl
import subprocess
import sys
import time
import uuid
from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Iterable, Literal, Optional
from urllib.parse import urlparse


try:
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric.ed25519 import (
        Ed25519PrivateKey,
        Ed25519PublicKey,
    )
except ImportError as exc:  # pragma: no cover - depends on user environment
    raise ImportError(
        "缺少 cryptography。请在 Notebook 中运行："
        "%pip install cryptography"
    ) from exc

try:
    import websocket
except ImportError as exc:  # pragma: no cover - depends on user environment
    raise ImportError(
        "缺少 websocket-client。请在 Notebook 中运行："
        "%pip install websocket-client"
    ) from exc

try:
    from IPython.display import Markdown, display
except ImportError:  # pragma: no cover
    Markdown = None
    display = None



try:
    import fcntl  # type: ignore
except ImportError:  # pragma: no cover
    fcntl = None


@contextmanager
def _locked_state_path(path: Path):
    lock_path = path.with_suffix(path.suffix + ".lock")
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    with lock_path.open("a+") as lock_file:
        if fcntl is not None:
            fcntl.flock(lock_file.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            if fcntl is not None:
                fcntl.flock(lock_file.fileno(), fcntl.LOCK_UN)


def _write_text_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + f".{os.getpid()}.{uuid.uuid4().hex[:8]}.tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)

ToolDisplay = Literal["off", "name", "full"]
ReasoningDisplay = Literal["off", "on", "stream"]


TERMINAL_PHASES = {
    "end",
    "ended",
    "complete",
    "completed",
    "done",
    "error",
    "failed",
    "aborted",
    "cancelled",
    "canceled",
    "timeout",
    "timed_out",
}

SECRET_KEY_RE = re.compile(
    r"(authorization|api[-_]?key|access[-_]?token|refresh[-_]?token|"
    r"password|passwd|secret|cookie|set-cookie|bearer)",
    re.I,
)


class OpenClawLiveError(RuntimeError):
    pass


class PairingRequiredError(OpenClawLiveError):
    def __init__(
        self,
        message: str,
        *,
        device_id: str,
        request_id: Optional[str] = None,
        details: Any = None,
    ) -> None:
        self.device_id = device_id
        self.request_id = request_id
        self.details = details
        super().__init__(message)


class ScopeNegotiationError(OpenClawLiveError):
    pass


class SessionDeletionError(OpenClawLiveError):
    """Raised when a Gateway Session cannot be stopped and deleted safely."""


class GatewayTransportError(OpenClawLiveError):
    def __init__(self, method: str, error: BaseException) -> None:
        self.method = method
        self.error = error
        super().__init__(
            f"Gateway transport `{method}` 失败："
            f"{type(error).__name__}: {error}"
        )


class GatewayRPCError(OpenClawLiveError):
    def __init__(
        self,
        method: str,
        error: Any,
        *,
        request_id: Optional[str] = None,
    ) -> None:
        self.method = method
        self.error = error
        self.request_id = request_id
        super().__init__(
            f"Gateway RPC `{method}` 失败："
            f"{json.dumps(error, ensure_ascii=False, default=str)}"
        )


@dataclass
class DeviceIdentity:
    device_id: str
    public_key_pem: str
    private_key_pem: str
    created_at_ms: int


@dataclass
class DisplayOptions:
    intermediate: bool = True
    tools: ToolDisplay = "full"
    reasoning: ReasoningDisplay = "off"
    raw_events: bool = False
    max_chars: int = 6000

    def validate(self) -> None:
        if self.tools not in {"off", "name", "full"}:
            raise ValueError("tools 必须是 'off'、'name' 或 'full'")
        if self.reasoning not in {"off", "on", "stream"}:
            raise ValueError("reasoning 必须是 'off'、'on' 或 'stream'")
        if self.max_chars < 200:
            raise ValueError("max_chars 不能小于 200")


@dataclass
class ToolRecord:
    name: str
    phase: str
    call_id: Optional[str] = None
    input: Any = None
    output: Any = None
    error: Any = None
    source_event: Optional[str] = None
    timestamp: float = field(default_factory=time.time)


@dataclass
class ToolExecution:
    name: str
    call_id: Optional[str] = None
    input: Any = None
    output: Any = None
    error: Any = None
    status: str = "unknown"
    started_at: Optional[float] = None
    finished_at: Optional[float] = None
    source_events: list[str] = field(default_factory=list)


@dataclass
class LiveReply:
    text: str
    session_key: str
    session_name: Optional[str]
    agent_run_id: Optional[str]
    status: str
    tools: list[ToolRecord]
    reasoning: str
    events: list[dict[str, Any]]

    user_message: str = ""
    intermediate_answers: list[str] = field(default_factory=list)
    tool_executions: list[ToolExecution] = field(default_factory=list)

    outcome: str = "unknown"
    completed: bool = False
    quota_exceeded: bool = False
    retryable: bool = False
    retry_reason: Optional[str] = None
    gateway_reconnects: int = 0
    error_code: Optional[str] = None
    error_message: Optional[str] = None

    send_response: Any = None
    wait_response: Any = None
    history_response: Any = None
    event_log_path: Optional[Path] = None
    report_path: Optional[Path] = None
    workflow_run_id: Optional[str] = None

    @property
    def run_id(self) -> Optional[str]:
        """Backward-compatible alias for the per-turn OpenClaw agent run id."""
        return self.agent_run_id

    @property
    def final_answer(self) -> str:
        return self.text

    @property
    def ok(self) -> bool:
        return self.completed and not self.error_message

    def tool_dicts(self) -> list[dict[str, Any]]:
        """Backward-compatible raw tool lifecycle records."""
        return [asdict(item) for item in self.tools]

    def tool_execution_dicts(self) -> list[dict[str, Any]]:
        """One aggregated record per actual tool call."""
        return [asdict(item) for item in self.tool_executions]

    def handoff_payload(self) -> dict[str, Any]:
        """
        Compact, stable payload intended for another agent or orchestrator.
        Raw Gateway events/history are deliberately excluded.
        """
        return {
            "schema_version": "openclaw.turn.v1",
            "session": {
                "name": self.session_name,
                "key": self.session_key,
            },
            "agent_run_id": self.agent_run_id,
            "workflow_run_id": self.workflow_run_id,
            "request": self.user_message,
            "outcome": self.outcome,
            "status": self.status,
            "completed": self.completed,
            "quota_exceeded": self.quota_exceeded,
            "retryable": self.retryable,
            "retry_reason": self.retry_reason,
            "gateway_reconnects": self.gateway_reconnects,
            "error": {
                "code": self.error_code,
                "message": self.error_message,
            }
            if self.error_code or self.error_message
            else None,
            "intermediate_answers": list(self.intermediate_answers),
            "tools": self.tool_execution_dicts(),
            "final_answer": self.text,
            "reasoning": self.reasoning,
        }

    def to_dict(
        self,
        *,
        include_events: bool = False,
        include_raw_responses: bool = False,
    ) -> dict[str, Any]:
        payload = self.handoff_payload()
        payload.update(
            {
                "raw_tool_records": self.tool_dicts(),
                "event_log_path": (
                    str(self.event_log_path)
                    if self.event_log_path
                    else None
                ),
                "report_path": (
                    str(self.report_path)
                    if self.report_path
                    else None
                ),
            }
        )
        if include_events:
            payload["events"] = self.events
        if include_raw_responses:
            payload["send_response"] = self.send_response
            payload["wait_response"] = self.wait_response
            payload["history_response"] = self.history_response
        return payload

    def to_json(
        self,
        *,
        indent: int = 2,
        include_events: bool = False,
        include_raw_responses: bool = False,
    ) -> str:
        return _json_dumps(
            self.to_dict(
                include_events=include_events,
                include_raw_responses=include_raw_responses,
            ),
            indent=indent,
        )


def _json_dumps(value: Any, *, indent: Optional[int] = None) -> str:
    return json.dumps(
        value,
        ensure_ascii=False,
        indent=indent,
        default=str,
    )


_PROVIDER_TRANSPORT_PATTERNS: tuple[tuple[str, str], ...] = (
    ("UND_ERR_CONNECT_TIMEOUT", "provider_connect_timeout"),
    ("UND_ERR_SOCKET", "provider_socket_error"),
    ("ConnectTimeoutError", "provider_connect_timeout"),
    ("SocketError", "provider_socket_error"),
    ("LLM request timed out", "provider_request_timeout"),
    ("Request timed out", "provider_request_timeout"),
    ("fetch failed", "provider_fetch_failed"),
    ("ECONNRESET", "provider_connection_reset"),
    ("ETIMEDOUT", "provider_connect_timeout"),
    ("EAI_AGAIN", "provider_dns_temporary_failure"),
    ("ENOTFOUND", "provider_dns_failure"),
    ("socket hang up", "provider_socket_error"),
    ("connection reset", "provider_connection_reset"),
    ("network error", "provider_network_error"),
)


def _provider_transport_reason(text: str) -> Optional[str]:
    lowered = text.lower()
    for pattern, reason in _PROVIDER_TRANSPORT_PATTERNS:
        if pattern.lower() in lowered:
            return reason
    return None


_QUOTA_PATTERNS = (
    "insufficient_quota",
    "quota exceeded",
    "quota_exceeded",
    "exceeded your current quota",
    "rate limit",
    "rate_limit",
    "too many requests",
    "usage limit",
    "usage_limit",
    "billing limit",
    "credit balance",
    "credits exhausted",
    "resource exhausted",
    "resource_exhausted",
    "http 429",
    '"status":429',
    "超额",
    "额度不足",
    "额度已用完",
    "超过额度",
    "限流",
    "请求过多",
)


def _flatten_error_text(*values: Any) -> str:
    parts: list[str] = []
    for value in values:
        if value is None:
            continue
        if isinstance(value, BaseException):
            parts.append(str(value))
        elif isinstance(value, str):
            parts.append(value)
        else:
            try:
                parts.append(_json_dumps(value))
            except Exception:
                parts.append(repr(value))
    return "\n".join(part for part in parts if part).strip()


def _contains_quota_error(text: str) -> bool:
    lowered = text.lower()
    return any(pattern in lowered for pattern in _QUOTA_PATTERNS)


def _extract_error_code(*values: Any) -> Optional[str]:
    preferred_keys = (
        "code",
        "errorCode",
        "error_code",
        "type",
        "statusCode",
        "status_code",
    )

    def walk(value: Any) -> Optional[str]:
        if isinstance(value, dict):
            for key in preferred_keys:
                item = value.get(key)
                if isinstance(item, (str, int)) and str(item).strip():
                    return str(item).strip()
            for item in value.values():
                found = walk(item)
                if found:
                    return found
        elif isinstance(value, list):
            for item in value:
                found = walk(item)
                if found:
                    return found
        return None

    for value in values:
        found = walk(value)
        if found:
            return found
    return None


def _aggregate_tool_records(
    records: list[ToolRecord],
) -> list[ToolExecution]:
    """
    Convert start/result/end lifecycle records into one item per tool call.
    """
    executions: list[ToolExecution] = []
    active_by_id: dict[str, ToolExecution] = {}
    active_by_name: dict[str, list[ToolExecution]] = {}

    def add_source(execution: ToolExecution, source: Optional[str]) -> None:
        if source and source not in execution.source_events:
            execution.source_events.append(source)

    for record in records:
        phase = _normalize_token(record.phase)
        execution: Optional[ToolExecution] = None

        if record.call_id:
            execution = active_by_id.get(record.call_id)

        if execution is None:
            candidates = active_by_name.get(record.name, [])
            if candidates:
                execution = candidates[-1]

        is_start = phase in {
            "start",
            "started",
            "begin",
            "tool_start",
            "call",
        }
        is_error = phase in {
            "error",
            "failed",
            "failure",
            "tool_error",
        }
        is_finish = phase in {
            "end",
            "ended",
            "result",
            "complete",
            "completed",
            "done",
            "success",
            "succeeded",
            "finish",
            "finished",
        }

        if execution is None or (
            is_start
            and execution.finished_at is not None
        ):
            execution = ToolExecution(
                name=record.name,
                call_id=record.call_id,
                started_at=record.timestamp if is_start else None,
            )
            executions.append(execution)
            active_by_name.setdefault(record.name, []).append(execution)
            if record.call_id:
                active_by_id[record.call_id] = execution

        if record.call_id and not execution.call_id:
            execution.call_id = record.call_id
            active_by_id[record.call_id] = execution

        add_source(execution, record.source_event)

        if record.input is not None:
            execution.input = record.input
        if record.output is not None:
            execution.output = record.output
        if record.error is not None:
            execution.error = record.error

        if is_start:
            execution.status = "running"
            execution.started_at = execution.started_at or record.timestamp
        elif is_error:
            execution.status = "failed"
            execution.finished_at = record.timestamp
        elif is_finish:
            execution.status = (
                "failed"
                if execution.error is not None
                else "completed"
            )
            execution.finished_at = record.timestamp
        else:
            if execution.status == "unknown":
                execution.status = "running"

    for execution in executions:
        if execution.status == "running":
            if execution.output is not None and execution.error is None:
                execution.status = "completed"
            elif execution.error is not None:
                execution.status = "failed"

    return executions


def _classify_turn_outcome(
    *,
    status: str,
    final_text: str,
    error_values: list[Any],
) -> dict[str, Any]:
    error_text = _flatten_error_text(*error_values)
    combined = "\n".join(
        part for part in (error_text, final_text) if part
    )
    status_norm = _normalize_token(status)

    quota_exceeded = _contains_quota_error(combined)
    retry_reason = _provider_transport_reason(combined)

    if quota_exceeded:
        outcome = "quota_exceeded"
    elif retry_reason:
        outcome = "transport_error"
    elif status_norm in {
        "timeout",
        "timed_out",
    }:
        outcome = "timeout"
    elif status_norm in {
        "aborted",
        "cancelled",
        "canceled",
    }:
        outcome = "aborted"
    elif status_norm in {
        "error",
        "failed",
        "failure",
    } or error_text:
        outcome = "failed"
    elif status_norm in {
        "ok",
        "success",
        "succeeded",
        "complete",
        "completed",
        "done",
        "end",
        "ended",
    }:
        outcome = "completed"
    elif final_text.strip():
        outcome = "completed"
    else:
        outcome = "unknown"

    completed = outcome == "completed"
    error_message = error_text or None

    return {
        "outcome": outcome,
        "completed": completed,
        "quota_exceeded": quota_exceeded,
        "retryable": bool(retry_reason) and not quota_exceeded,
        "retry_reason": retry_reason,
        "error_message": error_message,
    }


def _canonical(value: Any) -> str:
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            default=str,
        )
    except Exception:
        return repr(value)


def _first(mapping: Any, keys: Iterable[str]) -> Any:
    if not isinstance(mapping, dict):
        return None
    for key in keys:
        if key in mapping:
            return mapping[key]
    return None


def _find_string(obj: Any, keys: Iterable[str]) -> Optional[str]:
    keys = tuple(keys)
    if isinstance(obj, dict):
        for key in keys:
            value = obj.get(key)
            if isinstance(value, str) and value.strip():
                return value.strip()
        for value in obj.values():
            found = _find_string(value, keys)
            if found:
                return found
    elif isinstance(obj, list):
        for item in obj:
            found = _find_string(item, keys)
            if found:
                return found
    return None




def _session_key_is_main(value: Any) -> bool:
    key = str(value or "").strip()
    if not key:
        return False
    if key == "main":
        return True
    parts = key.split(":")
    return len(parts) == 3 and parts[0] == "agent" and parts[2] == "main"


def _session_agent_from_key(value: Any) -> Optional[str]:
    key = str(value or "").strip()
    parts = key.split(":")
    if len(parts) >= 3 and parts[0] == "agent" and parts[1]:
        return parts[1]
    return None


def _session_record_for_key(obj: Any, expected_key: str) -> Optional[dict[str, Any]]:
    if isinstance(obj, dict):
        direct = _first(obj, ("key", "sessionKey", "session_key"))
        if isinstance(direct, str) and direct.strip() == expected_key:
            return obj
        # Prefer the common response containers before a generic recursive walk.
        for name in ("session", "payload", "result", "data"):
            value = obj.get(name)
            found = _session_record_for_key(value, expected_key)
            if found is not None:
                return found
        for value in obj.values():
            found = _session_record_for_key(value, expected_key)
            if found is not None:
                return found
    elif isinstance(obj, list):
        for value in obj:
            found = _session_record_for_key(value, expected_key)
            if found is not None:
                return found
    return None

def _normalize_token(value: Any) -> str:
    return str(value or "").strip().lower().replace("-", "_").replace(" ", "_")


def _redact(value: Any) -> Any:
    if isinstance(value, dict):
        result: dict[str, Any] = {}
        for key, item in value.items():
            if SECRET_KEY_RE.search(str(key)):
                result[str(key)] = "<redacted>"
            else:
                result[str(key)] = _redact(item)
        return result
    if isinstance(value, list):
        return [_redact(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_redact(item) for item in value)
    return value


def _render_value(value: Any, max_chars: int) -> str:
    value = _redact(value)

    if isinstance(value, str):
        stripped = value.strip()
        try:
            parsed = json.loads(stripped)
        except (json.JSONDecodeError, TypeError):
            text = stripped
        else:
            text = _json_dumps(parsed, indent=2)
    else:
        text = _json_dumps(value, indent=2)

    if len(text) <= max_chars:
        return text

    omitted = len(text) - max_chars
    return f"{text[:max_chars]}\n… <已截断 {omitted} 个字符> …"


def _extract_text(value: Any) -> str:
    """
    Conservative text extraction for event/message payloads.
    """
    if value is None:
        return ""

    if isinstance(value, str):
        return value

    if isinstance(value, list):
        parts: list[str] = []
        for item in value:
            if isinstance(item, dict):
                kind = _normalize_token(
                    _first(item, ("type", "kind", "blockType"))
                )
                if kind in {
                    "tool_use",
                    "tool_call",
                    "tool_result",
                    "function_call",
                    "function_result",
                    "image",
                    "audio",
                }:
                    continue
            text = _extract_text(item)
            if text:
                parts.append(text)
        return "".join(parts)

    if not isinstance(value, dict):
        return ""

    # Prefer explicit text/delta fields.
    for key in (
        "deltaText",
        "delta",
        "text",
        "markdown",
        "visibleText",
        "reply",
        "answer",
    ):
        item = value.get(key)
        if isinstance(item, str):
            return item

    content = value.get("content")
    if isinstance(content, (str, list, dict)):
        text = _extract_text(content)
        if text:
            return text

    message = value.get("message")
    if isinstance(message, (str, list, dict)):
        text = _extract_text(message)
        if text:
            return text

    data = value.get("data")
    if isinstance(data, (str, list, dict)):
        text = _extract_text(data)
        if text:
            return text

    return ""


def _message_role(message: Any) -> str:
    if not isinstance(message, dict):
        return ""
    return _normalize_token(
        _first(message, ("role", "author", "speaker", "sourceRole"))
    )


def _extract_reasoning(value: Any) -> str:
    parts: list[str] = []

    def walk(item: Any) -> None:
        if isinstance(item, list):
            for child in item:
                walk(child)
            return

        if not isinstance(item, dict):
            return

        kind = _normalize_token(
            _first(item, ("type", "kind", "blockType", "stream"))
        )
        if kind in {
            "reasoning",
            "thinking",
            "analysis",
            "reasoning_delta",
            "thinking_delta",
        } or item.get("isReasoning") is True:
            text = _extract_text(item)
            if text:
                parts.append(text)
            return

        for key in ("content", "message", "data", "items", "parts", "blocks"):
            child = item.get(key)
            if isinstance(child, (dict, list)):
                walk(child)

    walk(value)
    return "".join(parts)


def _history_messages(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, dict):
        messages = payload.get("messages")
        if isinstance(messages, list):
            return [item for item in messages if isinstance(item, dict)]

        for key in ("payload", "result", "data", "history"):
            if key in payload:
                found = _history_messages(payload[key])
                if found:
                    return found
    return []


def _message_fingerprint(message: dict[str, Any]) -> str:
    for key in ("id", "messageId", "message_id", "uuid"):
        value = message.get(key)
        if isinstance(value, str) and value:
            return f"{key}:{value}"
    return _canonical(message)


def _message_sequence(message: Any) -> Optional[int]:
    if not isinstance(message, dict):
        return None
    candidates = [
        message.get("seq"),
        message.get("messageSeq"),
        message.get("message_seq"),
    ]
    internal = message.get("__openclaw")
    if isinstance(internal, dict):
        candidates.extend(
            [
                internal.get("seq"),
                internal.get("messageSeq"),
                internal.get("message_seq"),
            ]
        )
    for value in candidates:
        try:
            return int(value)
        except (TypeError, ValueError):
            continue
    return None


def _new_history_messages(
    before: list[dict[str, Any]],
    after: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    before_ids = [_message_fingerprint(item) for item in before]
    after_ids = [_message_fingerprint(item) for item in after]

    common = 0
    for left, right in zip(before_ids, after_ids):
        if left != right:
            break
        common += 1

    if common == len(before_ids):
        return after[common:]

    remaining: dict[str, int] = {}
    for item in before_ids:
        remaining[item] = remaining.get(item, 0) + 1

    result: list[dict[str, Any]] = []
    for message, fingerprint in zip(after, after_ids):
        count = remaining.get(fingerprint, 0)
        if count:
            remaining[fingerprint] = count - 1
        else:
            result.append(message)
    return result


class NotebookRenderer:
    def __init__(self, options: DisplayOptions) -> None:
        self.options = options
        self._assistant_text = ""
        self._assistant_handle: Any = None
        self._assistant_segments: list[str] = []
        self._reasoning_text = ""
        self._reasoning_handle: Any = None
        self._last_plain_assistant = ""
        self._last_plain_reasoning = ""

    @property
    def assistant_text(self) -> str:
        return self._assistant_text

    @property
    def reasoning_text(self) -> str:
        return self._reasoning_text

    @property
    def assistant_segments(self) -> list[str]:
        segments = list(self._assistant_segments)
        active = self._assistant_text.strip()
        if active:
            normalized = self._comparison_text(active)
            if normalized not in {
                self._comparison_text(item)
                for item in segments
            }:
                segments.append(active)
        return segments

    @staticmethod
    def _comparison_text(text: str) -> str:
        return re.sub(r"\s+", " ", text).strip()

    def _display_markdown(self, markdown: str, handle: Any = None) -> Any:
        if display is not None and Markdown is not None:
            if handle is None:
                return display(Markdown(markdown), display_id=True)
            handle.update(Markdown(markdown))
            return handle

        print(markdown)
        return None

    @staticmethod
    def _max_overlap(left: str, right: str) -> int:
        """
        Return the longest suffix(left) that equals prefix(right).

        This handles mirrored delta streams such as:
            current = "好的，我会调用工具。"
            incoming = "，我会调用工具。"
        without appending the same phrase twice.
        """
        max_size = min(len(left), len(right))
        for size in range(max_size, 0, -1):
            if left[-size:] == right[:size]:
                return size
        return 0

    @classmethod
    def _merge(
        cls,
        current: str,
        incoming: str,
        *,
        replace: bool,
        delta: bool,
    ) -> str:
        if not incoming:
            return current
        if replace or not current:
            return incoming

        # Exact mirror.
        if incoming == current:
            return current

        # A "delta" can actually be a cumulative snapshot.
        if incoming.startswith(current):
            return incoming

        # Delayed/older cumulative snapshot.
        if current.startswith(incoming):
            return current

        # Same suffix delivered by a second event stream.
        if current.endswith(incoming):
            return current

        # Incoming snapshot already contains current text elsewhere.
        # Prefer it only when it looks like a complete cumulative message.
        if current in incoming and len(incoming) >= len(current):
            return incoming

        # Incoming is already fully represented in current.
        if incoming in current:
            return current

        overlap = cls._max_overlap(current, incoming)
        if overlap:
            return current + incoming[overlap:]

        # For both deltas and snapshots, unrelated text is a continuation of
        # the current assistant segment.
        return current + incoming

    def assistant(
        self,
        text: str,
        *,
        replace: bool = False,
        delta: bool = False,
    ) -> None:
        if not text:
            return

        merged = self._merge(
            self._assistant_text,
            text,
            replace=replace,
            delta=delta,
        )
        if merged == self._assistant_text:
            return

        self._assistant_text = merged

        # Extraction is independent of whether Notebook rendering is enabled.
        if not self.options.intermediate:
            return

        markdown = f"**Assistant · 实时**\n\n{self._assistant_text}"

        if display is not None and Markdown is not None:
            self._assistant_handle = self._display_markdown(
                markdown,
                self._assistant_handle,
            )
        elif self._assistant_text != self._last_plain_assistant:
            print(f"\n[Assistant · 实时]\n{self._assistant_text}")
            self._last_plain_assistant = self._assistant_text

    def close_assistant_segment(self) -> None:
        text = self._assistant_text.strip()
        if text:
            normalized = self._comparison_text(text)
            if normalized and normalized not in {
                self._comparison_text(item)
                for item in self._assistant_segments
            }:
                self._assistant_segments.append(text)

        self._assistant_text = ""
        self._assistant_handle = None
        self._last_plain_assistant = ""

    def reasoning(
        self,
        text: str,
        *,
        replace: bool = False,
        delta: bool = False,
    ) -> None:
        if self.options.reasoning == "off" or not text:
            return

        merged = self._merge(
            self._reasoning_text,
            text,
            replace=replace,
            delta=delta,
        )
        if merged == self._reasoning_text:
            return

        self._reasoning_text = merged

        if self.options.reasoning != "stream":
            return

        markdown = (
            "**Reasoning · 模型/Provider 公开内容**\n\n"
            f"{self._reasoning_text}"
        )

        if display is not None and Markdown is not None:
            self._reasoning_handle = self._display_markdown(
                markdown,
                self._reasoning_handle,
            )
        elif self._reasoning_text != self._last_plain_reasoning:
            print(
                "\n[Reasoning · 模型/Provider 公开内容]\n"
                f"{self._reasoning_text}"
            )
            self._last_plain_reasoning = self._reasoning_text

    def close_reasoning_segment(self) -> None:
        if (
            self.options.reasoning == "on"
            and self._reasoning_text.strip()
        ):
            print(
                "\n[Reasoning · 模型/Provider 公开内容]\n"
                f"{self._reasoning_text.strip()}"
            )
        self._reasoning_handle = None

    def tool(self, record: ToolRecord) -> None:
        # A tool boundary always closes the current assistant segment, even
        # when tool rendering is disabled. This preserves structured extraction.
        self.close_assistant_segment()

        if self.options.tools == "off":
            return

        title = f"[Tool · {record.phase}] {record.name}"
        if record.call_id:
            title += f"  ({record.call_id})"

        print(f"\n{title}")

        if self.options.tools != "full":
            return

        if record.input is not None:
            print("输入:")
            print(_render_value(record.input, self.options.max_chars))

        if record.output is not None:
            print("输出:")
            print(_render_value(record.output, self.options.max_chars))

        if record.error is not None:
            print("错误:")
            print(_render_value(record.error, self.options.max_chars))

    def raw_event(self, frame: dict[str, Any]) -> None:
        if self.options.raw_events:
            print("\n[Raw event]")
            print(_render_value(frame, self.options.max_chars))

    def already_rendered(self, text: str) -> bool:
        target = self._comparison_text(text)
        if not target:
            return True

        candidates = list(self._assistant_segments)
        if self._assistant_text.strip():
            candidates.append(self._assistant_text)

        for candidate in candidates:
            normalized = self._comparison_text(candidate)
            if target == normalized:
                return True
        return False

    def final(self, text: str) -> None:
        self.close_reasoning_segment()
        if not text.strip():
            return

        if self.options.intermediate and self.already_rendered(text):
            return

        if display is not None and Markdown is not None:
            display(Markdown(f"**Assistant · 最终回复**\n\n{text}"))
        else:
            print(f"\n[Assistant · 最终回复]\n{text}")

class RunEventCollector:
    def __init__(
        self,
        *,
        session_key: str,
        options: DisplayOptions,
    ) -> None:
        self.session_key = session_key
        self.run_id: Optional[str] = None
        self.options = options
        self.renderer = NotebookRenderer(options)
        self.events: list[dict[str, Any]] = []
        self.tools: list[ToolRecord] = []
        self.reasoning_parts: list[str] = []
        self.terminal = False
        self.terminal_status = "running"
        self.error: Any = None
        self._seen_tool_phases: set[str] = set()
        self._seen_assistant_payloads: set[str] = set()
        self._seen_reasoning_payloads: set[str] = set()
        self._assistant_source_priority = 0
        self._reasoning_source_priority = 0

    def set_run_id(self, run_id: Optional[str]) -> None:
        if run_id:
            self.run_id = run_id

    def _belongs_to_run(self, payload: Any) -> bool:
        if not isinstance(payload, dict):
            return True

        payload_run = _first(payload, ("runId", "run_id"))
        if (
            self.run_id
            and isinstance(payload_run, str)
            and payload_run
            and payload_run != self.run_id
        ):
            return False

        payload_session = _first(
            payload,
            ("sessionKey", "session_key", "key"),
        )
        if isinstance(payload_session, str) and payload_session:
            if payload_session == self.session_key:
                return True
            # Handle raw/canonical key differences such as main vs agent:main:main.
            if (
                self.session_key.endswith(f":{payload_session}")
                or payload_session.endswith(f":{self.session_key}")
            ):
                return True
            return False

        return True

    @staticmethod
    def _source_priority(source: str) -> int:
        return {
            "agent": 30,
            "chat": 20,
            "session.message": 10,
            "history": 5,
        }.get(source, 0)

    def _emit_assistant(
        self,
        text: str,
        *,
        source: str,
        replace: bool = False,
        delta: bool = False,
    ) -> None:
        if not text:
            return

        priority = self._source_priority(source)
        if priority < self._assistant_source_priority:
            return

        # A higher-quality stream becomes authoritative for the segment.
        if priority > self._assistant_source_priority:
            self._assistant_source_priority = priority

        signature = f"{replace}:{delta}:{text}"
        if signature in self._seen_assistant_payloads:
            return
        self._seen_assistant_payloads.add(signature)

        self.renderer.assistant(
            text,
            replace=replace,
            delta=delta,
        )

    def _emit_reasoning(
        self,
        text: str,
        *,
        source: str,
        replace: bool = False,
        delta: bool = False,
    ) -> None:
        if not text:
            return

        priority = self._source_priority(source)
        if priority < self._reasoning_source_priority:
            return

        if priority > self._reasoning_source_priority:
            self._reasoning_source_priority = priority

        signature = f"{replace}:{delta}:{text}"
        if signature in self._seen_reasoning_payloads:
            return
        self._seen_reasoning_payloads.add(signature)

        self.reasoning_parts.append(text)
        self.renderer.reasoning(
            text,
            replace=replace,
            delta=delta,
        )

    def _tool_from_payload(
        self,
        payload: Any,
        *,
        source_event: str,
    ) -> Optional[ToolRecord]:
        if not isinstance(payload, dict):
            return None

        data = payload.get("data")
        if isinstance(data, dict):
            merged = {**payload, **data}
        else:
            merged = payload

        tool_obj = merged.get("tool")
        if isinstance(tool_obj, dict):
            merged = {**merged, **tool_obj}

        phase = _normalize_token(
            _first(
                merged,
                (
                    "phase",
                    "status",
                    "state",
                    "event",
                    "action",
                    "type",
                ),
            )
        )

        stream = _normalize_token(payload.get("stream"))
        if stream == "tool" and not phase:
            phase = "update"

        if phase in {"tool_start", "start_tool", "started"}:
            phase = "start"
        elif phase in {
            "tool_end",
            "end_tool",
            "finished",
            "finish",
            "success",
            "succeeded",
            "complete",
            "completed",
            "done",
        }:
            phase = "end"
        elif phase in {"tool_error", "failed", "error"}:
            phase = "error"

        name = _first(
            merged,
            (
                "toolName",
                "tool_name",
                "name",
                "functionName",
                "function_name",
            ),
        )
        call_id = _first(
            merged,
            (
                "toolCallId",
                "tool_call_id",
                "callId",
                "call_id",
                "id",
            ),
        )

        tool_input = _first(
            merged,
            (
                "input",
                "arguments",
                "args",
                "parameters",
                "params",
            ),
        )
        tool_output = _first(
            merged,
            (
                "output",
                "result",
                "toolResult",
                "tool_result",
                "response",
            ),
        )
        error = _first(
            merged,
            ("error", "errorText", "errorMessage"),
        )

        if not name and not call_id:
            return None

        return ToolRecord(
            name=str(name or "unknown_tool"),
            phase=phase or "update",
            call_id=str(call_id) if call_id is not None else None,
            input=tool_input,
            output=tool_output,
            error=error,
            source_event=source_event,
        )

    def _reset_text_segment_sources(self) -> None:
        self._assistant_source_priority = 0
        self._reasoning_source_priority = 0
        self._seen_assistant_payloads.clear()
        self._seen_reasoning_payloads.clear()

    def _emit_tool(self, record: ToolRecord) -> None:
        # session.tool and agent/tool may mirror the same lifecycle event.
        phase_key = (
            f"{record.call_id or record.name}:"
            f"{record.phase}:"
            f"{_canonical(record.input)}:"
            f"{_canonical(record.output)}:"
            f"{_canonical(record.error)}"
        )
        if phase_key in self._seen_tool_phases:
            return

        self._seen_tool_phases.add(phase_key)
        self.tools.append(record)
        self.renderer.tool(record)

        # Text after a tool belongs to a new assistant segment. The same words
        # may legitimately occur again, so reset per-segment deduplication.
        self._reset_text_segment_sources()

    def _mark_terminal(self, status: str, error: Any = None) -> None:
        self.terminal = True
        self.terminal_status = status
        self.error = error

    def _handle_agent(self, payload: dict[str, Any]) -> None:
        stream = _normalize_token(payload.get("stream"))
        data = payload.get("data")
        data_dict = data if isinstance(data, dict) else {}

        if stream in {"assistant", "text", "message"}:
            delta_text = _first(data_dict, ("deltaText", "delta"))
            if isinstance(delta_text, str):
                self._emit_assistant(
                    delta_text,
                    source="agent",
                    delta=True,
                )
            else:
                text = _extract_text(data)
                if text:
                    self._emit_assistant(
                        text,
                        source="agent",
                        replace=bool(data_dict.get("replace")),
                        delta=False,
                    )
            return

        if stream in {"reasoning", "thinking", "analysis"}:
            delta_text = _first(data_dict, ("deltaText", "delta"))
            if isinstance(delta_text, str):
                self._emit_reasoning(
                    delta_text,
                    source="agent",
                    delta=True,
                )
            else:
                text = _extract_text(data)
                if text:
                    self._emit_reasoning(
                        text,
                        source="agent",
                        replace=bool(data_dict.get("replace")),
                        delta=False,
                    )
            return

        if stream == "tool":
            record = self._tool_from_payload(
                payload,
                source_event="agent",
            )
            if record:
                self._emit_tool(record)
            return

        if stream == "lifecycle":
            phase = _normalize_token(
                _first(data_dict, ("phase", "status", "state"))
            )
            if phase in TERMINAL_PHASES:
                error = _first(data_dict, ("error", "message", "reason"))
                self._mark_terminal(phase, error)
            return

        if stream == "error":
            self._mark_terminal(
                "error",
                _first(data_dict, ("error", "message", "reason")) or data,
            )

    def _handle_chat(self, payload: dict[str, Any]) -> None:
        state = _normalize_token(
            _first(payload, ("state", "status", "phase"))
        )

        delta_text = payload.get("deltaText")
        if isinstance(delta_text, str):
            self._emit_assistant(
                delta_text,
                source="chat",
                replace=bool(payload.get("replace")),
                delta=not bool(payload.get("replace")),
            )
        else:
            message = payload.get("message")
            role = _message_role(message)
            if not role or role in {"assistant", "model"}:
                text = _extract_text(message)
                if text:
                    self._emit_assistant(
                        text,
                        source="chat",
                        replace=bool(payload.get("replace")),
                        delta=False,
                    )

        reasoning = _extract_reasoning(payload)
        if reasoning:
            self._emit_reasoning(
                reasoning,
                source="chat",
            )

        if state in TERMINAL_PHASES:
            self._mark_terminal(
                state,
                _first(payload, ("error", "reason")),
            )

    def _handle_session_message(self, payload: dict[str, Any]) -> None:
        message = payload.get("message")
        if not isinstance(message, dict):
            message = payload

        # Durable session.message events frequently mirror the complete
        # assistant transcript, including formatted tool-result summaries.
        # Displaying those alongside agent/chat deltas causes duplication.
        # We therefore use session.message for reasoning/tool extraction only;
        # the final durable assistant text is still read from chat.history.
        reasoning = _extract_reasoning(message)
        if reasoning:
            self._emit_reasoning(
                reasoning,
                source="session.message",
            )

        content = message.get("content")
        blocks = content if isinstance(content, list) else []
        for block in blocks:
            if not isinstance(block, dict):
                continue
            kind = _normalize_token(
                _first(block, ("type", "kind", "blockType"))
            )
            if kind in {
                "tool_use",
                "tool_call",
                "function_call",
                "tool_result",
                "function_result",
            }:
                record = self._tool_from_payload(
                    block,
                    source_event="session.message",
                )
                if record:
                    if "result" in kind:
                        record.phase = "end"
                        if record.output is None:
                            record.output = _first(
                                block,
                                ("content", "text"),
                            )
                    else:
                        record.phase = "start"
                    self._emit_tool(record)

    def _handle_session_operation(self, payload: dict[str, Any]) -> None:
        phase = _normalize_token(
            _first(payload, ("phase", "status", "state"))
        )
        if phase in TERMINAL_PHASES:
            self._mark_terminal(
                phase,
                _first(payload, ("error", "reason", "message")),
            )

    def handle(self, frame: dict[str, Any]) -> None:
        if frame.get("type") != "event":
            return

        event = str(frame.get("event") or "")
        payload = frame.get("payload")
        if not isinstance(payload, dict):
            payload = {"value": payload}

        if not self._belongs_to_run(payload):
            return

        self.events.append(frame)
        self.renderer.raw_event(frame)

        if event == "agent":
            self._handle_agent(payload)
        elif event == "chat":
            self._handle_chat(payload)
        elif event == "session.message":
            self._handle_session_message(payload)
        elif event == "session.tool":
            record = self._tool_from_payload(
                payload,
                source_event="session.tool",
            )
            if record:
                self._emit_tool(record)
        elif event == "session.operation":
            self._handle_session_operation(payload)


class OpenClawLiveClient:
    """
    OpenClaw Gateway WebSocket client usable from notebooks or ordinary Python.

    What it can display:
    - live assistant messages/deltas
    - structured tool lifecycle events and available input/output
    - reasoning blocks explicitly emitted by the model/provider/Gateway

    It cannot expose hidden private chain-of-thought that the provider does not
    publish as an event.
    """

    def __init__(
        self,
        *,
        agent: str = "main",
        session_key: Optional[str] = None,
        session_name: Optional[str] = None,
        gateway_url: Optional[str] = None,
        token: Optional[str] = None,
        password: Optional[str] = None,
        openclaw_bin: str = "openclaw",
        cwd: Optional[str | Path] = None,
        save_dir: str | Path = ".openclaw_notebook_live",
        show_intermediate: bool = True,
        show_tools: ToolDisplay = "full",
        show_reasoning: ReasoningDisplay = "off",
        show_raw_events: bool = False,
        max_display_chars: int = 6000,
        verify_tls: bool = True,
        connect_timeout: int = 15,
        protocol_versions: tuple[int, ...] = (4,),
        prompt_on_auth_failure: bool = True,
        use_device_identity: bool = True,
        device_display_name: str = "OpenClaw Notebook",
        device_family: str = "desktop",
        requested_scopes: tuple[str, ...] = (
            "operator.read",
            "operator.write",
        ),
        prefer_device_token: bool = True,
        auto_approve_pairing: bool = True,
        max_auto_pairing_attempts: int = 2,
        restore_last_session: bool = True,
        auto_create_on_use: bool = True,
        discover_gateway_labels: bool = True,
        migrate_legacy_state: bool = True,
        persist_active_session: bool = True,
        identity_dir: Optional[str | Path] = None,
        gateway_rpc_retries: int = 2,
        gateway_rpc_retry_backoff: float = 0.5,
        bypass_proxy_for_loopback: bool = True,
    ) -> None:
        self.agent = agent
        self.session_key = session_key
        self.session_name = session_name
        self.gateway_url = gateway_url
        self.token = token
        self.password = password
        self.openclaw_bin = openclaw_bin
        self.cwd = Path(cwd).resolve() if cwd else None
        self.verify_tls = verify_tls
        self.connect_timeout = connect_timeout
        self.protocol_versions = protocol_versions or (4,)
        self.prompt_on_auth_failure = prompt_on_auth_failure
        self.use_device_identity = use_device_identity
        self.device_display_name = device_display_name.strip() or "OpenClaw Notebook"
        self.device_family = device_family.strip().lower() or "desktop"
        self.requested_scopes = tuple(dict.fromkeys(requested_scopes))
        self.prefer_device_token = prefer_device_token
        self.auto_approve_pairing = auto_approve_pairing
        self.max_auto_pairing_attempts = max(0, int(max_auto_pairing_attempts))
        self.restore_last_session = restore_last_session
        self.auto_create_on_use = auto_create_on_use
        self.discover_gateway_labels = discover_gateway_labels
        self.migrate_legacy_state = migrate_legacy_state
        self.persist_active_session = bool(persist_active_session)
        self.identity_dir = Path(identity_dir).expanduser().resolve() if identity_dir else None
        self.gateway_rpc_retries = max(0, int(gateway_rpc_retries))
        self.gateway_rpc_retry_backoff = max(0.0, float(gateway_rpc_retry_backoff))
        self.bypass_proxy_for_loopback = bool(bypass_proxy_for_loopback)
        self._gateway_reconnect_total = 0
        self._gateway_transport = "unresolved"
        self._auth_source = "unresolved"
        self._active_auth: dict[str, str] = {}
        self._signature_token: Optional[str] = None

        self.display_options = DisplayOptions(
            intermediate=show_intermediate,
            tools=show_tools,
            reasoning=show_reasoning,
            raw_events=show_raw_events,
            max_chars=max_display_chars,
        )
        self.display_options.validate()

        self.save_dir = Path(save_dir).expanduser()
        if not self.save_dir.is_absolute():
            root = self.cwd or Path.cwd()
            self.save_dir = (root / self.save_dir).resolve()

        if self.migrate_legacy_state:
            self._migrate_legacy_state(self.save_dir)

        self.save_dir.mkdir(parents=True, exist_ok=True)
        self.event_dir = self.save_dir / "events"
        self.event_dir.mkdir(parents=True, exist_ok=True)
        self.turn_dir = self.save_dir / "turns"
        self.turn_dir.mkdir(parents=True, exist_ok=True)
        self.turn_index_path = self.save_dir / "turns.jsonl"
        self.catalog_path = self.save_dir / "sessions.json"
        self.active_session_path = self.save_dir / "active_session.json"
        identity_root = self.identity_dir or self.save_dir
        identity_root.mkdir(parents=True, exist_ok=True)
        self.identity_path = identity_root / "device_identity.json"
        self.device_tokens_path = identity_root / "device_tokens.json"

        self._catalog = self._load_catalog()
        self.device_identity = (
            self._load_or_create_device_identity()
            if self.use_device_identity
            else None
        )

        # Explicit constructor values win. Otherwise restore the last active
        # name/key from disk so restarting the Notebook resumes the same
        # conversation.
        if self.session_key:
            resolved_name = (
                self.session_name
                or self._name_for_key(self.session_key)
            )
            self.session_name = resolved_name
            if resolved_name:
                self._remember_session(
                    resolved_name,
                    self.session_key,
                    preserve_previous=False,
                )
                self._save_active_session(
                    resolved_name,
                    self.session_key,
                )
        elif self.session_name and self.session_name in self._catalog:
            self.session_key = str(
                self._catalog[self.session_name]["key"]
            )
            self._save_active_session(
                self.session_name,
                self.session_key,
            )
        elif self.restore_last_session:
            active = self._load_active_session()
            active_name = (
                str(active.get("name") or "").strip()
                if isinstance(active, dict)
                else ""
            )
            active_key = (
                str(active.get("key") or "").strip()
                if isinstance(active, dict)
                else ""
            )

            if active_name in self._catalog:
                catalog_key = str(
                    self._catalog[active_name].get("key") or ""
                ).strip()
                if catalog_key:
                    self.session_name = active_name
                    self.session_key = catalog_key
            elif active_key:
                self.session_key = active_key
                self.session_name = self._name_for_key(active_key)

        self._ws: Any = None
        self._connected = False
        self._protocol: Optional[int] = None
        self._hello: Optional[dict[str, Any]] = None
        self._methods: set[str] = set()
        self._events: set[str] = set()
        self._subscribed_session: Optional[str] = None
        self._negotiated_scopes: tuple[str, ...] = ()
        self._pending_session_label: Optional[str] = None

    # ------------------------------------------------------------------
    # Public display/session controls
    # ------------------------------------------------------------------

    def set_display(
        self,
        *,
        intermediate: Optional[bool] = None,
        tools: Optional[ToolDisplay] = None,
        reasoning: Optional[ReasoningDisplay] = None,
        raw_events: Optional[bool] = None,
        max_chars: Optional[int] = None,
    ) -> DisplayOptions:
        if intermediate is not None:
            self.display_options.intermediate = intermediate
        if tools is not None:
            self.display_options.tools = tools
        if reasoning is not None:
            self.display_options.reasoning = reasoning
        if raw_events is not None:
            self.display_options.raw_events = raw_events
        if max_chars is not None:
            self.display_options.max_chars = max_chars
        self.display_options.validate()
        return self.display_options

    @staticmethod
    def _looks_like_session_key(value: str) -> bool:
        return (
            value.startswith("agent:")
            or value.startswith("session:")
            or value.startswith("py-")
        )

    def _reload_catalog(self) -> None:
        """Reload the on-disk name index before a session lookup."""
        self._catalog = self._load_catalog()

    def _activate_session(
        self,
        *,
        name: Optional[str],
        key: str,
    ) -> str:
        key = key.strip()
        if not key:
            raise ValueError("session key 不能为空")

        self.session_key = key
        self.session_name = name.strip() if isinstance(name, str) else None
        self._subscribed_session = None
        self._pending_session_label = None

        if self.session_name:
            self._touch_session(self.session_name, key)
            self._save_active_session(self.session_name, key)
        else:
            self._save_active_session(None, key)

        return key

    def _discover_session_by_label(
        self,
        name: str,
    ) -> Optional[str]:
        if not self.discover_gateway_labels:
            return None

        try:
            rows = self.list_sessions(limit=500)
        except Exception:
            return None

        matches = [
            row
            for row in rows
            if str(row.get("label") or "").strip() == name
            or str(row.get("local_name") or "").strip() == name
        ]
        if not matches:
            return None

        # sessions.list is commonly newest-first. Sort defensively so repeated
        # labels resolve to the most recently updated Gateway session.
        matches.sort(
            key=lambda row: str(row.get("updated_at") or ""),
            reverse=True,
        )
        key = str(matches[0].get("key") or "").strip()
        return key or None

    def use_session(self, name_or_key: str) -> str:
        """
        Switch to a session.

        Semantics:
        - known name -> reuse its saved key
        - unknown name -> create a new session with that name
        - explicit session key -> use that exact key
        """
        value = name_or_key.strip()
        if not value:
            raise ValueError("session 名称或 key 不能为空")

        self._reload_catalog()

        if value in self._catalog:
            key = str(self._catalog[value].get("key") or "").strip()
            if not key:
                raise OpenClawLiveError(
                    f"本地索引中的 session `{value}` 没有有效 key"
                )
            return self._activate_session(name=value, key=key)

        if self._looks_like_session_key(value):
            return self._activate_session(
                name=self._name_for_key(value),
                key=value,
            )

        discovered_key = self._discover_session_by_label(value)
        if discovered_key:
            self._remember_session(
                value,
                discovered_key,
                preserve_previous=False,
            )
            return self._activate_session(
                name=value,
                key=discovered_key,
            )

        if self.auto_create_on_use:
            return self.new_session(value)

        raise KeyError(
            f"没有找到名为 `{value}` 的 session；"
            "请使用 new_session(name) 创建"
        )

    @staticmethod
    def _session_slug(name: str) -> str:
        slug = re.sub(r"[^A-Za-z0-9]+", "-", name).strip("-").lower()
        if slug:
            return slug[:28]
        digest = hashlib.sha1(name.encode("utf-8")).hexdigest()[:10]
        return f"session-{digest}"

    def session_info(self) -> dict[str, Any]:
        return {
            "name": self.session_name,
            "key": self.session_key,
            "label_pending": self._pending_session_label,
            "state_dir": str(self.save_dir),
            "restored": bool(
                self.session_name
                and self.session_name in self._catalog
                and self._catalog[self.session_name].get("key")
                == self.session_key
            ),
        }

    def new_session(self, name: str) -> str:
        """Create a real Gateway Session and bind ``name`` to its key.

        Current OpenClaw gateways expose ``sessions.create``.  A create error
        is never converted into a synthetic local key: doing that would make
        the caller believe a new physical Session exists while the
        Gateway continues to use an older Session with the same label.
        """
        name = name.strip()
        if not name:
            raise ValueError("新 session 的 name 不能为空")

        self.connect()
        self._reload_catalog()

        create_supported = not self._methods or "sessions.create" in self._methods
        if not create_supported:
            raise OpenClawLiveError(
                "当前 Gateway 没有公开 sessions.create；"
                "不能用本地伪 key 代替真实 OpenClaw Session。"
            )

        errors: list[Exception] = []
        key: Optional[str] = None
        # v2026.6.x accepts agentId + label; some compatible deployments infer
        # the default agent and accept label only.  The obsolete `agent` field
        # is deliberately not sent.
        for params in (
            {"agentId": self.agent, "label": name},
            {"label": name},
        ):
            try:
                response = self.rpc("sessions.create", params)
                key = _find_string(
                    response,
                    ("key", "sessionKey", "session_key"),
                )
                if key:
                    break
                errors.append(
                    OpenClawLiveError(
                        "sessions.create 成功返回，但响应中没有 session key"
                    )
                )
            except GatewayRPCError as exc:
                errors.append(exc)

        if not key:
            if errors:
                raise errors[-1]
            raise OpenClawLiveError("sessions.create 未能创建物理 Session")

        self._remember_session(
            name,
            key,
            preserve_previous=False,
        )
        self._activate_session(name=name, key=key)
        # sessions.create already persisted the label.  Do not call
        # sessions.patch here: patch is admin-scoped and is unnecessary.
        self._pending_session_label = None
        return key

    def validate_session_binding(
        self,
        key: str,
        *,
        expected_label: str,
        expected_agent: Optional[str] = None,
        visibility_attempts: int = 5,
        visibility_delay: float = 0.2,
    ) -> dict[str, Any]:
        """Strongly verify a newly created physical Gateway Session.

        No chat message is sent here. A caller may only publish the key into
        its registry after this method confirms that the exact non-main Session
        exists under the expected label/agent and is active in this client.
        """

        requested_key = str(key or "").strip()
        label = str(expected_label or "").strip()
        agent = str(expected_agent or self.agent or "").strip()
        checks: dict[str, Any] = {
            "requested_key": requested_key,
            "expected_label": label,
            "expected_agent": agent,
            "is_main": _session_key_is_main(requested_key),
            "describe_confirmed": False,
            "list_confirmed": False,
            "label_confirmed": False,
            "agent_confirmed": False,
            "activated": False,
            "errors": [],
        }
        if not requested_key or checks["is_main"]:
            checks["ok"] = False
            checks["reason"] = "missing_or_main_session_key"
            return checks

        self.connect()
        describe_response: Any = None
        for params in ({"key": requested_key}, {"sessionKey": requested_key}):
            try:
                describe_response = self.rpc("sessions.describe", params)
                record = _session_record_for_key(describe_response, requested_key)
                if record is not None:
                    checks["describe_confirmed"] = True
                    described_label = str(
                        _first(record, ("label", "displayName", "subject", "name")) or ""
                    ).strip()
                    described_agent = str(
                        _first(record, ("agentId", "agent_id", "agent"))
                        or _session_agent_from_key(requested_key)
                        or ""
                    ).strip()
                    described_session_id = str(
                        _first(record, ("sessionId", "session_id", "id")) or ""
                    ).strip()
                    checks.update(
                        {
                            "described_label": described_label or None,
                            "described_agent": described_agent or None,
                            "session_id": described_session_id or None,
                        }
                    )
                    if described_label:
                        checks["label_confirmed"] = described_label == label
                    if described_agent:
                        checks["agent_confirmed"] = not agent or described_agent == agent
                    break
            except Exception as exc:
                checks["errors"].append(f"sessions.describe:{type(exc).__name__}:{exc}")

        listed_row: Optional[dict[str, Any]] = None
        for attempt in range(max(1, int(visibility_attempts))):
            try:
                rows = self.list_sessions(limit=500)
                listed_row = next((row for row in rows if str(row.get("key") or "") == requested_key), None)
                if listed_row is not None:
                    checks["list_confirmed"] = True
                    listed_label = str(listed_row.get("label") or "").strip()
                    listed_agent = str(
                        listed_row.get("agent_id")
                        or _session_agent_from_key(requested_key)
                        or ""
                    ).strip()
                    checks["listed_label"] = listed_label or None
                    checks["listed_agent"] = listed_agent or None
                    checks["listed_session_id"] = listed_row.get("session_id")
                    if listed_label:
                        checks["label_confirmed"] = listed_label == label
                    if listed_agent:
                        checks["agent_confirmed"] = not agent or listed_agent == agent
                    break
            except Exception as exc:
                checks["errors"].append(f"sessions.list:{type(exc).__name__}:{exc}")
            if attempt + 1 < max(1, int(visibility_attempts)):
                time.sleep(max(0.0, float(visibility_delay)))

        parsed_agent = _session_agent_from_key(requested_key)
        if parsed_agent:
            checks["agent_confirmed"] = not agent or parsed_agent == agent
        # At least one authoritative Gateway view must expose the exact key.
        exact_confirmed = bool(checks["describe_confirmed"] or checks["list_confirmed"] )
        if not checks["label_confirmed"] and label:
            # A matching list row is the strongest label evidence. Describe is
            # accepted when the deployment omits sessions.list visibility briefly.
            described_label = str(checks.get("described_label") or "")
            checks["label_confirmed"] = bool(described_label and described_label == label)

        self._activate_session(name=label, key=requested_key)
        checks["activated"] = self.session_key == requested_key and self.session_name == label
        checks["ok"] = bool(
            exact_confirmed
            and checks["label_confirmed"]
            and checks["agent_confirmed"]
            and checks["activated"]
            and not checks["is_main"]
        )
        if checks["ok"]:
            checks["reason"] = "session_binding_verified"
        else:
            failed = [
                name
                for name in ("describe_confirmed", "list_confirmed", "label_confirmed", "agent_confirmed", "activated")
                if not checks.get(name)
            ]
            checks["reason"] = "session_binding_mismatch:" + ",".join(failed)
        return checks

    def session_versions(
        self,
        name: str,
    ) -> list[dict[str, Any]]:
        """
        Return current and previous keys recorded for a reused name.
        """
        self._reload_catalog()
        item = self._catalog.get(name)
        if not isinstance(item, dict):
            return []

        rows = [
            {
                "name": name,
                "key": item.get("key"),
                "current_for_name": True,
                "created_at": item.get("created_at"),
                "updated_at": item.get("updated_at"),
            }
        ]

        previous = item.get("previous_keys")
        if isinstance(previous, list):
            for old in previous:
                if isinstance(old, dict):
                    rows.append(
                        {
                            "name": name,
                            "key": old.get("key"),
                            "current_for_name": False,
                            "created_at": old.get("created_at"),
                            "updated_at": old.get("replaced_at"),
                        }
                    )
        return rows

    def _sync_pending_session_label(self) -> None:
        label = self._pending_session_label
        if not label or not self.session_key:
            return

        try:
            self.rename_session(label)
        except (GatewayRPCError, OpenClawLiveError):
            # Keep it pending; a later ask can retry after session materializes.
            self._pending_session_label = label

    def rename_session(self, name: str) -> str:
        if not self.session_key:
            raise ValueError("当前没有 session")
        name = name.strip()
        if not name:
            raise ValueError("名称不能为空")

        self.connect()
        errors: list[Exception] = []
        for params in (
            {"key": self.session_key, "label": name},
            {"sessionKey": self.session_key, "label": name},
        ):
            try:
                self.rpc("sessions.patch", params)
                old_name = self.session_name
                self.session_name = name
                self._remember_session(
                    name,
                    self.session_key,
                    preserve_previous=False,
                )
                if old_name and old_name != name:
                    self._catalog.pop(old_name, None)
                    self._save_catalog()
                self._save_active_session(
                    name,
                    self.session_key,
                )
                if self._pending_session_label == name:
                    self._pending_session_label = None
                return name
            except GatewayRPCError as exc:
                errors.append(exc)

        raise errors[-1]

    def local_sessions(self) -> list[dict[str, Any]]:
        self._reload_catalog()
        rows: list[dict[str, Any]] = []
        for name, item in self._catalog.items():
            previous = item.get("previous_keys")
            rows.append(
                {
                    "name": name,
                    "key": item.get("key"),
                    "created_at": item.get("created_at"),
                    "updated_at": item.get("updated_at"),
                    "last_used_at": item.get("last_used_at"),
                    "previous_count": (
                        len(previous)
                        if isinstance(previous, list)
                        else 0
                    ),
                    "current": (
                        item.get("key") == self.session_key
                        and name == self.session_name
                    ),
                }
            )
        return sorted(
            rows,
            key=lambda item: str(
                item.get("last_used_at")
                or item.get("updated_at")
                or ""
            ),
            reverse=True,
        )

    def list_sessions(self, limit: int = 100) -> list[dict[str, Any]]:
        self.connect()
        response = self.rpc("sessions.list", {"limit": limit})
        sessions = (
            response
            if isinstance(response, list)
            else response.get("sessions", [])
            if isinstance(response, dict)
            else []
        )

        result: list[dict[str, Any]] = []
        for item in sessions:
            if not isinstance(item, dict):
                continue
            key = str(item.get("key") or item.get("sessionKey") or "")
            result.append(
                {
                    "label": item.get("label")
                    or item.get("displayName")
                    or item.get("subject"),
                    "local_name": self._name_for_key(key),
                    "key": key,
                    "updated_at": item.get("updatedAt")
                    or item.get("updated_at"),
                    "model": item.get("model")
                    or item.get("modelOverride"),
                    "agent_id": item.get("agentId") or item.get("agent_id") or _session_agent_from_key(key),
                    "session_id": item.get("sessionId") or item.get("session_id") or item.get("id"),
                    "current": key == self.session_key,
                }
            )
        return result

    def gateway_scopes(self) -> tuple[str, ...]:
        """Return the scopes negotiated by the current Gateway connection."""
        self.connect()
        return tuple(self._negotiated_scopes)

    def cancel_gateway_tasks(self, session_key: str) -> list[dict[str, Any]]:
        """Cancel queued/running Gateway task-ledger entries for one Session."""
        key = str(session_key or "").strip()
        if not key:
            raise ValueError("session_key is required")
        self.connect()
        if self._methods and "tasks.list" not in self._methods:
            return []
        response = None
        errors: list[Exception] = []
        for params in (
            {"key": key, "limit": 500},
            {"sessionKey": key, "limit": 500},
        ):
            try:
                response = self.rpc("tasks.list", params, timeout=30)
                break
            except GatewayRPCError as exc:
                errors.append(exc)
        if response is None:
            if errors:
                raise errors[-1]
            return []
        tasks = (
            response.get("tasks", [])
            if isinstance(response, dict)
            else response if isinstance(response, list) else []
        )
        outcomes: list[dict[str, Any]] = []
        for row in tasks:
            if not isinstance(row, dict):
                continue
            task_id = str(row.get("id") or row.get("taskId") or "").strip()
            status = str(row.get("status") or "").strip().lower()
            if not task_id or status not in {"queued", "running"}:
                continue
            try:
                result = self.rpc(
                    "tasks.cancel",
                    {
                        "taskId": task_id,
                        "reason": "Session deleted by ORCA maintenance",
                    },
                    timeout=30,
                )
                outcomes.append({"task_id": task_id, "status": "cancelled", "result": result})
            except Exception as exc:
                outcomes.append(
                    {
                        "task_id": task_id,
                        "status": "cancel_failed",
                        "error_type": type(exc).__name__,
                        "error": str(exc),
                    }
                )
        return outcomes

    def _forget_session_key(self, session_key: str) -> None:
        key = str(session_key or "").strip()
        if not key:
            return
        self._reload_catalog()
        changed = False
        for name in list(self._catalog):
            item = self._catalog.get(name)
            if not isinstance(item, dict):
                continue
            if str(item.get("key") or "") == key:
                del self._catalog[name]
                changed = True
                continue
            previous = item.get("previous_keys")
            if isinstance(previous, list):
                filtered = [
                    row for row in previous
                    if not isinstance(row, dict)
                    or str(row.get("key") or "") != key
                ]
                if len(filtered) != len(previous):
                    item["previous_keys"] = filtered
                    self._catalog[name] = item
                    changed = True
        if changed:
            self._save_catalog()
        if self.session_key == key:
            self.session_key = None
            self.session_name = None
            self._pending_session_label = None
            self._subscribed_session = None

    def _purge_deleted_session_files(
        self,
        session_row: Any,
        delete_response: Any,
    ) -> list[str]:
        """Remove transcript archives returned by sessions.delete on local Gateway."""
        candidates: set[Path] = set()

        def walk(value: Any) -> None:
            if isinstance(value, dict):
                for key, item in value.items():
                    if key in {"archived", "archive", "archivePath", "sessionFile", "transcriptPath"} and isinstance(item, str):
                        candidates.add(Path(item).expanduser())
                    walk(item)
            elif isinstance(value, list):
                for item in value:
                    walk(item)

        walk(session_row)
        walk(delete_response)
        removed: list[str] = []
        openclaw_home = Path(os.environ.get("OPENCLAW_HOME") or (Path.home() / ".openclaw")).expanduser().resolve()
        for candidate in sorted(candidates):
            try:
                resolved = candidate.resolve()
            except Exception:
                continue
            try:
                resolved.relative_to(openclaw_home)
            except ValueError:
                continue
            if resolved.is_file():
                resolved.unlink()
                removed.append(str(resolved))
        return removed

    def delete_session(
        self,
        session_key: Optional[str] = None,
        *,
        delete_transcript: bool = True,
        purge_archived_transcript: bool = True,
        cancel_tasks: bool = True,
    ) -> dict[str, Any]:
        """Abort, cancel task-ledger work, and delete one physical Session.

        ``sessions.delete`` is admin-scoped.  Callers performing destructive
        Session maintenance must connect with a shared loopback Gateway token
        and request ``operator.admin``; a limited paired-device token is not
        silently accepted for this operation.
        """
        key = str(session_key or self.session_key or "").strip()
        if not key:
            raise ValueError("session_key is required")
        self.connect()
        granted = set(self._negotiated_scopes)
        if "operator.admin" not in granted:
            raise SessionDeletionError(
                "删除 OpenClaw Session 需要 operator.admin。"
                f"当前权限: {sorted(granted)}；auth source: {self._auth_source}。"
                "请使用本机 Gateway shared token，并让维护客户端优先使用 shared token。"
            )
        if self._methods and "sessions.delete" not in self._methods:
            raise SessionDeletionError("当前 Gateway 不支持 sessions.delete")

        session_row: Any = {}
        if not self._methods or "sessions.get" in self._methods:
            try:
                session_row = self.rpc("sessions.get", {"key": key}, timeout=30)
            except Exception:
                session_row = {}

        task_outcomes = self.cancel_gateway_tasks(key) if cancel_tasks else []
        try:
            self.rpc("sessions.abort", {"key": key}, timeout=30)
        except Exception:
            # No active run is a normal deletion case.
            pass
        if self._subscribed_session == key:
            try:
                self.rpc("sessions.messages.unsubscribe", {"key": key}, timeout=20)
            except Exception:
                pass
            self._subscribed_session = None

        response = self.rpc(
            "sessions.delete",
            {"key": key, "deleteTranscript": bool(delete_transcript)},
            timeout=60,
        )
        purged_files = (
            self._purge_deleted_session_files(session_row, response)
            if delete_transcript and purge_archived_transcript
            else []
        )
        self._forget_session_key(key)
        return {
            "session_key": key,
            "deleted": True,
            "task_outcomes": task_outcomes,
            "gateway_response": response,
            "purged_files": purged_files,
        }

    def delete_sessions_by_label(
        self,
        label: str,
        *,
        purge_archived_transcript: bool = True,
    ) -> list[dict[str, Any]]:
        clean = str(label or "").strip()
        if not clean:
            raise ValueError("label is required")
        matches = [
            row for row in self.list_sessions(limit=500)
            if str(row.get("label") or "").strip() == clean
        ]
        return [
            self.delete_session(
                str(row.get("key") or ""),
                delete_transcript=True,
                purge_archived_transcript=purge_archived_transcript,
            )
            for row in matches
            if str(row.get("key") or "").strip()
        ]

    # ------------------------------------------------------------------
    # Connection and RPC
    # ------------------------------------------------------------------

    def connect(self) -> dict[str, Any]:
        if self._connected and self._ws is not None:
            return self._hello or {}

        url = self._resolve_gateway_url()
        shared_auth = self._resolve_auth()

        if not shared_auth and self.prompt_on_auth_failure:
            secret = getpass.getpass(
                "OpenClaw Gateway token（隐藏输入，不会显示）: "
            ).strip()
            if secret:
                self.token = secret
                shared_auth = {"token": secret}
                self._auth_source = "interactive prompt"

        stored_device_auth = self._load_device_auth_token()
        attempts: list[tuple[dict[str, str], str]] = []

        if self.prefer_device_token and stored_device_auth:
            device_token = self._usable_secret(stored_device_auth.get("token"))
            if device_token:
                attempts.append(
                    (
                        {
                            "token": device_token,
                            "deviceToken": device_token,
                        },
                        "stored paired-device token",
                    )
                )

        if shared_auth:
            attempts.append((shared_auth, self._auth_source))

        if not attempts:
            attempts.append(({}, "no shared auth"))

        last_error: Optional[Exception] = None
        auto_pairing_attempts = 0

        for protocol in self.protocol_versions:
            for initial_auth, auth_source in attempts:
                auth = dict(initial_auth)
                prompted = auth_source.startswith("interactive")

                while True:
                    try:
                        self._active_auth = auth
                        self._signature_token = (
                            auth.get("token")
                            or auth.get("bootstrapToken")
                        )
                        self._auth_source = auth_source

                        hello = self._connect_protocol(url, auth, protocol)
                        self._protocol = protocol
                        self._hello = hello

                        features = hello.get("features", {})
                        if isinstance(features, dict):
                            self._methods = set(features.get("methods") or [])
                            self._events = set(features.get("events") or [])

                        auth_info = hello.get("auth")
                        if isinstance(auth_info, dict):
                            scopes = auth_info.get("scopes")
                            if isinstance(scopes, list):
                                self._negotiated_scopes = tuple(
                                    str(item) for item in scopes
                                )

                            issued_token = self._usable_secret(
                                auth_info.get("deviceToken")
                            )
                            if issued_token and self.device_identity:
                                self._store_device_auth_token(
                                    token=issued_token,
                                    scopes=list(self._negotiated_scopes),
                                )

                        self._connected = True
                        self._require_scopes()
                        return hello

                    except PairingRequiredError as exc:
                        self.close()

                        if (
                            self.auto_approve_pairing
                            and self._is_loopback_gateway(url)
                            and auto_pairing_attempts
                            < self.max_auto_pairing_attempts
                        ):
                            auto_pairing_attempts += 1
                            request_id = exc.request_id

                            if not request_id:
                                status = self.pairing_status()
                                request_id = self._find_pending_request_id(
                                    status
                                )

                            if not request_id:
                                raise PairingRequiredError(
                                    "Gateway 要求配对，但没有找到可批准的 "
                                    "pending requestId。",
                                    device_id=exc.device_id,
                                    details=exc.details,
                                ) from exc

                            self._approve_pairing_request_cli(request_id)

                            # The exact pending request has now been approved.
                            # Retry the same protocol/auth with the same persisted
                            # Ed25519 identity; the Gateway should issue a
                            # device token and approved scopes.
                            time.sleep(0.2)
                            continue

                        raise

                    except Exception as exc:
                        last_error = exc
                        error_code = self._connect_error_code(exc)
                        self.close()

                        if error_code == "PROTOCOL_MISMATCH":
                            break

                        # A cached device token can become stale. Clear only the
                        # cached token, then continue to the shared-auth attempt.
                        if (
                            auth_source == "stored paired-device token"
                            and error_code
                            in {
                                "AUTH_DEVICE_TOKEN_MISMATCH",
                                "AUTH_SCOPE_MISMATCH",
                            }
                        ):
                            self._clear_device_auth_token()
                            break

                        if (
                            self._is_auth_failure(exc)
                            and self.prompt_on_auth_failure
                            and not prompted
                            and auth_source != "stored paired-device token"
                        ):
                            secret = getpass.getpass(
                                "Gateway 拒绝了当前 token。请粘贴新的 "
                                "Gateway token（隐藏输入）: "
                            ).strip()
                            prompted = True
                            if secret:
                                self.token = secret
                                auth = {"token": secret}
                                auth_source = "interactive retry"
                                continue

                        raise OpenClawLiveError(
                            self._format_connect_error(
                                url=url,
                                protocol=protocol,
                                error=exc,
                            )
                        ) from exc

        raise OpenClawLiveError(
            "无法连接 OpenClaw Gateway。\n"
            f"URL: {url}\n"
            f"尝试协议: {self.protocol_versions}\n"
            f"最后错误: {last_error}"
        ) from last_error

    def _require_scopes(self) -> None:
        granted = set(self._negotiated_scopes)
        requested = set(self.requested_scopes)

        if "operator.admin" in granted:
            return
        if "operator.write" in granted:
            # operator.write also satisfies read in OpenClaw's scope model.
            return
        if requested.issubset(granted):
            return

        self.close()
        device_id = (
            self.device_identity.device_id
            if self.device_identity
            else "none"
        )
        raise ScopeNegotiationError(
            "Gateway 已完成鉴权，但没有授予 Notebook 所需权限。\n"
            f"请求: {sorted(requested)}\n"
            f"实际: {sorted(granted)}\n"
            f"deviceId: {device_id}\n\n"
            "请批准这个设备后重连：\n"
            "  openclaw devices list\n"
            "  openclaw devices approve <requestId>\n\n"
            "也可以在 Notebook 中运行：claw.approve_pairing()"
        )

    @staticmethod
    def _is_loopback_gateway(url: str) -> bool:
        lowered = url.strip().lower()
        return (
            lowered.startswith("ws://127.0.0.1")
            or lowered.startswith("wss://127.0.0.1")
            or lowered.startswith("ws://localhost")
            or lowered.startswith("wss://localhost")
            or lowered.startswith("ws://[::1]")
            or lowered.startswith("wss://[::1]")
        )

    @staticmethod
    def _connect_error_code(exc: Exception) -> str:
        if isinstance(exc, GatewayRPCError):
            error = exc.error
            if isinstance(error, dict):
                details = error.get("details")
                if isinstance(details, dict):
                    code = details.get("code")
                    if isinstance(code, str):
                        return code.upper()
                code = error.get("code")
                if isinstance(code, str):
                    return code.upper()
        return ""

    @classmethod
    def _is_auth_failure(cls, exc: Exception) -> bool:
        code = cls._connect_error_code(exc)
        if code in {
            "PAIRING_REQUIRED",
            "AUTH_TOKEN_MISSING",
            "AUTH_TOKEN_MISMATCH",
            "AUTH_DEVICE_TOKEN_MISMATCH",
            "AUTH_SCOPE_MISMATCH",
            "UNAUTHORIZED",
        }:
            return True

        text = str(exc).lower()
        return any(
            marker in text
            for marker in (
                "token_mismatch",
                "token mismatch",
                "unauthorized",
                "auth token",
                "authentication failed",
            )
        )

    def _format_connect_error(
        self,
        *,
        url: str,
        protocol: int,
        error: Exception,
    ) -> str:
        code = self._connect_error_code(error)
        lines = [
            "无法连接 OpenClaw Gateway。",
            f"URL: {url}",
            f"协议: {protocol}",
            f"鉴权来源: {self._auth_source}",
            f"错误代码: {code or 'unknown'}",
            f"错误: {error}",
        ]

        if self._connect_error_code(error) in {
            "PAIRING_REQUIRED",
            "AUTH_SCOPE_MISMATCH",
        }:
            lines.extend(
                [
                    "",
                    "这个客户端需要设备配对或 scope 升级。",
                    "先运行 claw.probe() 触发请求，再执行：",
                    "  claw.pairing_status()",
                    "  claw.approve_pairing()",
                    "批准后再次运行 claw.probe()。",
                ]
            )

        if self._is_auth_failure(error):
            lines.extend(
                [
                    "",
                    "协议已经到达 Gateway；问题是 token/password 与正在运行的 "
                    "Gateway 不一致，不是协议版本问题。",
                    "请从 Control UI 的聊天设置中复制当前 Gateway token，"
                    "或在创建客户端时显式传入 token。",
                    "不要把 token 发到聊天或写进公开 Notebook。",
                    "",
                    "也可在 Gateway 主机上检查：",
                    "  openclaw config get gateway.auth.mode",
                    "  openclaw config get gateway.auth.token",
                    "  openclaw gateway status --json",
                    "  openclaw doctor",
                    "",
                    "如果配置 token 与运行服务使用的 token 漂移，"
                    "修复配置/服务后重启 Gateway。",
                ]
            )

        return "\n".join(lines)

    def close(self) -> None:
        if self._ws is not None:
            try:
                self._ws.close()
            except Exception:
                pass
        self._ws = None
        self._connected = False
        self._hello = None
        self._methods.clear()
        self._events.clear()
        self._subscribed_session = None
        self._negotiated_scopes = ()

    def __enter__(self) -> "OpenClawLiveClient":
        self.connect()
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    def connect_identity(self) -> dict[str, Any]:
        """返回本客户端发送给 v2026.6.9 Gateway 的身份字段。"""
        return {
            "client_id": "cli",
            "client_mode": "cli",
            "role": "operator",
            "requested_scopes": list(self.requested_scopes),
            "auto_approve_pairing": self.auto_approve_pairing,
            "bypass_proxy_for_loopback": self.bypass_proxy_for_loopback,
            "gateway_transport": self._gateway_transport,
            "device_id": (
                self.device_identity.device_id
                if self.device_identity
                else None
            ),
        }

    def probe(self) -> dict[str, Any]:
        hello = self.connect()
        return {
            "gateway_url": self._resolve_gateway_url(),
            "protocol": self._protocol,
            "auth_source": self._auth_source,
            "gateway_transport": self._gateway_transport,
            "bypass_proxy_for_loopback": self.bypass_proxy_for_loopback,
            "device_id": (
                self.device_identity.device_id
                if self.device_identity
                else None
            ),
            "requested_scopes": list(self.requested_scopes),
            "negotiated_scopes": list(self._negotiated_scopes),
            "server": hello.get("server"),
            "auth": hello.get("auth"),
            "methods": sorted(self._methods),
            "events": sorted(self._events),
            "tool_events_advertised": (
                "session.tool" in self._events
                or "agent" in self._events
            ),
            "session_key": self.session_key,
            "session_name": self.session_name,
        }

    def rpc(
        self,
        method: str,
        params: Optional[dict[str, Any]] = None,
        *,
        timeout: int = 30,
        event_handler: Optional[Callable[[dict[str, Any]], None]] = None,
    ) -> Any:
        self.connect()
        assert self._ws is not None
        ws = self._ws

        request_id = str(uuid.uuid4())
        frame = {
            "type": "req",
            "id": request_id,
            "method": method,
            "params": params or {},
        }

        old_timeout = ws.gettimeout()
        try:
            ws.settimeout(timeout)
            ws.send(_json_dumps(frame))
            while True:
                incoming = self._recv_json()
                if incoming.get("type") == "event":
                    if event_handler:
                        event_handler(incoming)
                    continue

                if (
                    incoming.get("type") == "res"
                    and incoming.get("id") == request_id
                ):
                    if incoming.get("ok") is not True:
                        raise GatewayRPCError(
                            method,
                            incoming.get("error"),
                            request_id=request_id,
                        )
                    return incoming.get("payload")
        except websocket.WebSocketTimeoutException as exc:
            raise TimeoutError(
                f"Gateway RPC `{method}` 超过 {timeout} 秒"
            ) from exc
        except (
            websocket.WebSocketConnectionClosedException,
            ConnectionResetError,
            BrokenPipeError,
            ConnectionAbortedError,
            OSError,
        ) as exc:
            self.close()
            raise GatewayTransportError(method, exc) from exc
        finally:
            if self._ws is ws:
                try:
                    ws.settimeout(old_timeout)
                except Exception:
                    pass

    def _rpc_with_reconnect(
        self,
        method: str,
        params: Optional[dict[str, Any]] = None,
        *,
        timeout: int = 30,
        event_handler: Optional[Callable[[dict[str, Any]], None]] = None,
        retry_timeouts: bool = False,
    ) -> Any:
        """Retry idempotent Gateway RPC transport failures after reconnect.

        Callers must reuse the same application idempotency key when the RPC
        may create work (notably ``chat.send``).  Provider/model failures are
        not handled here; they are surfaced as Agent Run results and recovered
        by the caller only when no side effect occurred.
        """

        attempts = self.gateway_rpc_retries + 1
        last_error: Optional[BaseException] = None
        for attempt in range(attempts):
            try:
                return self.rpc(
                    method,
                    params,
                    timeout=timeout,
                    event_handler=event_handler,
                )
            except GatewayTransportError as exc:
                last_error = exc
            except TimeoutError as exc:
                if not retry_timeouts:
                    raise
                last_error = exc

            if attempt >= attempts - 1:
                assert last_error is not None
                raise last_error

            self.close()
            self._gateway_reconnect_total += 1
            delay = self.gateway_rpc_retry_backoff * (2 ** attempt)
            if delay:
                time.sleep(delay)
            self.connect()

            # Re-subscribe after reconnect. Failure is non-fatal because
            # agent.wait + chat.history can still recover the durable result.
            if (
                self.session_key
                and method != "sessions.messages.subscribe"
            ):
                try:
                    self._subscribe_session_messages()
                except Exception:
                    pass

        raise AssertionError("unreachable")

    # ------------------------------------------------------------------
    # Live chat
    # ------------------------------------------------------------------

    def ask(
        self,
        message: str,
        *,
        timeout: int = 600,
        deliver: bool = False,
    ) -> LiveReply:
        """
        Send one turn and return a structured result.

        Connection/authentication/setup errors still raise. Once the run reaches
        chat.send, model/runtime errors such as quota exhaustion, timeout, or
        agent failure are converted into LiveReply fields whenever possible.
        """
        if not isinstance(message, str) or not message.strip():
            raise ValueError("message 不能为空")

        self.connect()
        self._ensure_session()
        assert self.session_key is not None

        if self.session_name:
            self._touch_session(
                self.session_name,
                self.session_key,
            )
            self._save_active_session(
                self.session_name,
                self.session_key,
            )

        self._subscribe_session_messages()
        reconnects_before = self._gateway_reconnect_total

        before_response: Any = None
        before_messages: list[dict[str, Any]] = []
        history_before_error: Any = None
        try:
            before_response = self._history()
            before_messages = _history_messages(before_response)
        except Exception as exc:
            # Live events can still produce a useful result if history is
            # temporarily unavailable.
            history_before_error = exc

        collector = RunEventCollector(
            session_key=self.session_key,
            options=DisplayOptions(**asdict(self.display_options)),
        )

        idempotency_key = str(uuid.uuid4())
        send_params = {
            "sessionKey": self.session_key,
            "message": message,
            "deliver": deliver,
            "idempotencyKey": idempotency_key,
        }

        send_response: Any = None
        send_error: Any = None
        wait_response: Any = None
        wait_error: Any = None
        history_response: Any = None
        history_after_error: Any = None
        run_id: Optional[str] = None
        status = "unknown"
        sent = False

        try:
            send_response = self._rpc_with_reconnect(
                "chat.send",
                send_params,
                timeout=min(60, timeout),
                event_handler=collector.handle,
                retry_timeouts=True,
            )
            sent = True
            self._sync_pending_session_label()
            run_id = _find_string(
                send_response,
                ("runId", "run_id"),
            ) or idempotency_key
            collector.set_run_id(run_id)
        except GatewayRPCError as exc:
            send_error = exc.error
            status = "failed"
        except TimeoutError as exc:
            send_error = exc
            status = "timeout"

        if sent and run_id:
            try:
                wait_response = self._rpc_with_reconnect(
                    "agent.wait",
                    {
                        "runId": run_id,
                        "timeoutMs": timeout * 1000,
                    },
                    timeout=timeout + 15,
                    event_handler=collector.handle,
                )
                if isinstance(wait_response, dict):
                    status = str(
                        wait_response.get("status")
                        or collector.terminal_status
                        or "unknown"
                    )
                else:
                    status = (
                        collector.terminal_status
                        if collector.terminal
                        else "ok"
                    )
            except GatewayRPCError as exc:
                error_text = _json_dumps(exc.error).lower()
                if (
                    "unknown method" in error_text
                    or "not found" in error_text
                ):
                    status = self._wait_events_only(
                        collector,
                        timeout=timeout,
                    )
                else:
                    wait_error = exc.error
                    status = "failed"
            except TimeoutError as exc:
                wait_error = exc
                status = "timeout"

        # Give transcript persistence a brief chance to catch up.
        after_messages: list[dict[str, Any]] = []
        final_text = ""
        for _ in range(8):
            try:
                history_response = self._history()
                after_messages = _history_messages(history_response)
                history_after_error = None
            except Exception as exc:
                history_after_error = exc
                history_response = None
                after_messages = []

            if history_before_error is None:
                new_messages = _new_history_messages(
                    before_messages,
                    after_messages,
                )
                final_text = self._last_assistant_text(new_messages)
            else:
                # Without a reliable before-snapshot, never fall back to the
                # last assistant message in the entire session: that can be a
                # previous turn and would convert a provider timeout into a
                # false success. Prefer explicit run ids when available.
                run_messages = [
                    item
                    for item in after_messages
                    if _find_string(item, ("runId", "run_id")) == run_id
                ]
                final_text = self._last_assistant_text(run_messages)
            if final_text:
                break
            time.sleep(0.25)

        if not final_text:
            final_text = collector.renderer.assistant_text.strip()

        reasoning = collector.renderer.reasoning_text.strip()
        if not reasoning:
            reasoning = "".join(collector.reasoning_parts).strip()

        collector.renderer.final(final_text)
        collector.renderer.close_assistant_segment()

        final_normalized = NotebookRenderer._comparison_text(final_text)
        intermediate_answers: list[str] = []
        seen_intermediate: set[str] = set()
        for segment in collector.renderer.assistant_segments:
            normalized = NotebookRenderer._comparison_text(segment)
            if not normalized or normalized == final_normalized:
                continue
            if normalized in seen_intermediate:
                continue
            seen_intermediate.add(normalized)
            intermediate_answers.append(segment.strip())

        tool_executions = _aggregate_tool_records(collector.tools)

        wait_result_error = (
            wait_response
            if _normalize_token(status) in {
                "error", "failed", "failure", "timeout", "timed_out"
            }
            else None
        )
        error_values = [
            send_error,
            wait_error,
            wait_result_error,
            collector.error,
        ]
        # History errors are diagnostic only when no usable answer/run status
        # was obtained.
        if not final_text and not collector.events:
            error_values.extend(
                [history_before_error, history_after_error]
            )

        classification = _classify_turn_outcome(
            status=status or collector.terminal_status,
            final_text=final_text,
            error_values=error_values,
        )
        error_code = _extract_error_code(
            send_error,
            wait_error,
            wait_result_error,
            collector.error,
        )

        event_log_path = self._save_event_log(
            session_key=self.session_key,
            run_id=run_id,
            message=message,
            events=collector.events,
            tools=collector.tools,
            reasoning=reasoning,
            final_text=final_text,
            send_response=send_response,
            wait_response=wait_response,
            history_response=history_response,
        )

        reply = LiveReply(
            text=final_text,
            session_key=self.session_key,
            session_name=self.session_name,
            agent_run_id=run_id,
            status=status or collector.terminal_status,
            tools=collector.tools,
            reasoning=reasoning,
            events=collector.events,
            user_message=message,
            intermediate_answers=intermediate_answers,
            tool_executions=tool_executions,
            outcome=classification["outcome"],
            completed=classification["completed"],
            quota_exceeded=classification["quota_exceeded"],
            retryable=classification["retryable"],
            retry_reason=classification["retry_reason"],
            gateway_reconnects=(
                self._gateway_reconnect_total - reconnects_before
            ),
            error_code=error_code,
            error_message=classification["error_message"],
            send_response=send_response,
            wait_response=wait_response,
            history_response=history_response,
            event_log_path=event_log_path,
        )

        reply.report_path = self._save_turn_report(reply)
        return reply

    def ask_text(self, message: str, *, timeout: int = 600) -> str:
        return self.ask(message, timeout=timeout).text

    def wait_agent_run(
        self,
        agent_run_id: str,
        *,
        timeout: int = 600,
        user_message: str = "",
        after_message_seq: Optional[int] = None,
    ) -> LiveReply:
        """Wait for an Agent Run that was started outside this client.

        Background completion delivery uses Gateway ``sessions.send`` and
        therefore creates a new Agent Run in the same OpenClaw session.  This
        method lets a caller follow that continuation instead of
        treating the original ``chat.send`` run as the whole workflow.
        """

        run_id = str(agent_run_id or "").strip()
        if not run_id:
            raise ValueError("agent_run_id is required")
        self.connect()
        self._ensure_session()
        assert self.session_key is not None
        self._subscribe_session_messages()
        reconnects_before = self._gateway_reconnect_total

        collector = RunEventCollector(
            session_key=self.session_key,
            options=DisplayOptions(**asdict(self.display_options)),
        )
        collector.set_run_id(run_id)
        wait_response: Any = None
        wait_error: Any = None
        history_response: Any = None
        history_error: Any = None
        status = "unknown"

        try:
            wait_response = self._rpc_with_reconnect(
                "agent.wait",
                {"runId": run_id, "timeoutMs": timeout * 1000},
                timeout=timeout + 15,
                event_handler=collector.handle,
            )
            if isinstance(wait_response, dict):
                status = str(
                    wait_response.get("status")
                    or collector.terminal_status
                    or "unknown"
                )
            else:
                status = collector.terminal_status if collector.terminal else "ok"
        except GatewayRPCError as exc:
            error_text = _json_dumps(exc.error).lower()
            if "unknown method" in error_text or "not found" in error_text:
                status = self._wait_events_only(collector, timeout=timeout)
            else:
                wait_error = exc.error
                status = "failed"
        except TimeoutError as exc:
            wait_error = exc
            status = "timeout"

        messages: list[dict[str, Any]] = []
        final_text = ""
        for _ in range(8):
            try:
                history_response = self._history()
                messages = _history_messages(history_response)
                history_error = None
            except Exception as exc:
                history_error = exc
                messages = []
            run_messages = [
                message
                for message in messages
                if _find_string(message, ("runId", "run_id")) == run_id
            ]
            final_text = self._last_assistant_text(run_messages)

            if not final_text and after_message_seq is not None:
                continuation_messages = [
                    message
                    for message in messages
                    if (
                        _message_sequence(message) is not None
                        and _message_sequence(message) > after_message_seq
                    )
                ]
                final_text = self._last_assistant_text(
                    continuation_messages
                )

            if not final_text:
                final_text = collector.renderer.assistant_text.strip()
            if final_text:
                break
            time.sleep(0.25)

        reasoning = collector.renderer.reasoning_text.strip()
        if not reasoning:
            reasoning = "".join(collector.reasoning_parts).strip()
        collector.renderer.final(final_text)
        collector.renderer.close_assistant_segment()
        tool_executions = _aggregate_tool_records(collector.tools)
        wait_result_error = (
            wait_response
            if _normalize_token(status) in {
                "error", "failed", "failure", "timeout", "timed_out"
            }
            else None
        )
        errors = [wait_error, wait_result_error, collector.error]
        if not final_text and not collector.events:
            errors.append(history_error)
        classification = _classify_turn_outcome(
            status=status or collector.terminal_status,
            final_text=final_text,
            error_values=errors,
        )
        error_code = _extract_error_code(
            wait_error,
            wait_result_error,
            collector.error,
        )
        event_log_path = self._save_event_log(
            session_key=self.session_key,
            run_id=run_id,
            message=user_message or "[background continuation]",
            events=collector.events,
            tools=collector.tools,
            reasoning=reasoning,
            final_text=final_text,
            send_response=None,
            wait_response=wait_response,
            history_response=history_response,
        )
        reply = LiveReply(
            text=final_text,
            session_key=self.session_key,
            session_name=self.session_name,
            agent_run_id=run_id,
            status=status or collector.terminal_status,
            tools=collector.tools,
            reasoning=reasoning,
            events=collector.events,
            user_message=user_message or "[background continuation]",
            tool_executions=tool_executions,
            outcome=classification["outcome"],
            completed=classification["completed"],
            quota_exceeded=classification["quota_exceeded"],
            retryable=classification["retryable"],
            retry_reason=classification["retry_reason"],
            gateway_reconnects=(
                self._gateway_reconnect_total - reconnects_before
            ),
            error_code=error_code,
            error_message=classification["error_message"],
            wait_response=wait_response,
            history_response=history_response,
            event_log_path=event_log_path,
        )
        reply.report_path = self._save_turn_report(reply)
        return reply

    def _save_turn_report(self, reply: LiveReply) -> Path:
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        safe_session = re.sub(
            r"[^A-Za-z0-9_.-]+",
            "_",
            reply.session_name
            or reply.session_key
            or "session",
        )[:80]
        safe_run = re.sub(
            r"[^A-Za-z0-9_.-]+",
            "_",
            reply.agent_run_id or "no-run",
        )[:80]
        path = self.turn_dir / (
            f"{timestamp}_{safe_session}_{safe_run}.json"
        )

        payload = reply.to_dict(
            include_events=False,
            include_raw_responses=False,
        )
        # Avoid a self-reference to the path before it exists.
        payload["report_path"] = str(path)
        path.write_text(
            _json_dumps(payload, indent=2),
            encoding="utf-8",
        )

        with self.turn_index_path.open("a", encoding="utf-8") as stream:
            stream.write(
                _json_dumps(
                    {
                        "timestamp": datetime.now().isoformat(),
                        "session_name": reply.session_name,
                        "session_key": reply.session_key,
                        "agent_run_id": reply.agent_run_id,
                        "outcome": reply.outcome,
                        "completed": reply.completed,
                        "quota_exceeded": reply.quota_exceeded,
                        "retryable": reply.retryable,
                        "retry_reason": reply.retry_reason,
                        "gateway_reconnects": reply.gateway_reconnects,
                        "request": reply.user_message,
                        "final_answer": reply.text,
                        "report_path": str(path),
                    }
                )
                + "\n"
            )
        return path

    def recent_turns(
        self,
        *,
        limit: int = 20,
        session_name: Optional[str] = None,
        outcome: Optional[str] = None,
    ) -> list[dict[str, Any]]:
        if limit <= 0 or not self.turn_index_path.exists():
            return []

        rows: list[dict[str, Any]] = []
        with self.turn_index_path.open("r", encoding="utf-8") as stream:
            for line in stream:
                line = line.strip()
                if not line:
                    continue
                try:
                    item = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if not isinstance(item, dict):
                    continue
                if (
                    session_name is not None
                    and item.get("session_name") != session_name
                ):
                    continue
                if (
                    outcome is not None
                    and item.get("outcome") != outcome
                ):
                    continue
                rows.append(item)
        return rows[-limit:][::-1]

    def load_turn(
        self,
        path: str | Path,
    ) -> dict[str, Any]:
        value = json.loads(
            Path(path).read_text(encoding="utf-8")
        )
        if not isinstance(value, dict):
            raise ValueError("turn report 不是 JSON 对象")
        return value

    def abort(self, run_id: Optional[str] = None) -> Any:
        if not self.session_key and not run_id:
            raise ValueError("需要当前 session 或 run_id")
        params: dict[str, Any] = {}
        if self.session_key:
            params["key"] = self.session_key
        if run_id:
            params["runId"] = run_id
        return self.rpc("sessions.abort", params)

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _wait_events_only(
        self,
        collector: RunEventCollector,
        *,
        timeout: int,
    ) -> str:
        assert self._ws is not None
        deadline = time.monotonic() + timeout
        old_timeout = self._ws.gettimeout()
        self._ws.settimeout(1.0)
        try:
            while time.monotonic() < deadline:
                if collector.terminal:
                    return collector.terminal_status
                try:
                    frame = self._recv_json()
                except websocket.WebSocketTimeoutException:
                    continue
                if frame.get("type") == "event":
                    collector.handle(frame)
            return "timeout"
        finally:
            self._ws.settimeout(old_timeout)

    def _history(self) -> Any:
        assert self.session_key is not None
        return self._rpc_with_reconnect(
            "chat.history",
            {
                "sessionKey": self.session_key,
                "limit": 100,
                "maxChars": 500_000,
            },
            timeout=30,
            retry_timeouts=True,
        )

    def _last_assistant_text(
        self,
        messages: list[dict[str, Any]],
    ) -> str:
        for message in reversed(messages):
            role = _message_role(message)
            if role not in {"assistant", "model"}:
                continue
            if message.get("isReasoning") is True:
                continue
            text = _extract_text(message).strip()
            if text:
                return text
        return ""

    def _subscribe_session_messages(self) -> None:
        if not self.session_key:
            return
        if self._subscribed_session == self.session_key:
            return

        # session.message / session.tool are opt-in on current gateways.
        # Try both parameter spellings for 2026.6.x compatibility.
        last_error: Optional[Exception] = None
        for params in (
            {"key": self.session_key},
            {"sessionKey": self.session_key},
        ):
            try:
                self.rpc(
                    "sessions.messages.subscribe",
                    params,
                    timeout=20,
                )
                self._subscribed_session = self.session_key
                return
            except GatewayRPCError as exc:
                last_error = exc

        # agent/chat broadcast events can still work without this subscription.
        if self.display_options.raw_events and last_error:
            print(f"[subscribe warning] {last_error}")

    def _ensure_session(self) -> None:
        if self.session_key:
            return
        if self.session_name:
            self.use_session(self.session_name)
            return
        raise ValueError(
            "当前没有 session。请先调用 "
            "new_session(name) 或 use_session(name)"
        )

    @staticmethod
    def _is_loopback_gateway_host(hostname: Optional[str]) -> bool:
        """Return True only for names/addresses that cannot leave this host."""
        if not hostname:
            return False

        value = hostname.strip().lower().rstrip(".")
        if value == "localhost" or value.endswith(".localhost"):
            return True

        try:
            return socket.gethostbyname(value).startswith("127.")
        except OSError:
            pass

        # IPv6 loopback does not pass through gethostbyname().
        return value in {"::1", "[::1]"}

    @staticmethod
    def _gateway_origin(parsed: Any) -> str:
        scheme = "https" if parsed.scheme == "wss" else "http"
        host = parsed.hostname or "localhost"
        if ":" in host and not host.startswith("["):
            host = f"[{host}]"
        default_port = 443 if parsed.scheme == "wss" else 80
        port = parsed.port or default_port
        suffix = "" if port == default_port else f":{port}"
        return f"{scheme}://{host}{suffix}"

    def _open_direct_gateway_socket(self, url: str) -> socket.socket:
        """
        Open a Gateway transport using only Python's socket/ssl libraries.

        This deliberately bypasses websocket-client's proxy discovery and all
        http_proxy/https_proxy/all_proxy environment variables. It is used only
        for loopback Gateway addresses by default.
        """
        parsed = urlparse(url)
        if parsed.scheme not in {"ws", "wss"}:
            raise OpenClawLiveError(
                f"不支持的 Gateway WebSocket scheme: {parsed.scheme!r}"
            )

        host = parsed.hostname
        if not host:
            raise OpenClawLiveError(f"Gateway URL 没有 hostname: {url}")

        port = parsed.port or (443 if parsed.scheme == "wss" else 80)
        raw_sock = socket.create_connection(
            (host, port),
            timeout=self.connect_timeout,
        )
        raw_sock.settimeout(self.connect_timeout)

        if parsed.scheme != "wss":
            return raw_sock

        try:
            if self.verify_tls:
                context = ssl.create_default_context()
            else:
                context = ssl._create_unverified_context()
            tls_sock = context.wrap_socket(
                raw_sock,
                server_hostname=host,
            )
            tls_sock.settimeout(self.connect_timeout)
            return tls_sock
        except Exception:
            raw_sock.close()
            raise

    def _create_gateway_websocket(self, url: str) -> Any:
        parsed = urlparse(url)
        use_direct = (
            self.bypass_proxy_for_loopback
            and self._is_loopback_gateway_host(parsed.hostname)
        )

        sslopt: dict[str, Any] = {}
        if url.startswith("wss://") and not self.verify_tls:
            sslopt = {"cert_reqs": ssl.CERT_NONE}

        if not use_direct:
            self._gateway_transport = "websocket-client-auto"
            return websocket.create_connection(
                url,
                timeout=self.connect_timeout,
                sslopt=sslopt,
                enable_multithread=False,
            )

        direct_sock: Optional[socket.socket] = None
        try:
            direct_sock = self._open_direct_gateway_socket(url)
            self._gateway_transport = "direct-loopback-socket"
            ws = websocket.create_connection(
                url,
                timeout=self.connect_timeout,
                sslopt=sslopt,
                enable_multithread=False,
                socket=direct_sock,
                origin=self._gateway_origin(parsed),
            )
            # Ownership has transferred to websocket-client.
            direct_sock = None
            return ws
        except Exception:
            self._gateway_transport = "direct-loopback-socket-failed"
            if direct_sock is not None:
                try:
                    direct_sock.close()
                except OSError:
                    pass
            raise

    def _connect_protocol(
        self,
        url: str,
        auth: dict[str, str],
        protocol: int,
    ) -> dict[str, Any]:
        self._ws = self._create_gateway_websocket(url)

        challenge = self._recv_until_event("connect.challenge")
        nonce = _first(challenge.get("payload"), ("nonce",))
        if not isinstance(nonce, str) or not nonce:
            raise OpenClawLiveError(
                "Gateway connect.challenge 没有提供 nonce"
            )

        request_id = str(uuid.uuid4())
        language = (
            pylocale.getlocale()[0]
            or os.environ.get("LANG", "en-US").split(".")[0]
            or "en-US"
        ).replace("_", "-")

        platform_name = (
            platform.system().lower()
            or sys.platform.lower()
            or "unknown"
        )
        client_id = "cli"
        client_mode = "cli"
        role = "operator"
        scopes = list(self.requested_scopes)

        client_info: dict[str, Any] = {
            "id": client_id,
            "displayName": self.device_display_name,
            "version": "0.8.1",
            "platform": platform_name,
            "deviceFamily": self.device_family,
            "mode": client_mode,
        }
        if self.device_identity:
            client_info["instanceId"] = self.device_identity.device_id

        params: dict[str, Any] = {
            "minProtocol": protocol,
            "maxProtocol": protocol,
            "client": client_info,
            "role": role,
            "scopes": scopes,
            "caps": ["tool-events"],
            "commands": [],
            "permissions": {},
            "auth": auth or None,
            "locale": language,
            "userAgent": "openclaw-notebook-live/0.8.0",
        }

        if self.device_identity:
            signed_at_ms = int(time.time() * 1000)
            payload = self._build_device_auth_payload_v3(
                device_id=self.device_identity.device_id,
                client_id=client_id,
                client_mode=client_mode,
                role=role,
                scopes=scopes,
                signed_at_ms=signed_at_ms,
                token=self._signature_token,
                nonce=nonce,
                platform_name=platform_name,
                device_family=self.device_family,
            )
            signature = self._sign_device_payload(payload)

            params["device"] = {
                "id": self.device_identity.device_id,
                "publicKey": self._public_key_raw_base64url(),
                "signature": signature,
                "signedAt": signed_at_ms,
                "nonce": nonce,
            }

        self._ws.send(
            _json_dumps(
                {
                    "type": "req",
                    "id": request_id,
                    "method": "connect",
                    "params": params,
                }
            )
        )

        while True:
            frame = self._recv_json()
            if (
                frame.get("type") == "res"
                and frame.get("id") == request_id
            ):
                if frame.get("ok") is not True:
                    error = frame.get("error")
                    code = ""
                    request_id_value: Optional[str] = None
                    details: Any = None

                    if isinstance(error, dict):
                        details = error.get("details")
                        if isinstance(details, dict):
                            code = str(details.get("code") or "").upper()
                            request_id_value = _find_string(
                                details,
                                ("requestId", "request_id"),
                            )

                    if code == "PAIRING_REQUIRED":
                        device_id = (
                            self.device_identity.device_id
                            if self.device_identity
                            else "none"
                        )
                        raise PairingRequiredError(
                            "Notebook 设备需要在 OpenClaw 中批准。\n"
                            f"deviceId: {device_id}\n"
                            f"requestId: {request_id_value or '请用 devices list 查看'}\n\n"
                            "终端批准方式：\n"
                            "  openclaw devices list\n"
                            "  openclaw devices approve <requestId>\n\n"
                            "Notebook 批准方式：claw.approve_pairing()",
                            device_id=device_id,
                            request_id=request_id_value,
                            details=details,
                        )

                    raise GatewayRPCError(
                        "connect",
                        error,
                        request_id=request_id,
                    )

                payload = frame.get("payload")
                if not isinstance(payload, dict):
                    raise OpenClawLiveError(
                        "Gateway connect 没有返回 hello-ok 对象"
                    )
                return payload

    def _recv_until_event(self, event_name: str) -> dict[str, Any]:
        deadline = time.monotonic() + self.connect_timeout
        while time.monotonic() < deadline:
            frame = self._recv_json()
            if (
                frame.get("type") == "event"
                and frame.get("event") == event_name
            ):
                return frame
        raise TimeoutError(f"没有收到 Gateway 事件 {event_name}")

    def _recv_json(self) -> dict[str, Any]:
        assert self._ws is not None
        raw = self._ws.recv()
        if raw is None:
            raise OpenClawLiveError("Gateway WebSocket 已关闭")
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8")
        try:
            frame = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise OpenClawLiveError(
                f"Gateway 返回了非 JSON frame：{raw[:500]}"
            ) from exc
        if not isinstance(frame, dict):
            raise OpenClawLiveError(
                f"Gateway frame 不是对象：{type(frame).__name__}"
            )
        return frame

    def _resolve_gateway_url(self) -> str:
        value = (
            self.gateway_url
            or os.environ.get("OPENCLAW_GATEWAY_URL")
            or os.environ.get("OPENCLAW_GATEWAY_WS_URL")
        )
        if value:
            value = value.strip()
            if value.startswith("http://"):
                return "ws://" + value[len("http://") :]
            if value.startswith("https://"):
                return "wss://" + value[len("https://") :]
            if value.startswith(("ws://", "wss://")):
                return value
            return f"ws://{value}"

        port = self._config_get("gateway.port")
        try:
            port_number = int(port)
        except (TypeError, ValueError):
            port_number = 18789
        return f"ws://127.0.0.1:{port_number}"

    @staticmethod
    def _base64url(data: bytes) -> str:
        return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

    def _load_or_create_device_identity(self) -> DeviceIdentity:
        with _locked_state_path(self.identity_path):
            return self._load_or_create_device_identity_unlocked()

    def _load_or_create_device_identity_unlocked(self) -> DeviceIdentity:
        if self.identity_path.exists():
            try:
                data = json.loads(
                    self.identity_path.read_text(encoding="utf-8")
                )
                identity = DeviceIdentity(
                    device_id=str(data["deviceId"]),
                    public_key_pem=str(data["publicKeyPem"]),
                    private_key_pem=str(data["privateKeyPem"]),
                    created_at_ms=int(data.get("createdAtMs") or 0),
                )
                derived = self._derive_device_id(
                    identity.public_key_pem
                )
                if derived == identity.device_id:
                    return identity
            except Exception:
                # Invalid/corrupt identity is replaced with a new one.
                pass

        private_key = Ed25519PrivateKey.generate()
        public_key = private_key.public_key()

        private_pem = private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        ).decode("ascii")
        public_pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        ).decode("ascii")

        identity = DeviceIdentity(
            device_id=self._derive_device_id(public_pem),
            public_key_pem=public_pem,
            private_key_pem=private_pem,
            created_at_ms=int(time.time() * 1000),
        )

        _write_text_atomic(
            self.identity_path,
            _json_dumps(
                {
                    "version": 1,
                    "deviceId": identity.device_id,
                    "publicKeyPem": identity.public_key_pem,
                    "privateKeyPem": identity.private_key_pem,
                    "createdAtMs": identity.created_at_ms,
                },
                indent=2,
            ),
        )
        try:
            os.chmod(self.identity_path, 0o600)
        except OSError:
            pass
        return identity

    @staticmethod
    def _public_key_raw_from_pem(public_key_pem: str) -> bytes:
        public_key = serialization.load_pem_public_key(
            public_key_pem.encode("ascii")
        )
        if not isinstance(public_key, Ed25519PublicKey):
            raise OpenClawLiveError(
                "保存的设备公钥不是 Ed25519"
            )
        return public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )

    def _derive_device_id(self, public_key_pem: str) -> str:
        raw = self._public_key_raw_from_pem(public_key_pem)
        return hashlib.sha256(raw).hexdigest()

    def _public_key_raw_base64url(self) -> str:
        if not self.device_identity:
            raise OpenClawLiveError("当前未启用设备身份")
        raw = self._public_key_raw_from_pem(
            self.device_identity.public_key_pem
        )
        return self._base64url(raw)

    def _sign_device_payload(self, payload: str) -> str:
        if not self.device_identity:
            raise OpenClawLiveError("当前未启用设备身份")
        private_key = serialization.load_pem_private_key(
            self.device_identity.private_key_pem.encode("ascii"),
            password=None,
        )
        if not isinstance(private_key, Ed25519PrivateKey):
            raise OpenClawLiveError(
                "保存的设备私钥不是 Ed25519"
            )
        signature = private_key.sign(payload.encode("utf-8"))
        return self._base64url(signature)

    @staticmethod
    def _normalize_device_metadata(value: Optional[str]) -> str:
        return (value or "").strip().lower()

    def _build_device_auth_payload_v3(
        self,
        *,
        device_id: str,
        client_id: str,
        client_mode: str,
        role: str,
        scopes: list[str],
        signed_at_ms: int,
        token: Optional[str],
        nonce: str,
        platform_name: str,
        device_family: str,
    ) -> str:
        return "|".join(
            [
                "v3",
                device_id,
                client_id,
                client_mode,
                role,
                ",".join(scopes),
                str(signed_at_ms),
                token or "",
                nonce,
                self._normalize_device_metadata(platform_name),
                self._normalize_device_metadata(device_family),
            ]
        )

    def _load_device_token_store(self) -> dict[str, Any]:
        if not self.device_tokens_path.exists():
            return {}
        try:
            data = json.loads(
                self.device_tokens_path.read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    def _load_device_auth_token(self) -> Optional[dict[str, Any]]:
        if not self.device_identity:
            return None
        store = self._load_device_token_store()
        value = store.get(self.device_identity.device_id)
        return value if isinstance(value, dict) else None

    def _store_device_auth_token(
        self,
        *,
        token: str,
        scopes: list[str],
    ) -> None:
        if not self.device_identity:
            return
        with _locked_state_path(self.device_tokens_path):
            store = self._load_device_token_store()
            store[self.device_identity.device_id] = {
                "token": token,
                "scopes": scopes,
                "role": "operator",
                "updatedAtMs": int(time.time() * 1000),
            }
            _write_text_atomic(self.device_tokens_path, _json_dumps(store, indent=2))
            try:
                os.chmod(self.device_tokens_path, 0o600)
            except OSError:
                pass

    def _clear_device_auth_token(self) -> None:
        if not self.device_identity:
            return
        with _locked_state_path(self.device_tokens_path):
            store = self._load_device_token_store()
            if self.device_identity.device_id in store:
                del store[self.device_identity.device_id]
                _write_text_atomic(self.device_tokens_path, _json_dumps(store, indent=2))

    def pairing_status(self) -> Any:
        """Return `openclaw devices list --json` for local pairing review."""
        proc = subprocess.run(
            [self.openclaw_bin, "devices", "list", "--json"],
            cwd=str(self.cwd) if self.cwd else None,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30,
            check=False,
        )
        if proc.returncode != 0:
            raise OpenClawLiveError(
                "无法读取设备配对状态：\n"
                f"{proc.stderr or proc.stdout}"
            )
        try:
            return json.loads(proc.stdout)
        except json.JSONDecodeError:
            return {
                "stdout": proc.stdout,
                "stderr": proc.stderr,
            }

    def _find_pending_request_id(self, value: Any) -> Optional[str]:
        device_id = (
            self.device_identity.device_id
            if self.device_identity
            else None
        )

        def walk(item: Any) -> Optional[str]:
            if isinstance(item, dict):
                item_device = _find_string(
                    item,
                    ("deviceId", "device_id"),
                )
                request_id = _find_string(
                    item,
                    ("requestId", "request_id"),
                )
                status = _normalize_token(
                    _first(item, ("status", "state"))
                )
                if request_id and (
                    not device_id
                    or item_device == device_id
                ) and status not in {
                    "approved",
                    "paired",
                    "rejected",
                }:
                    return request_id
                for child in item.values():
                    found = walk(child)
                    if found:
                        return found
            elif isinstance(item, list):
                for child in item:
                    found = walk(child)
                    if found:
                        return found
            return None

        return walk(value)

    def _approve_pairing_request_cli(
        self,
        request_id: str,
    ) -> Any:
        """
        Approve one exact local pending device request.

        No --url is supplied intentionally: OpenClaw's local-loopback device
        CLI can fall back to local pairing state even before this Notebook
        device has operator.pairing scope.
        """
        request_id = request_id.strip()
        if not request_id:
            raise ValueError("request_id 不能为空")

        proc = subprocess.run(
            [
                self.openclaw_bin,
                "devices",
                "approve",
                request_id,
                "--json",
            ],
            cwd=str(self.cwd) if self.cwd else None,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=30,
            check=False,
        )
        if proc.returncode != 0:
            raise OpenClawLiveError(
                "设备自动批准失败：\n"
                f"requestId: {request_id}\n"
                f"stderr:\n{proc.stderr}\n"
                f"stdout:\n{proc.stdout}\n\n"
                "可手动执行：\n"
                f"  openclaw devices approve {request_id}"
            )

        self.close()
        try:
            return json.loads(proc.stdout)
        except json.JSONDecodeError:
            return {
                "requestId": request_id,
                "stdout": proc.stdout,
            }

    def approve_pairing(
        self,
        request_id: Optional[str] = None,
    ) -> Any:
        """
        Explicitly approve this Notebook device through the local OpenClaw CLI.

        Usually unnecessary in v6 because loopback pairing is auto-approved by
        connect(); keep this method for diagnostics or when auto approval is off.
        """
        if request_id is None:
            status = self.pairing_status()
            request_id = self._find_pending_request_id(status)

        if not request_id:
            raise PairingRequiredError(
                "没有找到当前 Notebook 设备的 pending request。\n"
                "请先运行 claw.probe() 触发配对，再运行：\n"
                "  claw.pairing_status()",
                device_id=(
                    self.device_identity.device_id
                    if self.device_identity
                    else "none"
                ),
            )

        return self._approve_pairing_request_cli(request_id)


    @staticmethod
    def _usable_secret(value: Any) -> Optional[str]:
        if not isinstance(value, str):
            return None

        secret = value.strip()
        if not secret:
            return None

        lowered = secret.lower()
        if lowered in {
            "null",
            "none",
            "***",
            "*****",
            "<redacted>",
            "[redacted]",
            "__redacted__",
            "<hidden>",
        }:
            return None

        if (
            (secret.startswith("${") and secret.endswith("}"))
            or lowered.startswith("secretref:")
            or "unresolved secret" in lowered
        ):
            return None

        return secret

    def _resolve_auth(self) -> dict[str, str]:
        candidates = (
            ("explicit token argument", self.token, "token"),
            (
                "OPENCLAW_GATEWAY_TOKEN environment",
                os.environ.get("OPENCLAW_GATEWAY_TOKEN"),
                "token",
            ),
            (
                "gateway.auth.token config",
                self._config_get("gateway.auth.token"),
                "token",
            ),
            ("explicit password argument", self.password, "password"),
            (
                "OPENCLAW_GATEWAY_PASSWORD environment",
                os.environ.get("OPENCLAW_GATEWAY_PASSWORD"),
                "password",
            ),
            (
                "gateway.auth.password config",
                self._config_get("gateway.auth.password"),
                "password",
            ),
        )

        for source, raw_value, kind in candidates:
            secret = self._usable_secret(raw_value)
            if secret:
                self._auth_source = source
                return {kind: secret}

        self._auth_source = "none or unresolved"
        return {}

    def _config_get(self, path: str) -> Any:
        cmd = [
            self.openclaw_bin,
            "config",
            "get",
            path,
            "--json",
        ]
        try:
            proc = subprocess.run(
                cmd,
                cwd=str(self.cwd) if self.cwd else None,
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=15,
                check=False,
            )
        except (FileNotFoundError, subprocess.TimeoutExpired):
            return None

        if proc.returncode != 0:
            return None

        text = proc.stdout.strip()
        if not text:
            return None

        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return text.strip('"')

    def _migrate_legacy_state(
        self,
        destination: Path,
    ) -> None:
        """
        Copy v4-v6 state from a project-local `.openclaw_py_live` directory
        into the stable home directory. Existing destination files win.
        """
        destination = destination.expanduser().resolve()
        roots: list[Path] = []
        for root in (self.cwd, Path.cwd()):
            if root is None:
                continue
            root = root.expanduser().resolve()
            roots.append(root)
            roots.extend(list(root.parents)[:3])

        candidates: list[Path] = []
        seen: set[str] = set()

        old_home_state = (
            Path.home() / ".openclaw_notebook_live"
        ).expanduser().resolve()
        if old_home_state != destination:
            candidates.append(old_home_state)
            seen.add(str(old_home_state))
        for root in roots:
            candidate = (root / ".openclaw_py_live").resolve()
            key = str(candidate)
            if key not in seen and candidate != destination:
                seen.add(key)
                candidates.append(candidate)

        source_dir = next(
            (
                candidate
                for candidate in candidates
                if candidate.is_dir()
                and any(
                    (candidate / filename).exists()
                    for filename in (
                        "sessions.json",
                        "device_identity.json",
                        "device_tokens.json",
                    )
                )
            ),
            None,
        )
        if source_dir is None:
            return

        destination.mkdir(parents=True, exist_ok=True)
        for filename in (
            "sessions.json",
            "active_session.json",
            "device_identity.json",
            "device_tokens.json",
        ):
            src = source_dir / filename
            dst = destination / filename
            if src.exists() and not dst.exists():
                shutil.copy2(src, dst)

    def _load_catalog(self) -> dict[str, dict[str, Any]]:
        if not self.catalog_path.exists():
            return {}
        try:
            value = json.loads(
                self.catalog_path.read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError):
            return {}

        # Future-proof wrapper schema.
        if isinstance(value, dict) and isinstance(
            value.get("sessions"),
            dict,
        ):
            value = value["sessions"]

        if not isinstance(value, dict):
            return {}

        result: dict[str, dict[str, Any]] = {}
        for name, raw_item in value.items():
            if not isinstance(raw_item, dict):
                continue
            key = str(raw_item.get("key") or "").strip()
            if not key:
                continue
            result[str(name)] = {
                **raw_item,
                "key": key,
            }
        return result

    def _save_catalog(self) -> None:
        self.save_dir.mkdir(parents=True, exist_ok=True)
        tmp = self.catalog_path.with_suffix(".json.tmp")
        tmp.write_text(
            _json_dumps(self._catalog, indent=2),
            encoding="utf-8",
        )
        tmp.replace(self.catalog_path)

    def _load_active_session(self) -> dict[str, Any]:
        if not self.active_session_path.exists():
            # Old indexes did not save an explicit active session. Restore the
            # most recently used/updated entry as a sensible migration default.
            if self._catalog:
                name, item = max(
                    self._catalog.items(),
                    key=lambda pair: str(
                        pair[1].get("last_used_at")
                        or pair[1].get("updated_at")
                        or ""
                    ),
                )
                return {
                    "name": name,
                    "key": item.get("key"),
                }
            return {}

        try:
            value = json.loads(
                self.active_session_path.read_text(encoding="utf-8")
            )
        except (OSError, json.JSONDecodeError):
            return {}
        return value if isinstance(value, dict) else {}

    def _save_active_session(
        self,
        name: Optional[str],
        key: str,
    ) -> None:
        if not self.persist_active_session:
            return
        payload = {
            "name": name,
            "key": key,
            "updated_at": datetime.now().isoformat(),
        }
        tmp = self.active_session_path.with_suffix(".json.tmp")
        tmp.write_text(
            _json_dumps(payload, indent=2),
            encoding="utf-8",
        )
        tmp.replace(self.active_session_path)

    def _remember_session(
        self,
        name: str,
        key: str,
        *,
        preserve_previous: bool = False,
    ) -> None:
        name = name.strip()
        key = key.strip()
        if not name or not key:
            raise ValueError("session name/key 不能为空")

        # A renamed key should no longer be bound to its former alias.
        for old_name in list(self._catalog):
            if old_name == name:
                continue
            if self._catalog[old_name].get("key") == key:
                del self._catalog[old_name]

        now = datetime.now().isoformat()
        previous_item = self._catalog.get(name)
        previous_keys: list[dict[str, Any]] = []

        if isinstance(previous_item, dict):
            raw_previous = previous_item.get("previous_keys")
            if isinstance(raw_previous, list):
                previous_keys = [
                    item
                    for item in raw_previous
                    if isinstance(item, dict)
                ]

            old_key = str(previous_item.get("key") or "").strip()
            if (
                preserve_previous
                and old_key
                and old_key != key
                and old_key not in {
                    str(item.get("key") or "")
                    for item in previous_keys
                }
            ):
                previous_keys.insert(
                    0,
                    {
                        "key": old_key,
                        "created_at": previous_item.get("created_at"),
                        "replaced_at": now,
                    },
                )

        created_at = (
            previous_item.get("created_at")
            if isinstance(previous_item, dict)
            and previous_item.get("key") == key
            else now
        )

        self._catalog[name] = {
            "key": key,
            "created_at": created_at,
            "updated_at": now,
            "last_used_at": now,
            "previous_keys": previous_keys,
        }
        self._save_catalog()

    def _touch_session(self, name: str, key: str) -> None:
        self._reload_catalog()
        item = self._catalog.get(name)

        if not isinstance(item, dict) or item.get("key") != key:
            self._remember_session(
                name,
                key,
                preserve_previous=False,
            )
            return

        now = datetime.now().isoformat()
        item["updated_at"] = now
        item["last_used_at"] = now
        self._catalog[name] = item
        self._save_catalog()

    def _name_for_key(self, key: str) -> Optional[str]:
        for name, item in self._catalog.items():
            if item.get("key") == key:
                return name
        return None

    def _save_event_log(
        self,
        *,
        session_key: str,
        run_id: Optional[str],
        message: str,
        events: list[dict[str, Any]],
        tools: list[ToolRecord],
        reasoning: str,
        final_text: str,
        send_response: Any,
        wait_response: Any,
        history_response: Any,
    ) -> Path:
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        safe_run = re.sub(
            r"[^A-Za-z0-9_.-]+",
            "_",
            run_id or "unknown",
        )
        path = self.event_dir / f"{timestamp}_{safe_run}.json"

        payload = {
            "session_key": session_key,
            "session_name": self.session_name,
            "run_id": run_id,
            "message": message,
            "events": events,
            "tools": [asdict(item) for item in tools],
            "reasoning": reasoning,
            "final_text": final_text,
            "send_response": send_response,
            "wait_response": wait_response,
            "history_response": history_response,
        }
        path.write_text(
            _json_dumps(payload, indent=2),
            encoding="utf-8",
        )
        return path
