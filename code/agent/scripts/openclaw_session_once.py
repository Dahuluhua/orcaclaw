#!/usr/bin/env python3
"""Create, inspect, or stop one physical OpenClaw Gateway Session.

The ``start`` command sends the UTF-8 contents of ``--message-file`` without
adding instructions or normalizing whitespace.  Commands print compact JSON so
the script can be used repeatedly during end-to-end agent tests without dumping
an entire transcript.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
import uuid
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from orca_openclaw.core.openclaw_live import OpenClawLiveClient
from orca_openclaw.core.openclaw_background_wake_bridge import (
    suppress_deleted_session,
)
from orca_openclaw.remote.service import cancel_remote_submission
from orca_openclaw.remote.submission_store import iter_submission_states
from orca_openclaw.session_state.session_bindings import get_session_bound_run_id


DEFAULT_CONFIG = Path.home() / ".openclaw" / "openclaw.json"
DEFAULT_STATE_DIR = Path.home() / ".openclaw" / "orca-session-control"
TERMINAL_SUBMISSION_STATES = {"completed", "failed", "cancelled"}


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.expanduser().read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected a JSON object: {path}")
    return value


def _gateway_config(path: Path) -> tuple[str, str]:
    config = _read_json(path)
    gateway = config.get("gateway")
    if not isinstance(gateway, dict):
        raise ValueError(f"gateway configuration is missing: {path}")
    auth = gateway.get("auth")
    token = str(auth.get("token") or "") if isinstance(auth, dict) else ""
    if not token:
        raise ValueError(f"gateway.auth.token is missing: {path}")
    port = int(gateway.get("port") or 18789)
    return f"ws://127.0.0.1:{port}", token


def _client(
    args: argparse.Namespace,
    *,
    session_key: str | None = None,
) -> OpenClawLiveClient:
    url, token = _gateway_config(Path(args.config))
    return OpenClawLiveClient(
        agent=str(args.agent),
        session_key=session_key,
        gateway_url=url,
        token=token,
        cwd=PROJECT_ROOT,
        save_dir=Path(args.state_dir),
        show_intermediate=False,
        show_tools="off",
        show_reasoning="off",
        prompt_on_auth_failure=False,
        requested_scopes=("operator.admin",),
        prefer_device_token=False,
        restore_last_session=False,
        auto_create_on_use=False,
        persist_active_session=False,
    )


def _find_session(client: OpenClawLiveClient, session_key: str) -> dict[str, Any]:
    response = client.rpc("sessions.list", {"limit": 500})
    sessions = response.get("sessions", []) if isinstance(response, dict) else response
    for row in sessions if isinstance(sessions, list) else []:
        if not isinstance(row, dict):
            continue
        if str(row.get("key") or row.get("sessionKey") or "") == session_key:
            return row
    return {}


def _session_facts(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "session_key": row.get("key") or row.get("sessionKey"),
        "session_id": row.get("sessionId") or row.get("session_id") or row.get("id"),
        "label": row.get("label") or row.get("displayName"),
        "status": row.get("status"),
        "has_active_run": row.get("hasActiveRun"),
        "active_run_ids": row.get("activeRunIds"),
        "updated_at": row.get("updatedAt") or row.get("updated_at"),
    }


def _text_preview(value: Any, limit: int) -> str:
    if isinstance(value, str):
        text = value
    else:
        text = json.dumps(value, ensure_ascii=False, default=str)
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit] + "…"


def _message_summary(message: dict[str, Any], preview_chars: int) -> dict[str, Any]:
    blocks = message.get("content")
    summaries: list[dict[str, Any]] = []
    if isinstance(blocks, str):
        summaries.append({"type": "text", "preview": _text_preview(blocks, preview_chars)})
    elif isinstance(blocks, list):
        for block in blocks:
            if not isinstance(block, dict):
                continue
            block_type = str(block.get("type") or "unknown")
            if block_type in {"toolCall", "tool_call", "tool_use"}:
                summaries.append(
                    {
                        "type": "tool_call",
                        "name": block.get("name") or block.get("toolName"),
                        "arguments": _text_preview(
                            block.get("arguments") or block.get("input") or {},
                            preview_chars,
                        ),
                    }
                )
                continue
            value = (
                block.get("text")
                or block.get("content")
                or block.get("result")
                or ""
            )
            summaries.append(
                {"type": block_type, "preview": _text_preview(value, preview_chars)}
            )
    return {
        "role": message.get("role") or message.get("type"),
        "blocks": summaries,
    }


def _start(args: argparse.Namespace) -> dict[str, Any]:
    message_path = Path(args.message_file).expanduser().resolve()
    raw = message_path.read_bytes()
    message = raw.decode("utf-8")
    if not message:
        raise ValueError("message file is empty")
    label = args.label or (
        f"{time.strftime('orca-once-%Y%m%d-%H%M%S')}-{uuid.uuid4().hex[:8]}"
    )
    client = _client(args)
    try:
        session_key = client.new_session(label)
        response = client.rpc(
            "chat.send",
            {
                "sessionKey": session_key,
                "message": message,
                "deliver": False,
                "idempotencyKey": f"orca-session-once-{uuid.uuid4().hex}",
            },
            timeout=60,
        )
        row = _find_session(client, session_key)
        run_id = ""
        if isinstance(response, dict):
            run_id = str(response.get("runId") or response.get("run_id") or "")
        return {
            "action": "start",
            **_session_facts(row),
            "agent_run_id": run_id,
            "message_file": str(message_path),
            "message_bytes": len(raw),
            "message_chars": len(message),
            "message_sha256": hashlib.sha256(raw).hexdigest(),
        }
    finally:
        client.close()


def _inspect(args: argparse.Namespace) -> dict[str, Any]:
    client = _client(args, session_key=args.session_key)
    try:
        row = _find_session(client, args.session_key)
        if not row:
            return {
                "action": "inspect",
                "session_key": args.session_key,
                "found": False,
            }
        history = client.rpc(
            "chat.history",
            {
                "sessionKey": args.session_key,
                "limit": args.history_limit,
                "maxChars": args.history_max_chars,
            },
        )
        messages = history.get("messages", []) if isinstance(history, dict) else []
        if not isinstance(messages, list):
            messages = []
        return {
            "action": "inspect",
            "found": True,
            **_session_facts(row),
            "message_count_returned": len(messages),
            "messages": [
                _message_summary(item, args.preview_chars)
                for item in messages
                if isinstance(item, dict)
            ],
        }
    finally:
        client.close()


def _wait_until_idle(
    client: OpenClawLiveClient,
    session_key: str,
    timeout_seconds: float,
) -> bool:
    deadline = time.monotonic() + timeout_seconds
    while True:
        row = _find_session(client, session_key)
        if not row or row.get("hasActiveRun") is False:
            return True
        if time.monotonic() >= deadline:
            return False
        time.sleep(0.25)


def _cancel_bound_remote_work(session_key: str) -> dict[str, Any]:
    run_id = get_session_bound_run_id({"sessionKey": session_key})
    suppression = suppress_deleted_session(session_key)
    fallback: list[dict[str, Any]] = []
    if run_id:
        for submission in iter_submission_states(run_id):
            state = str(submission.get("submission_state") or "")
            submission_id = str(submission.get("submission_id") or "")
            if not submission_id or state in TERMINAL_SUBMISSION_STATES:
                continue
            result = cancel_remote_submission(
                run_id,
                submission_id,
                reason="OpenClaw Session deleted",
                profile=str(submission.get("profile") or "default"),
            )
            backend_status = str(result.get("status") or "observed")
            fallback.append(
                {
                    "submission_id": submission_id,
                    "operation_status": (
                        "success" if backend_status == "completed"
                        else "failed" if backend_status in {"failed", "missing"}
                        else "in_progress"
                    ),
                    "submission_state": str(
                        (result.get("submission") or {}).get("submission_state")
                        or state
                        or "missing"
                    ),
                }
            )
    return {
        "run_id": run_id or None,
        "suppression": suppression,
        "fallback_remote_cancellations": fallback,
    }


def _stop(args: argparse.Namespace) -> dict[str, Any]:
    client = _client(args, session_key=args.session_key)
    try:
        before = _find_session(client, args.session_key)
        if not before:
            return {
                "action": "stop",
                "session_key": args.session_key,
                "found": False,
                "deleted": False,
            }
        if before.get("hasActiveRun") is True:
            try:
                client.rpc("chat.abort", {"sessionKey": args.session_key}, timeout=30)
            except Exception:
                client.rpc("sessions.abort", {"key": args.session_key}, timeout=30)
        settled = _wait_until_idle(client, args.session_key, args.settle_timeout)
        cancellation = _cancel_bound_remote_work(args.session_key)
        deletion = client.delete_session(
            args.session_key,
            delete_transcript=True,
            purge_archived_transcript=True,
            cancel_tasks=True,
        )
        return {
            "action": "stop",
            "session_key": args.session_key,
            "found": True,
            "settled_before_delete": settled,
            "bound_work": cancellation,
            "deleted": bool(deletion.get("deleted")),
            "purged_transcript_files": len(deletion.get("purged_files") or []),
        }
    finally:
        client.close()


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--state-dir", default=str(DEFAULT_STATE_DIR))
    parser.add_argument("--agent", default="main")
    subparsers = parser.add_subparsers(dest="command", required=True)

    start = subparsers.add_parser("start", help="Create a new Session and send one file verbatim.")
    start.add_argument("--message-file", required=True)
    start.add_argument("--label")
    start.set_defaults(handler=_start)

    inspect = subparsers.add_parser("inspect", help="Read compact Session state and history.")
    inspect.add_argument("--session-key", required=True)
    inspect.add_argument("--history-limit", type=int, default=40)
    inspect.add_argument("--history-max-chars", type=int, default=80_000)
    inspect.add_argument("--preview-chars", type=int, default=500)
    inspect.set_defaults(handler=_inspect)

    stop = subparsers.add_parser("stop", help="Abort work and delete the physical Session.")
    stop.add_argument("--session-key", required=True)
    stop.add_argument("--settle-timeout", type=float, default=20.0)
    stop.set_defaults(handler=_stop)
    return parser


def main() -> int:
    args = _parser().parse_args()
    result = args.handler(args)
    print(json.dumps(result, ensure_ascii=False, indent=2, default=str))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
