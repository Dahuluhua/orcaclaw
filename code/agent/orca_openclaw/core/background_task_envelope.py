from __future__ import annotations

from typing import Any, Optional


BACKGROUND_TASK_ENVELOPE_PROTOCOL = "background_task_envelope_v1"


def make_background_task_envelope(
    *,
    task_id: str,
    kind: str,
    state: str = "running",
    first_tool: str,
    id_arg_name: str,
    run_id: Optional[str] = None,
    label: Optional[str] = None,
    inspect_args: Optional[dict[str, Any]] = None,
    metadata: Optional[dict[str, Any]] = None,
    end_turn: bool = True,
) -> dict[str, Any]:
    """Return the shared durable-background-work envelope.

    Any present or future tool that starts durable asynchronous work must use
    this contract (or a backwards-compatible successor) under
    ``data.background_task`` / ``data.background_tasks``. The OpenClaw plugin
    binds the task to the trusted session context, the shared lifecycle engine
    owns running/recovering/terminal state, and the Gateway wake bridge later
    delivers completion to the same session.
    """

    clean_args = dict(inspect_args or {})
    clean_args.setdefault(id_arg_name, task_id)
    if run_id is not None:
        clean_args.setdefault("run_id", run_id)
    out: dict[str, Any] = {
        "task_id": str(task_id),
        "kind": str(kind),
        "state": str(state or "running"),
        "first_tool": str(first_tool),
        "inspect_tool": str(first_tool),
        "id_arg_name": str(id_arg_name),
        "inspect_args": {str(k): v for k, v in clean_args.items() if v is not None},
        "label": str(label or kind),
        "protocol": BACKGROUND_TASK_ENVELOPE_PROTOCOL,
        "turn_boundary": "end_current_agent_run" if end_turn else "continue_independent_work",
        "resume_on": "same_session_wake",
    }
    if run_id is not None:
        out["run_id"] = run_id
    if metadata:
        out["metadata"] = {str(k): v for k, v in metadata.items() if v is not None}
    return out
