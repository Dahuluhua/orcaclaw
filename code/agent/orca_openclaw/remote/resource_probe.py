from __future__ import annotations

import re
import shlex
from typing import Any, Dict, Iterable, List, Optional, Tuple

from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.resources import resolve_job_resources
from orca_openclaw.remote.session_pool import get_session
from orca_openclaw.remote.ssh_session import SshSession

_UNAVAILABLE_STATE_MARKERS = {
    "down", "drain", "drained", "fail", "failed", "maint", "maintenance",
    "power", "planned", "plnd", "resv", "unknown",
}
_CORE_BUCKETS = (1, 2, 4, 8, 16, 32, 64, 128)


class RemoteProbeError(RuntimeError):
    pass


def probe_resource_capacity(profile: RemoteProfile) -> Dict[str, Any]:
    """Return compact read-only Slurm facts for model-side submission planning.

    The probe deliberately does not recommend ORCA resources. Capacity is a
    transient availability ceiling, not a target job size; the model/tool caller
    must choose the smallest resources sufficient for its actual calculation.
    """
    fallback = _resource_triplet(resolve_job_resources(profile))
    sched = dict(profile.scheduler or {})
    partition = str(sched.get("partition") or "").strip() or None
    base = {
        "profile": profile.name,
        "host_key": profile.host_key,
        "partition": partition,
        "configured_default_resources": fallback,
        "submission_modes": ["single", "array", "pack"],
    }
    try:
        session = get_session(profile)
        tools = _available_tools(session, ["sinfo", "scontrol", "squeue", "sbatch", "sacct", "scancel"])
        hostname = _run(session, "hostname", timeout=10)[1].strip()
        orca_runtime = _orca_runtime_facts(session, profile)
        sinfo_facts = _sinfo_facts(session, partition) if tools.get("sinfo") else {}
        nodes = _probe_nodes(session, partition) if tools.get("scontrol") else []
        usable = [n for n in nodes if _node_is_usable(n)]
        best_nodes = _best_nodes(usable, limit=5)
        queue = _user_queue_facts(session) if tools.get("squeue") else {}
        partition_state_counts = _state_counts(nodes, sinfo_facts)
        capacity = {
            "mixed_idle_cores_estimate": _partition_free_cores(usable, sinfo_facts),
            "best_nodes": [
                {
                    "name": n.get("name"),
                    "state": n.get("state"),
                    "idle_cores": n.get("free_cores"),
                    "free_mem_mb": n.get("free_memory_mb"),
                }
                for n in best_nodes
            ],
            "fit_counts_by_cores": _fit_counts(usable),
        }
        limits = _limits_from_nodes(nodes, sinfo_facts)
        remote_resources = {
            **base,
            "hostname": hostname or None,
            "scheduler": {"type": "slurm", "tools": tools},
            "orca_runtime": orca_runtime,
            "partition_facts": {
                "name": partition,
                "states": partition_state_counts,
                "total_nodes": len(nodes) or _sum_nodes(sinfo_facts.get("partition_rows") or []),
                "total_cpus": sinfo_facts.get("partition_total_cores") or limits.get("partition_total_cores"),
                "def_mem_per_cpu_mb": _partition_def_mem_per_cpu(session, partition),
                "oversubscribe": _partition_oversubscribe(session, partition),
            },
            "node_shape": {
                "per_node_cores": limits.get("per_node_cores"),
                "per_node_memory_mb": limits.get("per_node_memory_mb"),
            },
            "capacity": capacity,
            "user_queue": queue,
        }
        return {
            "status": "completed",
            "summary": (
                "Remote Slurm facts were probed; reported capacity is availability, "
                "not a resource recommendation."
            ),
            "remote_resources": remote_resources,
        }
    except Exception as exc:
        return {
            "status": "observed",
            "summary": (
                "Remote resource probe was incomplete; configured defaults are the "
                "planning baseline, not evidence that a larger request is needed."
            ),
            "remote_resources": {**base, "probe_error": {"type": type(exc).__name__, "message": str(exc)[-500:]}},
        }


def _run(session: SshSession, command: str, *, timeout: int = 20) -> Tuple[int, str, str]:
    return session.exec(command, check=False, timeout=timeout)


def _available_tools(session: SshSession, names: Iterable[str]) -> Dict[str, bool]:
    out: Dict[str, bool] = {}
    for name in names:
        code, _, _ = _run(session, "command -v " + shlex.quote(name) + " >/dev/null 2>&1", timeout=10)
        out[name] = code == 0
    return out


def _orca_runtime_facts(session: SshSession, profile: RemoteProfile) -> Dict[str, Any]:
    """Probe the configured executable itself; config path names are not version evidence."""

    runner = dict(profile.runner or {})
    orca_dir = str(runner.get("orca_dir") or "").rstrip("/")
    executable = f"{orca_dir}/orca" if orca_dir else "orca"
    script_lines = ["set +u", *[str(line) for line in (runner.get("module_setup") or [])]]
    script_lines.append(
        f"{shlex.quote(executable)} --version 2>&1 | grep -m1 'Program Version'"
    )
    command = "bash -lc " + shlex.quote("\n".join(script_lines))
    _code, stdout, stderr = _run(session, command, timeout=30)
    banner = next((line.strip() for line in stdout.splitlines() if "Program Version" in line), "")
    match = re.search(
        r"Program\s+Version\s+"
        r"(?P<version>(?P<major>[0-9]+)(?:\.[0-9]+){1,3}(?:[-+._A-Za-z0-9]*)?)",
        banner,
    )
    if match:
        return {
            "status": "available",
            "version": match.group("version"),
            "version_major": int(match.group("major")),
            "banner": banner[:200],
        }
    return {
        "status": "unavailable",
        "error": str(stderr or stdout or "ORCA version banner was not returned")[-300:],
    }


def _user_queue_facts(session: SshSession) -> Dict[str, Any]:
    code, out, _ = _run(session, 'squeue -h -u "$USER" -o "%i|%T|%R|%P|%j|%M|%l|%S" 2>/dev/null || true', timeout=20)
    running = 0
    pending = 0
    reasons: Dict[str, int] = {}
    samples: List[Dict[str, str]] = []
    for line in out.splitlines():
        parts = line.strip().split("|")
        if len(parts) < 8:
            continue
        state = parts[1].upper()
        if state == "RUNNING":
            running += 1
        elif state == "PENDING":
            pending += 1
            reason = parts[2] or "unknown"
            reasons[reason] = reasons.get(reason, 0) + 1
            if len(samples) < 5:
                samples.append({"job_id": parts[0], "reason": reason, "partition": parts[3], "name": parts[4], "start_time": parts[7]})
    return {"running": running, "pending": pending, "pending_reasons": reasons, "pending_samples": samples}


def _sinfo_facts(session: SshSession, partition: Optional[str]) -> Dict[str, Any]:
    cmd = "sinfo -h"
    if partition:
        cmd += " -p " + shlex.quote(partition)
    cmd += ' -o "%P|%a|%D|%t|%c|%m|%C"'
    code, out, _ = _run(session, cmd, timeout=20)
    if code != 0:
        return {}
    rows: List[Dict[str, Any]] = []
    total_idle = total_alloc = total_other = total_cpus = 0
    for line in out.splitlines():
        parts = line.strip().split("|")
        if len(parts) < 7:
            continue
        cpu_state = _parse_sinfo_cpu_state(parts[6])
        total_alloc += int(cpu_state.get("allocated") or 0)
        total_idle += int(cpu_state.get("idle") or 0)
        total_other += int(cpu_state.get("other") or 0)
        total_cpus += int(cpu_state.get("total") or 0)
        rows.append({"partition": parts[0].replace("*", ""), "availability": parts[1], "nodes": _positive_int(parts[2]), "state": parts[3], "cpus_per_node": _positive_int(parts[4]), "memory_per_node_mb": _positive_int(parts[5])})
    return {
        "partition_rows": rows,
        "partition_free_cores_estimate": total_idle if total_idle else None,
        "partition_allocated_cores_estimate": total_alloc if total_alloc else None,
        "partition_other_cores_estimate": total_other if total_other else None,
        "partition_total_cores": total_cpus if total_cpus else None,
    }


def _parse_sinfo_cpu_state(text: str) -> Dict[str, Optional[int]]:
    parts = str(text or "").strip().split("/")
    vals = [_positive_int(p) for p in parts]
    while len(vals) < 4:
        vals.append(None)
    return {"allocated": vals[0], "idle": vals[1], "other": vals[2], "total": vals[3]}


def _probe_nodes(session: SshSession, partition: Optional[str]) -> List[Dict[str, Any]]:
    code, out, err = _run(session, "scontrol show nodes -o", timeout=30)
    if code != 0:
        raise RemoteProbeError((err or out or "scontrol show nodes failed")[-500:])
    nodes: List[Dict[str, Any]] = []
    for line in out.splitlines():
        fields = _parse_kv_line(line)
        if not fields:
            continue
        partitions = str(fields.get("Partitions") or fields.get("Partition") or "")
        if partition and partition not in {p.strip() for p in partitions.split(",") if p.strip()}:
            continue
        cputot = _positive_int(fields.get("CPUTot")) or _positive_int(fields.get("CPUEfctv")) or 0
        cpualloc = _positive_int(fields.get("CPUAlloc")) or 0
        realmem = _positive_int(fields.get("RealMemory")) or 0
        allocmem = _positive_int(fields.get("AllocMem"))
        free_cores = max(0, cputot - cpualloc)
        free_memory = max(0, realmem - allocmem) if realmem and allocmem is not None else (realmem or None)
        nodes.append({
            "name": fields.get("NodeName"),
            "state": fields.get("State"),
            "partitions": partitions,
            "total_cores": cputot or None,
            "allocated_cores": cpualloc,
            "free_cores": free_cores,
            "real_memory_mb": realmem or None,
            "allocated_memory_mb": allocmem,
            "free_memory_mb": free_memory,
        })
    return nodes


def _parse_kv_line(line: str) -> Dict[str, str]:
    return {m.group(1): m.group(2) for m in re.finditer(r"(\w+)=([^\s]+)", line or "")}


def _node_is_usable(node: Dict[str, Any]) -> bool:
    if int(node.get("free_cores") or 0) <= 0:
        return False
    state_text = str(node.get("state") or "").lower()
    markers = {p for p in re.split(r"[+~,]", state_text) if p}
    return not bool(markers & _UNAVAILABLE_STATE_MARKERS)


def _best_node(nodes: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    best = _best_nodes(nodes, limit=1)
    return best[0] if best else None


def _best_nodes(nodes: List[Dict[str, Any]], limit: int = 5) -> List[Dict[str, Any]]:
    return sorted(nodes, key=lambda n: (int(n.get("free_cores") or 0), int(n.get("free_memory_mb") or 0)), reverse=True)[:limit]


def _partition_free_cores(nodes: List[Dict[str, Any]], sinfo_facts: Dict[str, Any]) -> Optional[int]:
    total = sum(int(n.get("free_cores") or 0) for n in nodes)
    return total if total > 0 else sinfo_facts.get("partition_free_cores_estimate")


def _limits_from_nodes(nodes: List[Dict[str, Any]], sinfo_facts: Dict[str, Any]) -> Dict[str, Optional[int]]:
    per_node_cores = max([int(n.get("total_cores") or 0) for n in nodes] or [0]) or None
    per_node_memory = max([int(n.get("real_memory_mb") or 0) for n in nodes] or [0]) or None
    return {"single_job_max_cores": per_node_cores, "per_node_cores": per_node_cores, "per_node_memory_mb": per_node_memory, "partition_total_cores": sinfo_facts.get("partition_total_cores")}


def _fit_counts(nodes: List[Dict[str, Any]]) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for cores in _CORE_BUCKETS:
        out[str(cores)] = sum(1 for n in nodes if int(n.get("free_cores") or 0) >= cores)
    return out


def _state_counts(nodes: List[Dict[str, Any]], sinfo_facts: Dict[str, Any]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    if nodes:
        for node in nodes:
            state = str(node.get("state") or "unknown").split("+")[0].lower()
            counts[state] = counts.get(state, 0) + 1
        return counts
    for row in sinfo_facts.get("partition_rows") or []:
        state = str(row.get("state") or "unknown").lower()
        counts[state] = counts.get(state, 0) + int(row.get("nodes") or 0)
    return counts


def _sum_nodes(rows: List[Dict[str, Any]]) -> Optional[int]:
    total = sum(int(r.get("nodes") or 0) for r in rows)
    return total or None


def _partition_def_mem_per_cpu(session: SshSession, partition: Optional[str]) -> Optional[int]:
    if not partition:
        return None
    code, out, _ = _run(session, "scontrol show partition " + shlex.quote(partition) + " 2>/dev/null || true", timeout=20)
    m = re.search(r"DefMemPerCPU=(\d+)", out or "")
    return int(m.group(1)) if m else None


def _partition_oversubscribe(session: SshSession, partition: Optional[str]) -> Optional[bool]:
    if not partition:
        return None
    code, out, _ = _run(session, "scontrol show partition " + shlex.quote(partition) + " 2>/dev/null || true", timeout=20)
    m = re.search(r"OverSubscribe=([^\s]+)", out or "")
    if not m:
        return None
    return m.group(1).upper() not in {"NO", "FALSE", "0"}


def _resource_triplet(resources: Dict[str, Any]) -> Dict[str, int]:
    nprocs = int(_positive_int(resources.get("nprocs")) or 1)
    scheduler_cores = int(_positive_int(resources.get("scheduler_cores")) or nprocs)
    maxcore = int(_positive_int(resources.get("maxcore_mb")) or 3000)
    return {"nprocs": nprocs, "scheduler_cores": scheduler_cores, "maxcore_mb": maxcore}


def _positive_int(value: Any) -> Optional[int]:
    if value is None or value == "":
        return None
    try:
        parsed = int(str(value).strip())
    except Exception:
        return None
    return parsed if parsed > 0 else None
