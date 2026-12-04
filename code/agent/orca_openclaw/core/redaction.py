from __future__ import annotations

import re
from typing import Any

# Prompt-facing tool output should never preserve secrets, host config,
# gateway tokens, API keys, or private key blobs. This is intentionally simple
# and conservative; extractor-stage redaction can become stricter later.
_SECRET_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"(?i)(api[_-]?key|token|secret|password|passwd)\s*[:=]\s*[^\s,;]+"), r"\1=<redacted>"),
    (re.compile(r"(?i)(authorization\s*:\s*bearer)\s+[^\s,;]+"), r"\1 <redacted>"),
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----.*?-----END [A-Z ]*PRIVATE KEY-----", re.DOTALL), "<redacted private key>"),
    (re.compile(r"(?i)(ssh_config|rsa|private_key|identityfile)\s*[:=]\s*[^\n]+"), r"\1=<redacted>"),
]

# Avoid leaking incidental home/config paths embedded in free text. Structured
# ToolResult.artifact_read_root is intentionally emitted elsewhere for direct
# access to project-local run artifacts and does not pass through this text filter.
_ABSOLUTE_PATH_RE = re.compile(r"(?<![\w.])(?:/[A-Za-z0-9_.@+\-]+){3,}")
_WIN_ABSOLUTE_PATH_RE = re.compile(r"[A-Za-z]:\\(?:[^\\\n\r]+\\){2,}[^\\\n\r ]*")


def redact_text(text: str, *, max_chars: int | None = None) -> str:
    out = str(text or "")
    for pattern, repl in _SECRET_PATTERNS:
        out = pattern.sub(repl, out)
    out = _ABSOLUTE_PATH_RE.sub("<redacted-path>", out)
    out = _WIN_ABSOLUTE_PATH_RE.sub("<redacted-path>", out)
    if max_chars is not None and len(out) > max_chars:
        return out[: max(0, max_chars)].rstrip() + "\n..."
    return out


def redact_value(value: Any, *, max_string_chars: int = 2000) -> Any:
    if isinstance(value, dict):
        clean: dict[str, Any] = {}
        for key, item in value.items():
            key_s = str(key)
            if _is_sensitive_key(key_s):
                clean[key_s] = "<redacted>"
            else:
                clean[key_s] = redact_value(item, max_string_chars=max_string_chars)
        return clean
    if isinstance(value, list):
        return [redact_value(item, max_string_chars=max_string_chars) for item in value]
    if isinstance(value, str):
        return redact_text(value, max_chars=max_string_chars)
    return value


def _is_sensitive_key(key: str) -> bool:
    norm = key.lower().replace("-", "_")
    return any(part in norm for part in ["token", "secret", "password", "passwd", "api_key", "apikey", "private_key", "identityfile"])
