"""Read-only, standard-library audit of archived ORCACLAW session evidence.

This script never imports the evaluation project and never invokes network/API code.
It reads only direct ``session/*.jsonl`` files, excluding calculation-artifact JSONL
files and excluding trajectory JSONL from the primary tool-call denominator.
All outputs are written below the user-supplied output directory.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable


DATASETS = {}

TOOL_CALL_FIELDS = [
    "dataset", "run", "task", "session_id", "session_relpath", "source_file", "source_line",
    "message_id", "tool_call_id", "tool_name", "category_current", "category_legacy", "arguments_sha256",
    "arguments_chars", "has_partial_args", "duplicate_call_id_in_session",
]
TOOL_RESULT_FIELDS = [
    "dataset", "run", "task", "session_id", "session_relpath", "source_file", "source_line",
    "message_id", "tool_call_id", "tool_name", "is_error", "status", "content_chars", "content_sha256",
]
SESSION_FIELDS = [
    "dataset", "run", "task", "session_id", "session_relpath", "raw_file", "trajectory_file", "pointer_file",
    "raw_sha256_before", "trajectory_sha256_before", "pointer_sha256_before", "raw_lines", "raw_records",
    "raw_message_records", "assistant_messages", "assistant_text_messages", "user_messages", "tool_result_messages",
    "primary_tool_calls", "explicit_planning_tool_calls", "candidate_planning_or_revision_messages", "primary_unique_tool_call_ids", "duplicate_tool_call_id_events", "unmatched_tool_results",
    "first_user_source_line", "first_user_is_completion_notice", "start_coverage_hint", "reset_events", "model_change_events", "raw_parse_errors", "raw_usage_input", "raw_usage_output",
    "raw_usage_cache_read", "raw_usage_cache_write", "raw_usage_total_tokens", "trajectory_records",
    "trajectory_parse_errors", "trajectory_model_completed_unique", "trajectory_usage_input", "trajectory_usage_output",
    "trajectory_usage_cache_read", "trajectory_usage_cache_write", "trajectory_usage_total", "trajectory_tool_meta_count",
    "raw_usage_component_sum", "raw_usage_reported_minus_components", "raw_usage_internal_mismatches", "trajectory_tool_meta_unique", "primary_minus_trajectory_tool_meta", "raw_minus_trajectory_usage_total", "raw_vs_trajectory_usage_total_percent", "warnings",
]
RUN_FIELDS = [
    "dataset", "run", "tasks_with_session", "sessions", "primary_tool_calls", "explicit_planning_tool_calls", "candidate_planning_or_revision_messages", "assistant_text_messages", "tool_results", "reset_events",
    "raw_usage_input", "raw_usage_output", "raw_usage_cache_read", "raw_usage_cache_write", "raw_usage_total_tokens",
    "trajectory_usage_input", "trajectory_usage_output", "trajectory_usage_cache_read", "trajectory_usage_cache_write",
    "trajectory_usage_total", "trajectory_tool_meta_count", "raw_parse_errors", "trajectory_parse_errors",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def stable_json(value: Any) -> str:
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)


def text_content(content: Any) -> str:
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return "" if content is None else str(content)
    return "\n".join(str(p.get("text", "")) for p in content if isinstance(p, dict) and p.get("type") == "text")


def status_of(content: Any, is_error: Any) -> str:
    text = text_content(content)
    try:
        obj = json.loads(text)
        if isinstance(obj, dict) and isinstance(obj.get("status"), str):
            return obj["status"]
    except (ValueError, TypeError):
        pass
    if is_error:
        return "tool_error"
    if re.search(r"\b(error|failed|blocked)\b", text[:250], re.I):
        return "inspect_response"
    return "unclassified"


def current_category(name: str, arguments: Any) -> str:
    """Conservative current mapping. It does not infer a planning action."""
    n = name.lower()
    a = stable_json(arguments).lower()
    exact = {
        "orca__query_orca_manual_kg": "knowledge_retrieval",
        "orca__query_wikipedia_background": "knowledge_retrieval",
        "orca__query_literature_guidance": "knowledge_retrieval",
        "orca__ingest_literature_papers": "literature_ingestion",
        "orca__list_literature_libraries": "literature_library_listing",
        "orca__search_local_geometry_files": "local_file_search",
        "orca__import_xyz_geometry_file_to_run": "workspace_preparation",
        "orca__molecular_prepare_geometries": "workspace_preparation",
        "orca__molecular_edit_geometries": "workspace_preparation",
        "orca__probe_remote_orca_resources": "resource_inspection",
        "orca__inspect_orca_electronic_structure": "result_inspection",
        "orca__resolve_orca_result_artifacts": "result_inspection",
        "orca__read_orca_output_pages": "result_inspection",
        "orca__read_orca_output_section": "result_inspection",
        "orca__retrieve_orca_output_evidence": "result_inspection",
        "orca__extract_orca_output_values": "result_inspection",
    }
    if n in exact:
        return exact[n]
    if n in {"read", "read_file"}:
        return "skill_read" if "skill.md" in a or "/skills/" in a or "\\skills\\" in a else "file_read"
    if "query" in n or "manual" in n or "wikipedia" in n or "literature" in n:
        return "knowledge_retrieval"
    if "search" in n:
        return "local_file_search" if any(x in n for x in ("local", "geometry", "file")) else "knowledge_retrieval"
    if "submit" in n or "execute" in n or "run_job" in n:
        return "compute_submission"
    if "cancel" in n:
        return "compute_cancellation"
    if "write" in n or "ensure_xyz" in n or "create_orca" in n or "add_xyz" in n:
        return "workspace_preparation"
    if any(x in n for x in ("inspect", "monitor", "status", "list_orca_remote")):
        return "status_inspection"
    if any(x in n for x in ("retrieve", "output", "analyse", "analyze", "extract")):
        return "result_inspection"
    return "other_tool"


def legacy_category(name: str, arguments: Any) -> str:
    """Legacy-compatible mapping, retained only for comparison with old CQE reports."""
    n = name.lower()
    a = stable_json(arguments).lower()
    if "query" in n or "search" in n or "manual" in n:
        return "knowledge_retrieval"
    if n in {"read", "read_file"}:
        return "skill_read" if "skill.md" in a or "/skills/" in a or "\\skills\\" in a else "file_read"
    if "submit" in n or "execute" in n or "run_job" in n:
        return "compute_submission"
    if "write" in n or "ensure_xyz" in n or "create_orca" in n:
        return "workspace_preparation"
    if "cancel" in n:
        return "compute_cancellation"
    if any(x in n for x in ("inspect", "monitor", "status")):
        return "status_inspection"
    if any(x in n for x in ("retrieve", "output", "analyse", "analyze")):
        return "result_inspection"
    return "other_tool"


def is_explicit_planning_tool(name: str) -> bool:
    """Only tool names whose purpose explicitly contains planning count here.

    Workspace setup (for example create_orca_run) is deliberately excluded.
    """
    return bool(re.search(r"(^|[_-])(plan|planning|plan_task|make_plan)([_-]|$)", name.lower()))


def is_candidate_planning_text(text: str) -> bool:
    """Compatibility signal matching the existing report's candidate-only heuristic."""
    return bool(re.search(r"\b(plan|first|next|workflow|branch|instead|revise|change|let me|need to)\b", text, re.I))


def write_csv(path: Path, rows: Iterable[dict[str, Any]], fields: list[str] | None = None) -> None:
    rows = list(rows)
    if fields is None:
        keys: list[str] = []
        for row in rows:
            for key in row:
                if key not in keys:
                    keys.append(key)
        fields = keys
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def inventory_files(dataset: str, root: Path) -> list[dict[str, Any]]:
    rows = []
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        stat = path.stat()
        rows.append({"dataset": dataset, "relative_path": str(path.relative_to(root)), "bytes": stat.st_size,
                     "mtime_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat()})
    return rows


def session_files(root: Path) -> list[Path]:
    # Only direct files of each explicit session directory belong to the session denominator.
    result = []
    for session_dir in sorted(p for p in root.rglob("session") if p.is_dir()):
        result.extend(sorted(p for p in session_dir.glob("*.jsonl") if not p.name.endswith(".trajectory.jsonl")))
    return result


def coverage_rows(dataset: str, root: Path) -> list[dict[str, Any]]:
    rows = []
    for directory in sorted(p for p in root.rglob("session") if p.is_dir()):
        raws = sorted(p for p in directory.glob("*.jsonl") if not p.name.endswith(".trajectory.jsonl"))
        # Derive run/task from a synthetic direct raw child without needing it to exist.
        run, task, _ = hierarchy(dataset, root, directory / "__coverage__.jsonl")
        rows.append({"dataset": dataset, "run": run, "task": task, "session_dir": str(directory),
                     "raw_session_jsonl_count": len(raws), "coverage_status": "observable_raw_session" if raws else "empty_session_dir_no_raw_jsonl",
                     "note": "Empty session directories are excluded from quantitative session/call denominators; they are not assigned zero actions." if not raws else ""})
    return rows


def hierarchy(dataset: str, root: Path, raw: Path) -> tuple[str, str, str]:
    parts = raw.relative_to(root).parts
    # ... / runN / task / session / UUID.jsonl for UQE/CQE; SQT is task/session/UUID.jsonl.
    try:
        pos = parts.index("session")
    except ValueError:
        pos = len(parts) - 1
    before = parts[:pos]
    if before and re.fullmatch(r"run\d+", before[0], re.I):
        return before[0], (before[1] if len(before) > 1 else ""), str(raw.relative_to(root))
    return "", (before[0] if before else ""), str(raw.relative_to(root))


def usage_values(usage: Any) -> dict[str, int]:
    usage = usage if isinstance(usage, dict) else {}
    def v(*names: str) -> int:
        for name in names:
            if name not in usage or usage.get(name) is None:
                continue
            raw = usage.get(name)
            try:
                return int(raw or 0)
            except (TypeError, ValueError):
                return 0
        return 0
    return {"input": v("input", "inputTokens"), "output": v("output", "outputTokens"),
            "cache_read": v("cacheRead", "cache_read", "cachedInputTokens"),
            "cache_write": v("cacheWrite", "cache_write"), "total": v("totalTokens", "total")}


def usage_presence(usage: Any) -> dict[str, bool]:
    usage = usage if isinstance(usage, dict) else {}
    return {
        "input_present": any(name in usage and usage[name] is not None for name in ("input", "inputTokens")),
        "output_present": any(name in usage and usage[name] is not None for name in ("output", "outputTokens")),
        "cache_read_present": any(name in usage and usage[name] is not None for name in ("cacheRead", "cache_read", "cachedInputTokens")),
        "cache_write_present": any(name in usage and usage[name] is not None for name in ("cacheWrite", "cache_write")),
        "total_present": any(name in usage and usage[name] is not None for name in ("totalTokens", "total")),
    }


def parse_trajectory(path: Path | None) -> tuple[dict[str, int], list[dict[str, Any]], list[str]]:
    out = {"records": 0, "parse_errors": 0, "model_completed": 0, "input": 0, "output": 0,
           "cache_read": 0, "cache_write": 0, "total": 0, "tool_meta_count": 0, "tool_meta_unique": 0}
    warnings: list[str] = []
    usage_rows: list[dict[str, Any]] = []
    if path is None or not path.exists():
        return out, usage_rows, ["missing_trajectory_companion"]
    seen_completed: set[str] = set()
    seen_meta: set[str] = set()
    with path.open("r", encoding="utf-8") as fh:
        for line_no, line in enumerate(fh, 1):
            if not line.strip():
                continue
            out["records"] += 1
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                out["parse_errors"] += 1
                continue
            event_type = event.get("type")
            # sequence restarts on wakeups; include trace/run/type/seq/timestamp plus a full event hash.
            key = hashlib.sha256(stable_json(event).encode("utf-8")).hexdigest()
            if event_type == "model.completed" and key not in seen_completed:
                seen_completed.add(key)
                out["model_completed"] += 1
                raw_usage = event.get("data", {}).get("usage")
                values = usage_values(raw_usage)
                present = usage_presence(raw_usage)
                components = values["input"] + values["output"] + values["cache_read"] + values["cache_write"]
                usage_rows.append({"source_file": str(path), "source_line": line_no, "event_sha256": key,
                                   "trace_id": event.get("traceId", ""), "run_id": event.get("runId", ""),
                                   "seq": event.get("seq", ""), "timestamp": event.get("ts", ""), **values, **present,
                                   "components_sum": components, "reported_total_minus_components": values["total"] - components,
                                   "internal_mismatch": bool(present["total_present"] and all(present[k] for k in ("input_present", "output_present", "cache_read_present", "cache_write_present")) and values["total"] != components)})
                for k in ("input", "output", "cache_read", "cache_write", "total"):
                    out[k] += values[k]
            if event_type == "trace.artifacts":
                metas = event.get("data", {}).get("toolMetas", [])
                if not isinstance(metas, list):
                    warnings.append(f"trajectory_bad_toolMetas_line_{line_no}")
                    continue
                for index, meta in enumerate(metas):
                    out["tool_meta_count"] += 1
                    mkey = hashlib.sha256((key + ":" + str(index) + ":" + stable_json(meta)).encode("utf-8")).hexdigest()
                    seen_meta.add(mkey)
    out["tool_meta_unique"] = len(seen_meta)
    return out, usage_rows, warnings


def parse_session(dataset: str, root: Path, raw_path: Path, pre_hashes: dict[str, str]) -> tuple[dict[str, Any], list[dict], list[dict], list[dict], list[dict], list[dict], list[dict]]:
    run, task, rel = hierarchy(dataset, root, raw_path)
    sid = raw_path.stem
    trajectory = raw_path.with_name(raw_path.stem + ".trajectory.jsonl")
    pointer = raw_path.with_name(raw_path.stem + ".trajectory-path.json")
    files = [raw_path] + [p for p in (trajectory, pointer) if p.exists()]
    row: dict[str, Any] = {key: "" for key in SESSION_FIELDS}
    row.update({"dataset": dataset, "run": run, "task": task, "session_id": sid, "session_relpath": rel,
                "raw_file": str(raw_path), "trajectory_file": str(trajectory) if trajectory.exists() else "",
                "pointer_file": str(pointer) if pointer.exists() else "",
                "raw_sha256_before": pre_hashes[str(raw_path)],
                "trajectory_sha256_before": pre_hashes.get(str(trajectory), ""),
                "pointer_sha256_before": pre_hashes.get(str(pointer), "")})
    tool_calls: list[dict] = []
    tool_results: list[dict] = []
    event_types: list[dict] = []
    anomalies: list[dict] = []
    usage_rows: list[dict] = []
    call_ids: Counter[str] = Counter()
    result_call_ids: list[str] = []
    record_types: Counter[str] = Counter()
    warnings: list[str] = []
    with raw_path.open("r", encoding="utf-8") as fh:
        for line_no, line in enumerate(fh, 1):
            if not line.strip():
                continue
            row["raw_lines"] = int(row["raw_lines"] or 0) + 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                row["raw_parse_errors"] = int(row["raw_parse_errors"] or 0) + 1
                anomalies.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "kind": "raw_json_decode_error", "source_file": str(raw_path), "source_line": line_no, "detail": str(exc)})
                continue
            row["raw_records"] = int(row["raw_records"] or 0) + 1
            typ = str(record.get("type", "<missing>"))
            record_types[typ] += 1
            if "reset" in typ.lower():
                row["reset_events"] = int(row["reset_events"] or 0) + 1
            if typ == "model_change":
                row["model_change_events"] = int(row["model_change_events"] or 0) + 1
            if typ != "message" or not isinstance(record.get("message"), dict):
                continue
            row["raw_message_records"] = int(row["raw_message_records"] or 0) + 1
            message = record["message"]
            role = message.get("role", "")
            if role == "assistant":
                row["assistant_messages"] = int(row["assistant_messages"] or 0) + 1
            elif role == "user":
                row["user_messages"] = int(row["user_messages"] or 0) + 1
            elif role == "toolResult":
                row["tool_result_messages"] = int(row["tool_result_messages"] or 0) + 1
                result_id = str(message.get("toolCallId") or "")
                if result_id:
                    result_call_ids.append(result_id)
                content = text_content(message.get("content"))
                tool_results.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "session_relpath": rel,
                    "source_file": str(raw_path), "source_line": line_no, "message_id": record.get("id", ""), "tool_call_id": result_id,
                    "tool_name": message.get("toolName", ""), "is_error": bool(message.get("isError")),
                    "status": status_of(message.get("content"), message.get("isError")), "content_chars": len(content),
                    "content_sha256": hashlib.sha256(content.encode("utf-8")).hexdigest()})
            content = message.get("content")
            parts = content if isinstance(content, list) else []
            if role == "assistant" and text_content(content):
                row["assistant_text_messages"] = int(row["assistant_text_messages"] or 0) + 1
                if is_candidate_planning_text(text_content(content)):
                    row["candidate_planning_or_revision_messages"] = int(row["candidate_planning_or_revision_messages"] or 0) + 1
            if role == "assistant":
                u = usage_values(message.get("usage"))
                if any(u.values()):
                    present = usage_presence(message.get("usage"))
                    components = u["input"] + u["output"] + u["cache_read"] + u["cache_write"]
                    mismatch = u["total"] - components
                    usage_rows.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "source_file": str(raw_path), "source_line": line_no,
                        "message_id": record.get("id", ""), "response_id": message.get("responseId", ""), **u, **present, "components_sum": components, "reported_total_minus_components": mismatch, "internal_mismatch": bool(present["total_present"] and all(present[k] for k in ("input_present", "output_present", "cache_read_present", "cache_write_present")) and mismatch)})
                    row["raw_usage_input"] = int(row["raw_usage_input"] or 0) + u["input"]
                    row["raw_usage_output"] = int(row["raw_usage_output"] or 0) + u["output"]
                    row["raw_usage_cache_read"] = int(row["raw_usage_cache_read"] or 0) + u["cache_read"]
                    row["raw_usage_cache_write"] = int(row["raw_usage_cache_write"] or 0) + u["cache_write"]
                    row["raw_usage_total_tokens"] = int(row["raw_usage_total_tokens"] or 0) + u["total"]
                    row["raw_usage_component_sum"] = int(row["raw_usage_component_sum"] or 0) + components
                    row["raw_usage_reported_minus_components"] = int(row["raw_usage_reported_minus_components"] or 0) + mismatch
                    if present["total_present"] and all(present[k] for k in ("input_present", "output_present", "cache_read_present", "cache_write_present")) and mismatch:
                        row["raw_usage_internal_mismatches"] = int(row["raw_usage_internal_mismatches"] or 0) + 1
                        anomalies.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "kind": "raw_usage_reported_total_differs_from_component_sum", "source_file": str(raw_path), "source_line": line_no, "detail": f"reported_total={u['total']};components_sum={components};reported_minus_components={mismatch}"})
                for part in parts:
                    if not isinstance(part, dict) or part.get("type") != "toolCall":
                        continue
                    call_id = str(part.get("id") or "")
                    call_ids[call_id] += 1
                    arguments = part.get("arguments", {})
                    args_text = stable_json(arguments)
                    tool_calls.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "session_relpath": rel,
                        "source_file": str(raw_path), "source_line": line_no, "message_id": record.get("id", ""), "tool_call_id": call_id,
                        "tool_name": part.get("name", ""), "category_current": current_category(str(part.get("name", "")), arguments),
                        "category_legacy": legacy_category(str(part.get("name", "")), arguments),
                        "arguments_sha256": hashlib.sha256(args_text.encode("utf-8")).hexdigest(), "arguments_chars": len(args_text),
                        "has_partial_args": bool(part.get("partialArgs")), "duplicate_call_id_in_session": False})
                    if is_explicit_planning_tool(str(part.get("name", ""))):
                        row["explicit_planning_tool_calls"] = int(row["explicit_planning_tool_calls"] or 0) + 1
            if role == "user" and not row["first_user_source_line"]:
                user_text = text_content(content)
                completion_notice = bool(re.search(r"\b(background task (completed|failed)|background updates ready|remote submission finished)\b", user_text, re.I))
                row["first_user_source_line"] = line_no
                row["first_user_is_completion_notice"] = completion_notice
                row["start_coverage_hint"] = "first_user_is_background_completion_or_failure_notice" if completion_notice else "first_user_is_not_detected_completion_notice"
    for call in tool_calls:
        if call["tool_call_id"] and call_ids[call["tool_call_id"]] > 1:
            call["duplicate_call_id_in_session"] = True
    row["primary_tool_calls"] = len(tool_calls)
    row["primary_unique_tool_call_ids"] = len([x for x in call_ids if x])
    row["duplicate_tool_call_id_events"] = sum(n - 1 for cid, n in call_ids.items() if cid and n > 1)
    unmatched = [cid for cid in result_call_ids if cid and cid not in call_ids]
    row["unmatched_tool_results"] = len(unmatched)
    for cid in sorted(set(unmatched)):
        anomalies.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "kind": "unmatched_tool_result", "source_file": str(raw_path), "source_line": "", "detail": cid})
    for typ, count in sorted(record_types.items()):
        event_types.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "source": "raw_session", "event_type": typ, "count": count})
    tmeta, trajectory_usage_rows, twarn = parse_trajectory(trajectory if trajectory.exists() else None)
    row["trajectory_records"] = tmeta["records"]
    row["trajectory_parse_errors"] = tmeta["parse_errors"]
    row["trajectory_model_completed_unique"] = tmeta["model_completed"]
    for src, dest in (("input", "trajectory_usage_input"), ("output", "trajectory_usage_output"), ("cache_read", "trajectory_usage_cache_read"), ("cache_write", "trajectory_usage_cache_write"), ("total", "trajectory_usage_total"), ("tool_meta_count", "trajectory_tool_meta_count"), ("tool_meta_unique", "trajectory_tool_meta_unique")):
        row[dest] = tmeta[src]
    row["primary_minus_trajectory_tool_meta"] = int(row["primary_tool_calls"]) - tmeta["tool_meta_count"]
    row["raw_minus_trajectory_usage_total"] = int(row["raw_usage_total_tokens"] or 0) - tmeta["total"]
    if tmeta["total"]:
        row["raw_vs_trajectory_usage_total_percent"] = round(100.0 * int(row["raw_usage_total_tokens"] or 0) / tmeta["total"], 4)
    warnings.extend(twarn)
    if row["primary_minus_trajectory_tool_meta"] != 0:
        warnings.append("primary_raw_tool_calls_differs_from_trajectory_tool_metas")
    if row["duplicate_tool_call_id_events"]:
        warnings.append("duplicate_tool_call_id_within_raw_session")
    if row["raw_parse_errors"] or row["trajectory_parse_errors"]:
        warnings.append("parse_error_present")
    if int(row["raw_usage_internal_mismatches"] or 0):
        warnings.append("raw_usage_reported_total_differs_from_component_sum")
    row["warnings"] = ";".join(warnings)
    for tr in trajectory_usage_rows:
        tr.update({"dataset": dataset, "run": run, "task": task, "session_id": sid})
    return row, tool_calls, tool_results, event_types, anomalies, usage_rows, trajectory_usage_rows


def zip_inventory(dataset: str, root: Path) -> list[dict[str, Any]]:
    rows = []
    for path in sorted(root.glob("*.zip")):
        try:
            with zipfile.ZipFile(path) as zf:
                names = [entry.filename for entry in zf.infolist() if not entry.is_dir()]
            raw = [n for n in names if n.endswith(".jsonl") and not n.endswith(".trajectory.jsonl")]
            trajectories = [n for n in names if n.endswith(".trajectory.jsonl")]
            rows.append({"dataset": dataset, "archive": str(path), "member_files": len(names), "raw_jsonl_members": len(raw), "trajectory_jsonl_members": len(trajectories), "note": "Archive is inventoried only and excluded from primary session denominator to avoid duplicate counting."})
        except (OSError, zipfile.BadZipFile) as exc:
            rows.append({"dataset": dataset, "archive": str(path), "member_files": "", "raw_jsonl_members": "", "trajectory_jsonl_members": "", "note": f"zip_read_error:{exc}"})
    return rows


def aggregate_sessions(rows: list[dict[str, Any]], keys: list[str]) -> list[dict[str, Any]]:
    numeric = [x for x in RUN_FIELDS if x not in keys and x not in {"dataset", "run"}]
    groups: dict[tuple[str, ...], list[dict]] = defaultdict(list)
    for row in rows:
        groups[tuple(str(row.get(k, "")) for k in keys)].append(row)
    output = []
    for group_key, group in sorted(groups.items()):
        out = dict(zip(keys, group_key))
        out["tasks_with_session"] = len(set(x["task"] for x in group))
        out["sessions"] = len(group)
        for name in numeric:
            if name in {"tasks_with_session", "sessions", "tool_results"}:
                continue
            source = "tool_result_messages" if name == "tool_results" else name
            out[name] = sum(int(x.get(source) or 0) for x in group)
        out["tool_results"] = sum(int(x.get("tool_result_messages") or 0) for x in group)
        output.append(out)
    return output


def aggregate_tool_calls(rows: list[dict[str, Any]], keys: list[str]) -> list[dict[str, Any]]:
    groups: dict[tuple[str, ...], int] = Counter(tuple(str(row.get(k, "")) for k in keys) for row in rows)
    return [dict(zip(keys, key), raw_tool_call_count=count) for key, count in sorted(groups.items())]


def markdown_report(dataset: str, summaries: list[dict], sessions: list[dict], coverage: list[dict], output_dir: Path) -> None:
    summary = summaries[0]
    empty_dirs = sum(x["coverage_status"] != "observable_raw_session" for x in coverage)
    # The parent uses tables from dedicated CSVs; report remains compact and directly states denominators.
    lines = [f"# {dataset} 动作统计（离线原始 session）", "", "## 汇总", "",
             "| sessions | 原始 assistant toolCall（主分母） | toolResult 消息 | reset 事件 | trajectory 记录 total | raw assistant reported totalTokens |", "|--:|--:|--:|--:|--:|--:|",
             f"| {summary['sessions']} | {summary['primary_tool_calls']} | {summary['tool_results']} | {summary['reset_events']} | {summary['trajectory_usage_total']} | {summary['raw_usage_total_tokens']} |", "",
             f"覆盖：发现 {len(coverage)} 个 `session` 目录，其中 {summary['sessions']} 个含可解析原始 UUID.jsonl；{empty_dirs} 个为空目录，未计为零调用。", "",
             "主调用数仅统计原始 UUID.jsonl 中 `assistant.content[type=toolCall]` 事件；trajectory 的 `toolMetas` 仅作交叉核验，未相加。每个工具调用、结果消息及其源文件行号位于 CSV。", "",
             "## 口径与审计", "", "- 归档 ZIP 仅清点，未进入 session 分母，避免与展开目录重复。",
             "- reset 事件单列保留；没有将 session reset 或同名工具调用当作重复而删除。",
             "- token 主列是 trajectory `model.completed` 记录的 `usage.total`；raw assistant message 的 `usage.totalTokens` 另列。两者来自不同记录，不能混加，也不称为完整任务消耗或计费 token。",
             "- `source_hash_comparison.csv` 仅覆盖本次实际读取的 session 三类文件；`source_file_inventory_before/after.csv` 覆盖三个来源目录的路径、大小、mtime。", "",
             "## Run/task/session 明细", "", "详见 `run_summary.csv`、`task_summary.csv`、`session_summary.csv`，以及 `details/tool_calls.csv`、`details/tool_results.csv`、`details/event_type_counts.csv` 和 `details/anomalies.csv`。", ""]
    (output_dir / f"{dataset}_report.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Offline read-only session metric extraction")
    parser.add_argument("--raw-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--skip-full-file-inventory", action="store_true", help="reuse an existing full inventory when producing a fast metric-only refresh")
    args = parser.parse_args()
    out = args.output.resolve()
    raw_root = args.raw_root.resolve()
    global DATASETS
    DATASETS = {"UQE": raw_root / "UQE_12_runs_final", "CQE": raw_root / "CQE15_runs_final", "SQT": raw_root / "SQT_7_final"}
    if raw_root == out or raw_root in out.parents:
        raise SystemExit("Output must be outside the raw input directory")
    out.mkdir(parents=True, exist_ok=True)
    details = out / "details"
    details.mkdir(exist_ok=True)
    before_inventory: list[dict] = []
    archive_rows: list[dict] = []
    coverage: list[dict] = []
    raw_paths: list[tuple[str, Path, Path]] = []
    for dataset, text_root in DATASETS.items():
        root = Path(text_root)
        if not root.is_dir():
            raise SystemExit(f"Missing dataset root: {root}")
        if not args.skip_full_file_inventory:
            before_inventory.extend(inventory_files(dataset, root))
        archive_rows.extend(zip_inventory(dataset, root))
        coverage.extend(coverage_rows(dataset, root))
        raw_paths.extend((dataset, root, raw) for raw in session_files(root))
    if not args.skip_full_file_inventory:
        write_csv(out / "source_file_inventory_before.csv", before_inventory)
    write_csv(out / "archive_inventory.csv", archive_rows)
    write_csv(out / "session_coverage_roster.csv", coverage)
    read_paths: list[Path] = []
    for _, _, raw in raw_paths:
        read_paths.append(raw)
        for suffix in (".trajectory.jsonl", ".trajectory-path.json"):
            candidate = raw.with_name(raw.stem + suffix)
            if candidate.exists():
                read_paths.append(candidate)
    pre_hashes = {str(path): sha256(path) for path in sorted(set(read_paths))}
    sessions: list[dict] = []
    calls: list[dict] = []
    results: list[dict] = []
    event_types: list[dict] = []
    anomalies: list[dict] = []
    usage_rows: list[dict] = []
    trajectory_usage_rows: list[dict] = []
    for dataset, root, raw in raw_paths:
        parsed = parse_session(dataset, root, raw, pre_hashes)
        sessions.append(parsed[0]); calls.extend(parsed[1]); results.extend(parsed[2]); event_types.extend(parsed[3]); anomalies.extend(parsed[4]); usage_rows.extend(parsed[5]); trajectory_usage_rows.extend(parsed[6])
    post_hashes = {str(path): sha256(path) for path in sorted(set(read_paths))}
    hash_rows = [{"source_file": path, "sha256_before": pre_hashes[path], "sha256_after": post_hashes[path], "unchanged": pre_hashes[path] == post_hashes[path]} for path in sorted(pre_hashes)]
    if not args.skip_full_file_inventory:
        after_inventory: list[dict] = []
        for dataset, text_root in DATASETS.items():
            after_inventory.extend(inventory_files(dataset, Path(text_root)))
        write_csv(out / "source_file_inventory_after.csv", after_inventory)
    write_csv(out / "source_hash_comparison.csv", hash_rows)
    write_csv(out / "session_summary.csv", sessions, SESSION_FIELDS)
    write_csv(details / "tool_calls.csv", calls, TOOL_CALL_FIELDS)
    write_csv(details / "tool_results.csv", results, TOOL_RESULT_FIELDS)
    write_csv(details / "raw_usage_by_assistant_message.csv", usage_rows)
    write_csv(details / "trajectory_usage_by_model_completed.csv", trajectory_usage_rows)
    write_csv(details / "event_type_counts.csv", event_types)
    write_csv(details / "anomalies.csv", anomalies, ["dataset", "run", "task", "session_id", "kind", "source_file", "source_line", "detail"])
    run_rows = aggregate_sessions(sessions, ["dataset", "run"])
    task_rows = aggregate_sessions(sessions, ["dataset", "run", "task"])
    dataset_rows = aggregate_sessions(sessions, ["dataset"])
    write_csv(out / "run_summary.csv", run_rows, RUN_FIELDS)
    write_csv(out / "task_summary.csv", task_rows, RUN_FIELDS + ["task"])
    write_csv(out / "dataset_summary.csv", dataset_rows, RUN_FIELDS)
    token_reconciliation_fields = ["dataset", "run", "task", "session_id", "raw_usage_total_tokens", "raw_usage_component_sum", "raw_usage_reported_minus_components", "raw_usage_internal_mismatches", "trajectory_usage_total", "raw_minus_trajectory_usage_total", "raw_vs_trajectory_usage_total_percent", "first_user_source_line", "first_user_is_completion_notice", "start_coverage_hint"]
    write_csv(out / "token_reconciliation.csv", [{key: row.get(key, "") for key in token_reconciliation_fields} for row in sessions], token_reconciliation_fields)
    write_csv(out / "tool_frequency_by_dataset.csv", aggregate_tool_calls(calls, ["dataset", "tool_name", "category_current", "category_legacy"]))
    write_csv(out / "tool_frequency_by_run.csv", aggregate_tool_calls(calls, ["dataset", "run", "tool_name", "category_current", "category_legacy"]))
    write_csv(out / "tool_frequency_by_session.csv", aggregate_tool_calls(calls, ["dataset", "run", "task", "session_id", "tool_name", "category_current", "category_legacy"]))
    mapping_rows = []
    for name in sorted({str(x["tool_name"]) for x in calls}):
        mapping_rows.append({"tool_name": name, "category_current": current_category(name, {}), "category_legacy": legacy_category(name, {}), "explicit_planning_tool": is_explicit_planning_tool(name)})
    write_csv(out / "tool_category_mapping.csv", mapping_rows)
    for dataset in DATASETS:
        group = [x for x in dataset_rows if x["dataset"] == dataset]
        markdown_report(dataset, group, [x for x in sessions if x["dataset"] == dataset], [x for x in coverage if x["dataset"] == dataset], out)
    cross = ["# 三个数据集动作统计（离线原始 session）", "", "## 汇总", "", "| 数据集 | sessions | 主分母：原始 assistant toolCall | toolResult | reset | trajectory记录 total | raw assistant reported totalTokens |", "|:--|--:|--:|--:|--:|--:|--:|"]
    for row in dataset_rows:
        cross.append(f"| {row['dataset']} | {row['sessions']} | {row['primary_tool_calls']} | {row['tool_results']} | {row['reset_events']} | {row['trajectory_usage_total']} | {row['raw_usage_total_tokens']} |")
    cross += ["", "主分母只来自展开目录各 `session/UUID.jsonl` 的 assistant toolCall；tool result、trajectory toolMeta、ZIP 内同源副本均不并入。trajectory `usage.total` 是 token 主列；raw assistant `usage.totalTokens` 仅作独立对照，二者不混加。run/task/session 汇总、原始工具名频次和带文件行号动作证据分别见根目录 CSV 与 `details/`。", "", "本次读取的源 session 文件 SHA-256 前后结果见 `source_hash_comparison.csv`；来源目录完整文件清单前后仅以路径、大小、mtime 对照，见 `source_file_inventory_before/after.csv`。"]
    (out / "CROSS_DATASET_REPORT.md").write_text("\n".join(cross) + "\n", encoding="utf-8")
    summary_json = {"method": {"primary_tool_call_denominator": "raw UUID.jsonl assistant.content[type=toolCall]", "token_primary": "trajectory model.completed usage.total", "token_comparator": "raw assistant message usage.totalTokens", "zip_in_primary_denominator": False}, "datasets": dataset_rows, "coverage": {"session_dirs": len(coverage), "observable_raw_sessions": len(sessions), "empty_session_dirs": sum(x["coverage_status"] != "observable_raw_session" for x in coverage)}, "integrity": {"read_session_files": len(read_paths), "sha256_unchanged": all(x["unchanged"] for x in hash_rows), "raw_usage_internal_mismatches": sum(int(x.get("raw_usage_internal_mismatches") or 0) for x in sessions)}, "outputs": {"dataset_summary": "dataset_summary.csv", "run_summary": "run_summary.csv", "task_summary": "task_summary.csv", "session_summary": "session_summary.csv", "tool_mapping": "tool_category_mapping.csv", "tool_frequency": "tool_frequency_by_dataset.csv", "coverage": "session_coverage_roster.csv", "token_reconciliation": "token_reconciliation.csv", "token_raw_detail": "details/raw_usage_by_assistant_message.csv", "token_trajectory_detail": "details/trajectory_usage_by_model_completed.csv", "hash_comparison": "source_hash_comparison.csv"}}
    (out / "summary.json").write_text(json.dumps(summary_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"sessions": len(sessions), "tool_calls": len(calls), "tool_results": len(results), "read_files": len(read_paths), "hashes_unchanged": all(x["unchanged"] for x in hash_rows), "output": str(out)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
