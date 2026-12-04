from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
import time
import uuid
from pathlib import Path
from typing import Any, Optional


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


def _dig(obj: Any, path: list[str], default: Any = None) -> Any:
    cur = obj
    for key in path:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(key)
    return default if cur is None else cur




def _session_key_is_main(value: Any) -> bool:
    key = str(value or "").strip()
    if key == "main":
        return True
    parts = key.split(":")
    return len(parts) == 3 and parts[0] == "agent" and parts[2] == "main"


def _session_agent_from_key(value: Any) -> str:
    """Return the agent segment from any canonical agent session key.

    OpenClaw session keys are not limited to the legacy three-segment form.
    Dashboard and other scoped sessions may append one or more routing
    segments, for example ``agent:main:dashboard:<uuid>``.  The agent is
    always the second non-empty segment of a canonical ``agent:*`` key.
    """

    parts = str(value or "").strip().split(":")
    if len(parts) >= 3 and parts[0] == "agent" and parts[1]:
        return parts[1]
    return ""


def _session_record_for_key(obj: Any, expected_key: str) -> Optional[dict[str, Any]]:
    if isinstance(obj, dict):
        for key_name in ("key", "sessionKey", "session_key"):
            value = obj.get(key_name)
            if isinstance(value, str) and value.strip() == expected_key:
                return obj
        for name in ("session", "payload", "result", "data"):
            found = _session_record_for_key(obj.get(name), expected_key)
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


def _first_string(obj: dict[str, Any], names: tuple[str, ...]) -> str:
    for name in names:
        value = obj.get(name)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return ""



def _session_busy(record: dict[str, Any], describe: Optional[dict[str, Any]] = None) -> tuple[bool, str]:
    """Return whether a background callback should be deferred for this session.

    `sessions.send` queues behind active work.  Background tasks can finish while
    the same dashboard session is already executing another model/tool turn;
    blindly injecting every completion then grows queueDepth and repeatedly sends
    the same large session context to the provider.  Treat an authoritative active
    run/running status as backpressure and retry from the durable wake scanner.
    """

    describe = describe if isinstance(describe, dict) else {}
    active_values = [
        record.get("hasActiveRun"),
        record.get("has_active_run"),
        _dig(describe, ["payload", "session", "hasActiveRun"]),
        _dig(describe, ["payload", "session", "has_active_run"]),
    ]
    if any(value is True for value in active_values):
        return True, "has_active_run"

    status = (
        _first_string(record, ("status", "state", "runStatus", "run_status"))
        or str(_dig(describe, ["payload", "session", "status"], "") or "").strip()
    ).casefold()
    if status in {"running", "processing", "queued", "busy"}:
        return True, f"status:{status}"
    return False, status or "idle_or_unknown"

def _read_json(path: str | Path | None) -> dict[str, Any]:
    if not path:
        return {}
    try:
        p = Path(str(path)).expanduser()
        if not p.exists():
            return {}
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


def _redact(value: Any) -> Any:
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if str(k).lower() in {"token", "password", "apikey", "api_key", "authorization"}:
                out[k] = "<redacted>" if v else ""
            else:
                out[k] = _redact(v)
        return out
    if isinstance(value, list):
        return [_redact(v) for v in value]
    return value


def _load_openclaw_config(gateway: dict[str, Any], plugin_config: dict[str, Any]) -> dict[str, Any]:
    bg = plugin_config.get("backgroundWake") if isinstance(plugin_config.get("backgroundWake"), dict) else {}
    candidates = [
        gateway.get("openclawConfigPath"),
        bg.get("openclawConfigPath"),
        os.environ.get("OPENCLAW_CONFIG_PATH"),
        os.path.expanduser("~/.openclaw/openclaw.json"),
    ]
    for candidate in candidates:
        cfg = _read_json(candidate)
        if cfg:
            return cfg
    return {}


def _gateway_settings(payload: dict[str, Any]) -> dict[str, Any]:
    plugin_config = payload.get("pluginConfig") if isinstance(payload.get("pluginConfig"), dict) else {}
    gateway = payload.get("gateway") if isinstance(payload.get("gateway"), dict) else {}
    cfg = _load_openclaw_config(gateway, plugin_config)
    cfg_gateway = cfg.get("gateway") if isinstance(cfg.get("gateway"), dict) else {}
    cfg_auth = cfg_gateway.get("auth") if isinstance(cfg_gateway.get("auth"), dict) else {}

    token = (
        gateway.get("token")
        or os.environ.get("OPENCLAW_GATEWAY_TOKEN")
        or cfg_auth.get("token")
        or ""
    )
    port = gateway.get("port") or cfg_gateway.get("port") or 18789
    try:
        port = int(port)
    except Exception:
        port = 18789
    url = gateway.get("url") or os.environ.get("OPENCLAW_GATEWAY_URL") or f"ws://127.0.0.1:{port}"

    bg = plugin_config.get("backgroundWake") if isinstance(plugin_config.get("backgroundWake"), dict) else {}
    connect_timeout_ms = gateway.get("connectTimeoutMs") or bg.get("connectTimeoutMs") or 10000
    request_timeout_ms = gateway.get("requestTimeoutMs") or bg.get("requestTimeoutMs") or 30000
    try:
        connect_timeout_ms = int(connect_timeout_ms)
    except Exception:
        connect_timeout_ms = 10000
    try:
        request_timeout_ms = int(request_timeout_ms)
    except Exception:
        request_timeout_ms = 30000

    return {
        "url": str(url),
        "token": str(token),
        "port": port,
        "connectTimeoutMs": max(1000, min(connect_timeout_ms, 60000)),
        "requestTimeoutMs": max(1000, min(request_timeout_ms, 120000)),
        "configLoaded": bool(cfg),
    }


class GatewayRpcClient:
    def __init__(self, *, url: str, token: str, connect_timeout: float, request_timeout: float):
        self.url = url
        self.token = token
        self.connect_timeout = connect_timeout
        self.request_timeout = request_timeout
        self.ws = None
        self.counter = 0
        self.events: list[dict[str, Any]] = []

    async def __aenter__(self):
        try:
            import websockets  # type: ignore
        except Exception as exc:  # pragma: no cover - depends on runtime env
            raise RuntimeError(
                "missing Python dependency 'websockets'; install with: python -m pip install websockets"
            ) from exc
        self.ws = await asyncio.wait_for(websockets.connect(self.url, max_size=16 * 1024 * 1024), timeout=self.connect_timeout)
        await self._connect()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.ws is not None:
            await self.ws.close()

    async def _recv(self, timeout: Optional[float] = None) -> dict[str, Any]:
        assert self.ws is not None
        raw = await asyncio.wait_for(self.ws.recv(), timeout=timeout or self.request_timeout)
        data = json.loads(raw)
        return data if isinstance(data, dict) else {"value": data}

    async def _send(self, frame: dict[str, Any]) -> None:
        assert self.ws is not None
        await self.ws.send(json.dumps(frame, ensure_ascii=False))

    async def _connect(self) -> None:
        # Gateway usually sends connect.challenge first. Accept but do not require
        # it so the helper stays compatible with minor protocol changes.
        try:
            first = await self._recv(timeout=self.connect_timeout)
            if first.get("type") == "event":
                self.events.append(_redact(first))
        except asyncio.TimeoutError:
            pass

        req_id = f"connect-{uuid.uuid4().hex[:8]}"
        await self._send(
            {
                "type": "req",
                "id": req_id,
                "method": "connect",
                "params": {
                    "minProtocol": 4,
                    "maxProtocol": 4,
                    "client": {
                        "id": "gateway-client",
                        "version": "0.0.1",
                        "platform": sys.platform,
                        "mode": "backend",
                    },
                    "role": "operator",
                    "scopes": ["operator.read", "operator.write"],
                    "caps": [],
                    "commands": [],
                    "permissions": {},
                    "auth": {"token": self.token},
                    "locale": "zh-CN",
                    "userAgent": "orca-background-completion-notifier/0.1",
                },
            }
        )
        deadline = time.monotonic() + self.request_timeout
        while True:
            remaining = max(0.1, deadline - time.monotonic())
            msg = await self._recv(timeout=remaining)
            if msg.get("type") == "event":
                self.events.append(_redact(msg))
                continue
            if msg.get("type") == "res" and msg.get("id") == req_id:
                if not msg.get("ok"):
                    raise RuntimeError(f"gateway connect failed: {json.dumps(_redact(msg), ensure_ascii=False)}")
                return

    async def rpc(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        self.counter += 1
        req_id = f"rpc-{self.counter}-{uuid.uuid4().hex[:8]}"
        await self._send({"type": "req", "id": req_id, "method": method, "params": params})
        deadline = time.monotonic() + self.request_timeout
        while True:
            remaining = max(0.1, deadline - time.monotonic())
            msg = await self._recv(timeout=remaining)
            if msg.get("type") == "event":
                self.events.append(_redact(msg))
                continue
            if msg.get("type") == "res" and msg.get("id") == req_id:
                return msg


async def _send_completion(payload: dict[str, Any]) -> dict[str, Any]:
    settings = _gateway_settings(payload)
    key = payload.get("key") or _dig(payload, ["item", "sessionKey"])
    message = payload.get("message")
    idempotency_key = payload.get("idempotencyKey") or _dig(payload, ["item", "idempotency_key"])
    if not key:
        return {"ok": False, "reason": "missing_session_key"}
    if not message:
        return {"ok": False, "reason": "missing_message"}
    if not settings.get("token"):
        return {
            "ok": False,
            "reason": "missing_gateway_token",
            "gateway": _redact(settings),
        }

    connect_timeout = settings["connectTimeoutMs"] / 1000.0
    request_timeout = settings["requestTimeoutMs"] / 1000.0
    async with GatewayRpcClient(
        url=settings["url"],
        token=settings["token"],
        connect_timeout=connect_timeout,
        request_timeout=request_timeout,
    ) as client:
        describe = await client.rpc("sessions.describe", {"key": key})
        if not describe.get("ok"):
            return {
                "ok": False,
                "reason": "sessions.describe_failed",
                "gateway": _redact(settings),
                "describe": _redact(describe),
                "events": client.events[-5:],
            }
        if _session_key_is_main(key):
            return {
                "ok": False,
                "reason": "refusing_main_session_delivery",
                "gateway": _redact(settings),
                "events": client.events[-5:],
            }
        record = _session_record_for_key(describe, str(key))
        if record is None:
            return {
                "ok": False,
                "reason": "sessions.describe_binding_mismatch",
                "gateway": _redact(settings),
                "describe": _redact(describe),
                "events": client.events[-5:],
            }
        expected_session_id = str(_dig(payload, ["item", "sessionId"], "") or "").strip()
        expected_agent_id = str(_dig(payload, ["item", "agentId"], "") or "").strip()
        described_session_id = _first_string(record, ("sessionId", "session_id", "id"))
        described_agent_id = _first_string(record, ("agentId", "agent_id", "agent"))
        if expected_session_id and described_session_id != expected_session_id:
            return {
                "ok": False,
                "reason": "session_id_binding_mismatch",
                "expectedSessionId": expected_session_id,
                "describedSessionId": described_session_id or None,
                "events": client.events[-5:],
            }
        key_agent_id = _session_agent_from_key(key)
        effective_agent_id = described_agent_id or key_agent_id
        if expected_agent_id and effective_agent_id != expected_agent_id:
            return {
                "ok": False,
                "reason": "agent_id_binding_mismatch",
                "expectedAgentId": expected_agent_id,
                "describedAgentId": described_agent_id or None,
                "keyAgentId": key_agent_id or None,
                "events": client.events[-5:],
            }

        defer_when_busy = payload.get("deferWhenSessionBusy", True) is not False
        busy, busy_reason = _session_busy(record, describe)
        if defer_when_busy and busy:
            return {
                "ok": False,
                "deferred": True,
                "reason": "session_busy_deferred",
                "busyReason": busy_reason,
                "describeStatus": _first_string(record, ("status", "state"))
                    or _dig(describe, ["payload", "session", "status"]),
                "describeHasActiveRun": record.get("hasActiveRun")
                    if "hasActiveRun" in record
                    else _dig(describe, ["payload", "session", "hasActiveRun"]),
                "gateway": _redact(settings),
                "events": client.events[-5:],
            }

        params = {"key": key, "message": str(message)}
        if idempotency_key:
            params["idempotencyKey"] = str(idempotency_key)
        sent = await client.rpc("sessions.send", params)
        if not sent.get("ok"):
            return {
                "ok": False,
                "reason": "sessions.send_failed",
                "gateway": _redact(settings),
                "describeStatus": _dig(describe, ["payload", "session", "status"]),
                "send": _redact(sent),
                "events": client.events[-5:],
            }
        payload_out = sent.get("payload") if isinstance(sent.get("payload"), dict) else {}
        return {
            "ok": True,
            "reason": "gateway_sessions_send_started",
            "runId": payload_out.get("runId"),
            "status": payload_out.get("status"),
            "messageSeq": payload_out.get("messageSeq"),
            "describeStatus": _dig(describe, ["payload", "session", "status"]),
            "describeHasActiveRun": _dig(describe, ["payload", "session", "hasActiveRun"]),
            "gateway": _redact(settings),
            "events": client.events[-5:],
        }


def send_completion(payload: dict[str, Any]) -> dict[str, Any]:
    try:
        return asyncio.run(_send_completion(payload))
    except Exception as exc:
        return {
            "ok": False,
            "reason": f"gateway_notify_exception:{type(exc).__name__}",
            "error": str(exc),
        }


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Send ORCA background completion messages to OpenClaw sessions through Gateway RPC sessions.send.")
    parser.add_argument("--stdin-json", action="store_true")
    args = parser.parse_args(argv)
    payload = _stdin_json() if args.stdin_json else {}
    result = send_completion(payload)
    _json_out(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
