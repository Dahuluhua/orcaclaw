from __future__ import annotations

import re
import shlex
from typing import Any, Dict, Optional

from orca_openclaw.remote.ssh_session import SshSession

_ACTIVE = {"PENDING", "RUNNING", "CONFIGURING", "COMPLETING", "SUSPENDED"}
_TERMINAL_OK = {"COMPLETED"}
_TERMINAL_BAD = {"FAILED", "CANCELLED", "TIMEOUT", "OUT_OF_MEMORY", "NODE_FAIL", "PREEMPTED", "BOOT_FAIL", "DEADLINE"}


def inspect_slurm_job(session: SshSession, slurm_job_id: str) -> Dict[str, Any]:
    job_id = str(slurm_job_id or "").strip()
    if not job_id:
        return {"available": False, "state": "UNKNOWN", "reason": "missing_slurm_job_id"}

    fields = "%i|%T|%R|%P|%j|%M|%l|%D|%S|%N"
    cmd = "squeue -h -j " + shlex.quote(job_id) + " -o " + shlex.quote(fields) + " 2>/dev/null || true"
    code, out, err = session.exec(cmd, check=False, timeout=20)
    lines = [line.strip() for line in out.splitlines() if line.strip()]
    if lines:
        line = lines[0]
        parts = line.split("|", 9)
        while len(parts) < 10:
            parts.append("")
        state = _clean_state(parts[1])
        return {
            "available": True,
            "source": "squeue",
            "job_id": parts[0],
            "state": state,
            "reason": parts[2] or None,
            "partition": parts[3] or None,
            "name": parts[4] or None,
            "elapsed": parts[5] or None,
            "time_limit": parts[6] or None,
            "nodes": _to_int(parts[7]),
            "start_time": parts[8] or None,
            "nodelist": parts[9] or None,
            "is_active": state in _ACTIVE,
            "is_terminal": state not in _ACTIVE,
        }

    acct = _inspect_sacct(session, job_id)
    if acct.get("available"):
        return acct
    return {"available": False, "source": "none", "job_id": job_id, "state": "UNKNOWN", "reason": "not_found_in_squeue_or_sacct"}


def cancel_slurm_job(session: SshSession, slurm_job_id: str) -> Dict[str, Any]:
    job_id = str(slurm_job_id or "").strip()
    if not job_id:
        return {"cancelled": False, "reason": "missing_slurm_job_id"}
    code, out, err = session.exec("scancel " + shlex.quote(job_id), check=False, timeout=20)
    return {"cancelled": code == 0, "exit_code": code, "stdout": out[-500:], "stderr": err[-500:]}


def _inspect_sacct(session: SshSession, job_id: str) -> Dict[str, Any]:
    fmt = "JobIDRaw,State,ExitCode,Elapsed,AllocTRES,NodeList,Start,End"
    cmd = "sacct -n -P -j " + shlex.quote(job_id) + " --format=" + shlex.quote(fmt) + " 2>/dev/null || true"
    code, out, err = session.exec(cmd, check=False, timeout=30)
    rows = [line.strip() for line in out.splitlines() if line.strip()]
    if not rows:
        return {"available": False}
    # Prefer the top-level job row over batch/extern/step rows.
    chosen = None
    for row in rows:
        jid = row.split("|", 1)[0]
        if jid == job_id:
            chosen = row
            break
    if chosen is None:
        chosen = rows[0]
    parts = chosen.split("|")
    while len(parts) < 8:
        parts.append("")
    state = _clean_state(parts[1])
    return {
        "available": True,
        "source": "sacct",
        "job_id": parts[0],
        "state": state,
        "reason": None,
        "exit_code": parts[2] or None,
        "elapsed": parts[3] or None,
        "allocated_tres": parts[4] or None,
        "nodelist": parts[5] or None,
        "start_time": parts[6] or None,
        "end_time": parts[7] or None,
        "is_active": state in _ACTIVE,
        "is_terminal": state not in _ACTIVE,
    }


def state_to_submission_state(slurm: Dict[str, Any]) -> str:
    state = _clean_state(slurm.get("state"))
    if state == "PENDING":
        return "pending"
    if state in {"RUNNING", "CONFIGURING", "COMPLETING", "SUSPENDED"}:
        return "running"
    if state in _TERMINAL_OK:
        return "completed"
    if state in _TERMINAL_BAD:
        return "cancelled" if state == "CANCELLED" else "failed"
    return "observed"


def _clean_state(value: Any) -> str:
    text = str(value or "UNKNOWN").strip().upper()
    text = re.sub(r"\s+", "_", text)
    # sacct may return e.g. CANCELLED by 12345.
    return text.split()[0].rstrip("+")


def _to_int(value: Any) -> Optional[int]:
    try:
        return int(str(value).strip())
    except Exception:
        return None
