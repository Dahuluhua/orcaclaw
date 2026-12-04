from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from .run_store import run_dir, safe_artifact_relpath

ALLOWED_STATUS = {"completed", "observed", "missing", "missing_input", "blocked", "failed"}


@dataclass
class ArtifactRef:
    """Small prompt-facing artifact reference returned by ORCA MCP tools."""

    kind: str
    relpath: str
    name: Optional[str] = None

    def to_dict(self) -> Dict[str, str]:
        clean_relpath = safe_artifact_relpath(self.relpath, default_dir="")
        data = {"kind": str(self.kind), "relpath": clean_relpath}
        if self.name:
            data["name"] = str(self.name)
        return data


@dataclass
class ToolResult:
    """Stable ORCA MCP tool result envelope.

    The envelope is intentionally generic. Each tool is responsible for building
    its own compact prompt-facing payload before calling result(); this module no
    longer removes fields by key name with a global blacklist.
    """

    status: str
    summary: str
    run_id: Optional[str] = None
    artifacts: List[ArtifactRef] = field(default_factory=list)
    data: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        status = self.status if self.status in ALLOWED_STATUS else "observed"
        clean_data = _clean_value(self.data)
        result: Dict[str, Any] = {
            "status": status,
            "summary": str(self.summary or ""),
        }
        if self.run_id:
            result["run_id"] = str(self.run_id)
        if self.artifacts:
            if self.run_id:
                result["artifact_read_root"] = str(run_dir(self.run_id) / "artifacts")
            result["artifacts"] = [a.to_dict() for a in self.artifacts]
        if clean_data:
            result["data"] = clean_data
        return result


def artifact(kind: str, relpath: str, name: Optional[str] = None) -> ArtifactRef:
    return ArtifactRef(kind=kind, relpath=relpath, name=name)


def result(tool_status: str, tool_summary: str, *, run_id: Optional[str] = None, artifacts: Optional[List[ArtifactRef]] = None, **data: Any) -> Dict[str, Any]:
    """Build a stable MCP tool result envelope.

    Some backend helpers also return their own ``status``/``summary`` fields.
    They are backend-local metadata, not a second tool-result envelope.  Accept
    them in ``**data`` without raising ``got multiple values for argument
    'status'`` and drop them so prompt-facing output has exactly one top-level
    status and summary.
    """
    clean_data = dict(data)
    clean_data.pop("status", None)
    clean_data.pop("summary", None)
    return ToolResult(status=tool_status, summary=tool_summary, run_id=run_id, artifacts=artifacts or [], data=clean_data).to_dict()


def _clean_value(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): _clean_value(v) for k, v in value.items() if v is not None}
    if isinstance(value, list):
        return [_clean_value(x) for x in value]
    return value
