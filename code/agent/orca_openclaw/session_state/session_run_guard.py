from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from orca_openclaw.core.run_store import run_exists
from orca_openclaw.session_state.session_bindings import (
    bind_session_to_run,
    get_session_bound_run_id,
    release_session_binding,
    session_key_hash_from_event,
)

def _load_tool_policy() -> dict[str, Any]:
    path = Path(__file__).with_name("session_run_policy.json")
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # pragma: no cover - package corruption
        raise RuntimeError(f"Cannot load ORCA session tool policy: {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError(f"ORCA session tool policy must be a JSON object: {path}")
    return payload


_TOOL_POLICY = _load_tool_policy()
CREATE_TOOL = str(_TOOL_POLICY.get("create_tool") or "create_orca_run")
RUN_OPTIONAL_TOOLS = {str(x) for x in (_TOOL_POLICY.get("run_optional_tools") or [])}
RUN_REQUIRED_TOOLS = {str(x) for x in (_TOOL_POLICY.get("run_required_tools") or [])}


def normalize_tool_name(value: Any) -> str:
    name = str(value or "").strip()
    if name.startswith("functions."):
        name = name.split(".", 1)[1]
    if "__" in name:
        name = name.rsplit("__", 1)[-1]
    return name


def _tool_name(event: dict[str, Any]) -> str:
    return normalize_tool_name(event.get("toolName") or event.get("tool") or event.get("name"))


def _maybe_json_object(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        text = value.strip()
        if text.startswith("{") and text.endswith("}"):
            try:
                parsed = json.loads(text)
                return parsed if isinstance(parsed, dict) else {}
            except Exception:
                return {}
    return {}


def _tool_result(event: dict[str, Any]) -> dict[str, Any]:
    for key in ("result", "toolResult", "response", "output", "structuredContent"):
        direct = _maybe_json_object(event.get(key))
        if direct:
            # OpenClaw/MCP may wrap structured JSON in content[].text.
            content = direct.get("content")
            if isinstance(content, list):
                for item in content:
                    if isinstance(item, dict):
                        nested = _maybe_json_object(item.get("text") or item.get("content") or item.get("value"))
                        if nested:
                            return nested
            return direct
    if "status" in event and ("data" in event or "summary" in event or "run_id" in event):
        return event
    return {}


def _result_run_id(payload: dict[str, Any]) -> str:
    for obj in (payload, payload.get("data") if isinstance(payload.get("data"), dict) else {}):
        if isinstance(obj, dict) and obj.get("run_id"):
            return str(obj.get("run_id") or "").strip()
    return ""


def _result_succeeded(payload: dict[str, Any]) -> bool:
    status = str(payload.get("status") or "").strip().lower()
    if not status and isinstance(payload.get("data"), dict):
        status = str(payload["data"].get("status") or "").strip().lower()
    return status in {"completed", "success", "ok"}


def bind_after_tool_call(event: dict[str, Any]) -> dict[str, Any]:
    """Create the immutable session binding after create_orca_run succeeds.

    Ordinary tool results are intentionally ignored: mentioning or inspecting a
    different run must never change a session binding.
    """

    tool_name = _tool_name(event)
    if tool_name != CREATE_TOOL:
        return {"action": "ignore", "reason": "not_create_tool"}
    payload = _tool_result(event)
    if not payload or not _result_succeeded(payload):
        return {"action": "ignore", "reason": "create_not_completed"}
    run_id = _result_run_id(payload)
    if not run_id or not run_exists(run_id):
        return {"action": "error", "reason": "create_result_missing_initialized_run"}
    binding = bind_session_to_run(event, run_id=run_id, source="create_orca_run_result", tool=tool_name)
    return {"action": "bound", **binding}


def evaluate_before_tool_call(event: dict[str, Any]) -> dict[str, Any]:
    tool_name = _tool_name(event)
    params = event.get("params")
    params = dict(params) if isinstance(params, dict) else {}

    if tool_name not in RUN_REQUIRED_TOOLS and tool_name not in RUN_OPTIONAL_TOOLS and tool_name != CREATE_TOOL:
        return {"action": "ignore", "tool_name": tool_name}

    if not session_key_hash_from_event(event):
        return {
            "action": "block",
            "tool_name": tool_name,
            "block_reason": "ORCA workflow requires a stable OpenClaw session identity; no sessionKey/sessionId was available.",
        }

    bound_run = get_session_bound_run_id(event)

    if tool_name == CREATE_TOOL:
        if bound_run:
            return {
                "action": "block",
                "tool_name": tool_name,
                "run_id": bound_run,
                "block_reason": f"This OpenClaw session is already bound to ORCA run {bound_run}. Continue using that run; do not create a second run in the same session.",
            }
        return {
            "action": "allow",
            "tool_name": tool_name,
            "params": params,
        }

    if tool_name in RUN_OPTIONAL_TOOLS:
        supplied = str(params.get("run_id") or "").strip()
        if supplied and bound_run and supplied != bound_run:
            return {
                "action": "block",
                "tool_name": tool_name,
                "run_id": bound_run,
                "block_reason": f"This session is bound to {bound_run}; refusing a conflicting run_id {supplied}.",
            }
        if supplied and not run_exists(supplied):
            return {
                "action": "block",
                "tool_name": tool_name,
                "block_reason": f"The requested run_id {supplied} is not an initialized ORCA run.",
            }
        # Shared tools keep their public signatures. Do not inject run_id into a
        # tool that may not accept it.
        return {
            "action": "allow",
            "tool_name": tool_name,
            "run_id": bound_run,
            "params": params,
        }

    if not bound_run:
        return {
            "action": "block",
            "tool_name": tool_name,
            "block_reason": "This session has no ORCA run. Call create_orca_run first; all files and background tasks must remain inside that one session-bound run.",
        }

    supplied = str(params.get("run_id") or "").strip()
    if supplied and supplied != bound_run:
        return {
            "action": "block",
            "tool_name": tool_name,
            "run_id": bound_run,
            "block_reason": f"This session is bound to {bound_run}; refusing a conflicting run_id {supplied}.",
        }
    if not run_exists(bound_run):
        return {
            "action": "block",
            "tool_name": tool_name,
            "block_reason": f"The session-bound run {bound_run} is missing or has no run_manifest.json.",
        }

    params["run_id"] = bound_run
    return {
        "action": "rewrite",
        "tool_name": tool_name,
        "run_id": bound_run,
        "params": params,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Enforce one OpenClaw session to one ORCA run.")
    parser.add_argument("--stdin-json", action="store_true")
    parser.add_argument("--bind-after-tool-call", action="store_true")
    parser.add_argument("--release", action="store_true")
    parser.add_argument("--reason", default="session_end")
    args = parser.parse_args()
    try:
        event = json.loads(sys.stdin.read() or "{}") if args.stdin_json else {}
        if not isinstance(event, dict):
            event = {}
    except Exception as exc:
        print(json.dumps({"action": "block", "block_reason": f"Invalid hook JSON: {type(exc).__name__}"}, ensure_ascii=False))
        return 0
    if args.release:
        print(json.dumps(release_session_binding(event, reason=args.reason), ensure_ascii=False))
        return 0
    if args.bind_after_tool_call:
        print(json.dumps(bind_after_tool_call(event), ensure_ascii=False))
        return 0
    print(json.dumps(evaluate_before_tool_call(event), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
