"""Auditable phase-wait revision from the frozen timing CSVs and session logs.

The script is read-only with respect to all archived experiment inputs.  It
attributes every ordinary complement-of-runtime interval as an agent sleep
waiting for the workflow phase that caused it.  It never calls project code,
score APIs, or the network.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, stdev

OUT = TIME = DETAIL = GAPS = TASK_RUN = CALLS = None

PHASES = ("compute", "retrieval", "result_analysis", "other_business")
WAIT_COLUMNS = [f"phase_wait_{p}_sec" for p in PHASES]
EPS = 1e-5


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def parse_ts(value):
    if value in (None, ""):
        return None
    try:
        if isinstance(value, (int, float)):
            return float(value) / 1000.0
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(timezone.utc).timestamp()
    except (ValueError, TypeError, OverflowError):
        return None


def text_content(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(x.get("text", "")) for x in content if isinstance(x, dict) and x.get("type") in {"text", "output_text"})
    return ""


def fnum(x):
    try:
        return float(x) if x not in (None, "") else None
    except ValueError:
        return None


def fmt(x):
    return "" if x is None else x


def write_csv(path, rows, fields=None):
    if fields is None:
        fields = sorted({k for row in rows for k in row})
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader(); w.writerows(rows)


def phase_for_category(category):
    if category == "compute_submission":
        return "compute"
    if category in {"knowledge_retrieval", "literature_ingestion"}:
        return "retrieval"
    if category == "result_inspection":
        return "result_analysis"
    return None


def phase_for_task_type(s):
    s = (s or "").lower()
    if "remote_submission" in s or "remote_execution" in s or "slurm" in s:
        return "compute"
    if "paperqa" in s or "literature" in s or "query" in s:
        return "retrieval"
    if "result_inspection" in s or "result" in s and "inspection" in s:
        return "result_analysis"
    return None


def direct_notice_phase(text, frozen_types):
    """Return phase, rule suffix, and detected named task types for next wake."""
    # Callback records append the original user goal.  Only the notification
    # header is evidence for the next wake, never copied task prose.
    header = (text or "").split("user_goal:", 1)[0]
    low = header.lower()
    types = [x.strip().lower() for x in (frozen_types or "").split(";") if x.strip()]
    # Supplement the former bounded header parser: queued Slurm notices are
    # equally explicit compute notifications even when not terminal.
    if re.search(r"\b(?:slurm|remote orca)\s+(?:pending|queued|running)\b", low) or "remote calculations remain" in low:
        types.append("remote_submission_monitor")
    for pat in (r"background task\s+(?:completed|failed|pending):\s*([a-z0-9_.-]+)",
                r"orca-bg:([^:\s]+):(?:completed|failed|pending)"):
        types.extend(re.findall(pat, low, flags=re.I))
    types = sorted(set(types))
    phases = sorted({phase_for_task_type(x) for x in types if phase_for_task_type(x)})
    if len(phases) == 1:
        return phases[0], "next_explicit_notification", ";".join(types)
    return None, None, ";".join(types)


def retrieval_subtype(category=None, task_types=""):
    """Keep query/ingestion detail while the headline is one knowledge phase."""
    low = (task_types or "").lower()
    if category == "literature_ingestion" or "ingest" in low:
        return "literature_ingestion"
    return "retrieval_query"


def load_call_categories():
    out = {}
    with CALLS.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            out[(r["dataset"], r["session_id"], r["tool_call_id"])] = r["category_current"]
    return out


def load_session(raw_path, dataset, sid, categories):
    """Extract a timeline sufficient to maintain pending background tasks.

    Pending tasks are opened only by a business call whose own result contains
    a background-task envelope/accepted asynchronous state.  They are closed
    only by an ID-matched terminal envelope or a matching callback key.
    """
    records, calls, business_actions = [], {}, []
    with Path(raw_path).open(encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if rec.get("type") != "message" or not isinstance(rec.get("message"), dict):
                continue
            msg = rec["message"]
            ts = parse_ts(rec.get("timestamp"))
            role = msg.get("role", "")
            if role == "assistant":
                for part in msg.get("content", []) if isinstance(msg.get("content"), list) else []:
                    if isinstance(part, dict) and part.get("type") == "toolCall":
                        cid = str(part.get("id") or "")
                        cat = categories.get((dataset, sid, cid), "")
                        calls[cid] = {"category": cat, "name": str(part.get("name") or ""), "time": ts, "line": line_no}
                        phase = phase_for_category(cat)
                        if phase and ts is not None:
                            business_actions.append({"phase": phase, "category": cat, "name": str(part.get("name") or ""), "time": ts, "line": line_no})
            elif role == "toolResult":
                cid = str(msg.get("toolCallId") or "")
                call = calls.get(cid)
                if call:
                    records.append({"time": ts, "line": line_no, "kind": "tool_result", "call": call, "text": text_content(msg.get("content")), "idempotency": ""})
            elif role == "user":
                records.append({"time": ts, "line": line_no, "kind": "user", "call": None, "text": text_content(msg.get("content")), "idempotency": str(msg.get("idempotencyKey") or "")})
    records.sort(key=lambda x: (x["time"] if x["time"] is not None else -math.inf, x["line"]))
    business_actions.sort(key=lambda x: (x["time"], x["line"]))
    return records, business_actions


ACTIVE_STATES = {"running", "pending", "created", "queued", "uploading", "submitting", "submitted", "staged", "downloading"}
TERMINAL_STATES = {"completed", "failed", "cancelled", "application_failed", "missing_output"}


def json_roots(text):
    """Decode JSON result envelopes without using cross-object regex context."""
    decoder, roots, pos = json.JSONDecoder(), [], 0
    text = text or ""
    while pos < len(text):
        start = text.find("{", pos)
        if start < 0:
            break
        try:
            obj, used = decoder.raw_decode(text[start:])
        except json.JSONDecodeError:
            pos = start + 1
            continue
        roots.append(obj); pos = start + used
    return roots


def state_entries(text):
    """Return only IDs and state co-resident in one decoded dictionary."""
    entries = []
    def walk(obj):
        if isinstance(obj, dict):
            state = str(obj.get("state") or "").lower()
            for label in ("task_id", "submission_id", "job_id"):
                ident = obj.get(label)
                if isinstance(ident, str) and state:
                    entries.append((label, ident, state))
            for value in obj.values(): walk(value)
        elif isinstance(obj, list):
            for value in obj: walk(value)
    for root in json_roots(text): walk(root)
    return entries


def callback_terminal_task_id(key):
    m = re.search(r"orca-bg:([^:]+):(?:completed|failed|cancelled):user", key or "", re.I)
    return m.group(1) if m else None


def pending_snapshots(records, starts):
    """State after records before a gap, with producer alias-group closure."""
    starts = sorted(set(starts))
    snapshots, groups, alias_group, index = {}, {}, {}, 0
    def close_group(group_id):
        group = groups.pop(group_id, None)
        if group:
            for ident in group["aliases"]: alias_group.pop(ident, None)
    def close_alias(label, ident):
        group_id = alias_group.get(ident)
        if group_id is None: return
        # A terminal submission/background monitor means the producer has
        # finished; a terminal child job alone does not erase other work.
        if label in {"task_id", "submission_id"}:
            close_group(group_id)
        else:
            group = groups.get(group_id)
            if group:
                group["aliases"].discard(ident); alias_group.pop(ident, None)
    for start in starts:
        while index < len(records) and records[index]["time"] is not None and records[index]["time"] <= start + EPS:
            e = records[index]
            callback_id = callback_terminal_task_id(e["idempotency"])
            if callback_id: close_alias("task_id", callback_id)
            for label, ident, state in state_entries(e["text"]):
                if state in TERMINAL_STATES: close_alias(label, ident)
            if e["kind"] == "tool_result":
                call = e["call"]
                phase = phase_for_category(call["category"])
                active = [(label, ident) for label, ident, state in state_entries(e["text"]) if state in ACTIVE_STATES]
                if phase and active:
                    aliases = {ident for _, ident in active}
                    existing = next((alias_group[a] for a in aliases if a in alias_group), None)
                    preferred = next((ident for label, ident in active if label == "task_id"), None) or next((ident for label, ident in active if label == "submission_id"), None) or active[0][1]
                    group_id = existing or preferred
                    if existing is None:
                        groups[group_id] = {"phase": phase, "category": call["category"], "name": call["name"], "line": e["line"], "aliases": set()}
                    group = groups[group_id]
                    group.update({"phase": phase, "category": call["category"], "name": call["name"], "line": e["line"]})
                    for ident in aliases:
                        group["aliases"].add(ident); alias_group[ident] = group_id
            index += 1
        snapshots[start] = {k: {**v, "aliases": set(v["aliases"])} for k, v in groups.items()}
    return snapshots


def previous_action(actions, start):
    candidates = [x for x in actions if x["time"] is not None and x["time"] <= start + EPS]
    return candidates[-1] if candidates else None


def allocate(row, snapshot, actions, notices):
    duration = fnum(row["duration_sec"])
    start = parse_ts(row["start_ts"])
    old_class = row.get("causal_evidence_class", "")
    if old_class == "initial_runtime_coverage_missing":
        return {"phase": "coverage_exception", "subtype": "", "rule": "coverage_exception_initial_unpaired_runtime", "tier": "exception", "pending": snapshot, "notice_types": "", "previous": previous_action(actions, start)}
    notice_text = notices.get(int(row["next_user_line"])) if str(row.get("next_user_line") or "").isdigit() else ""
    phase, rule, types = direct_notice_phase(notice_text, row.get("notification_task_types", ""))
    if phase:
        return {"phase": phase, "subtype": retrieval_subtype(task_types=types) if phase == "retrieval" else "", "rule": rule, "tier": "high", "pending": snapshot, "notice_types": types, "previous": previous_action(actions, start)}
    pending_phases = sorted({v["phase"] for v in snapshot.values()})
    if len(pending_phases) == 1:
        entry = max((v for v in snapshot.values() if v["phase"] == pending_phases[0]), key=lambda x: x["line"])
        return {"phase": pending_phases[0], "subtype": retrieval_subtype(entry["category"]) if pending_phases[0] == "retrieval" else "", "rule": "pending_single_business", "tier": "medium", "pending": snapshot, "notice_types": types, "previous": previous_action(actions, start)}
    if len(pending_phases) > 1:
        # Latest opening is an explicit, reproducible ordering tie-breaker.
        latest = max(snapshot.values(), key=lambda x: x["line"])
        return {"phase": latest["phase"], "subtype": retrieval_subtype(latest["category"]) if latest["phase"] == "retrieval" else "", "rule": "pending_multi_latest_submission", "tier": "medium", "pending": snapshot, "notice_types": types, "previous": previous_action(actions, start)}
    prev = previous_action(actions, start)
    if prev:
        return {"phase": prev["phase"], "subtype": retrieval_subtype(prev["category"]) if prev["phase"] == "retrieval" else "", "rule": "preceding_substantive_business_action", "tier": "low", "pending": snapshot, "notice_types": types, "previous": prev}
    # There is no observed business phase to support a planning assertion.
    return {"phase": "other_business", "subtype": "startup_coordination", "rule": "startup_or_unclassified_business_wait", "tier": "low", "pending": snapshot, "notice_types": types, "previous": None}


def numeric_mean(rows, name):
    values = [fnum(r.get(name)) for r in rows]
    values = [x for x in values if x is not None]
    return mean(values) if values else None


def phase_row(rows, level, dataset, task, n_questions):
    out = {"level": level, "dataset": dataset, "task": task, "n_questions": n_questions, "n_task_runs": len(rows),
           "n_valid_time_runs": sum(fnum(r.get("observed_task_span_sec")) is not None for r in rows)}
    fields = ["observed_task_span_sec", "wakeup_union_sec", "coverage_exception_sec", "phase_wait_total_sec", *WAIT_COLUMNS, "phase_wait_retrieval_query_sec", "phase_wait_literature_ingestion_sec", "multi_pending_ambiguity_sec",
              "conservation_residual_sec", "known_left_truncated", "runtime_coverage_incomplete"]
    for field in fields:
        if field in {"known_left_truncated", "runtime_coverage_incomplete"}:
            vals = [1.0 if str(r.get(field)).lower() == "true" else 0.0 for r in rows]
            out[field + "_count"] = sum(vals)
        else:
            out[field] = numeric_mean(rows, field)
    if out.get("observed_task_span_sec"):
        for field in ["wakeup_union_sec", "coverage_exception_sec", "phase_wait_total_sec", *WAIT_COLUMNS]:
            v = out.get(field)
            out[field + "_pct_ratio_of_means"] = (100 * v / out["observed_task_span_sec"]) if v is not None else None
    return out


def build_summary(run_rows):
    by_q = defaultdict(list)
    for r in run_rows: by_q[(r["dataset"], r["task"])].append(r)
    question_rows = [phase_row(v, "question_mean_across_runs", d, q, 1) for (d, q), v in sorted(by_q.items())]
    by_dataset_q = defaultdict(list)
    for r in question_rows: by_dataset_q[r["dataset"]].append(r)
    summary = list(question_rows)
    valid_by_dataset_q = {d: [r for r in rows if fnum(r.get("observed_task_span_sec")) is not None] for d, rows in by_dataset_q.items()}
    valid_questions = [r for r in question_rows if fnum(r.get("observed_task_span_sec")) is not None]
    def question_macro(rows, level, dataset):
        # Values are an equal-question macro, but coverage metadata must keep
        # the number of contributing task-runs rather than the number of rows
        # in this question-level input.
        out = phase_row(rows, level, dataset, "", len(rows))
        out["n_task_runs"] = sum(int(r["n_task_runs"]) for r in rows)
        out["n_valid_time_runs"] = sum(int(r["n_valid_time_runs"]) for r in rows)
        out["known_left_truncated_count"] = sum(float(r.get("known_left_truncated_count") or 0) for r in rows)
        out["runtime_coverage_incomplete_count"] = sum(float(r.get("runtime_coverage_incomplete_count") or 0) for r in rows)
        return out
    for d, rows in sorted(valid_by_dataset_q.items()):
        summary.append(question_macro(rows, "dataset_macro_across_valid_questions", d))
    summary.append(question_macro(valid_questions, "all_macro_across_valid_questions", "ALL"))
    by_dataset_run = defaultdict(list)
    for r in run_rows: by_dataset_run[r["dataset"]].append(r)
    for d, rows in sorted(by_dataset_run.items()):
        timed = [r for r in rows if fnum(r.get("observed_task_span_sec")) is not None]
        summary.append(phase_row(timed, "dataset_valid_run_weighted", d, "", len(valid_by_dataset_q[d])))
    timed_runs = [r for r in run_rows if fnum(r.get("observed_task_span_sec")) is not None]
    summary.append(phase_row(timed_runs, "all_valid_run_weighted", "ALL", "", len(valid_questions)))
    return question_rows, summary


def main():
    import argparse
    global OUT, TIME, DETAIL, GAPS, TASK_RUN, CALLS
    ap = argparse.ArgumentParser(description='Attribute non-wakeup intervals from reconstructed timing')
    ap.add_argument('--timing', required=True, type=Path)
    ap.add_argument('--session-metrics', required=True, type=Path)
    ap.add_argument('--output', required=True, type=Path)
    args = ap.parse_args()
    OUT, TIME, DETAIL = args.output.resolve(), args.timing.resolve(), args.session_metrics.resolve()
    if OUT in (TIME, DETAIL) or TIME in OUT.parents or DETAIL in OUT.parents:
        ap.error('Output must be separate from input tables')
    GAPS, TASK_RUN, CALLS = TIME/'nonwakeup_gaps.csv', TIME/'task_run_time_and_legacy_metrics.csv', DETAIL/'details/tool_calls.csv'
    OUT.mkdir(parents=True, exist_ok=True)
    input_paths = [GAPS, TASK_RUN, CALLS]
    gaps = list(csv.DictReader(GAPS.open(encoding="utf-8-sig")))
    task_rows = list(csv.DictReader(TASK_RUN.open(encoding="utf-8-sig")))
    raw_paths = sorted({Path(r["source_file"]) for r in gaps})
    input_paths.extend(raw_paths)
    before = {str(p): sha256(p) for p in input_paths}
    categories = load_call_categories()
    sessions = {}
    by_session_gaps = defaultdict(list)
    for row in gaps: by_session_gaps[(row["dataset"], row["session_id"], row["source_file"])].append(row)
    attribution = []
    for (dataset, sid, source), session_gaps in sorted(by_session_gaps.items()):
        records, actions = load_session(source, dataset, sid, categories)
        starts = [parse_ts(r["start_ts"]) for r in session_gaps]
        snapshots = pending_snapshots(records, [x for x in starts if x is not None])
        notices = {e["line"]: e["text"] for e in records if e["kind"] == "user"}
        for row in session_gaps:
            start = parse_ts(row["start_ts"])
            snapshot = snapshots.get(start, {})
            a = allocate(row, snapshot, actions, notices)
            out = dict(row)
            for p in PHASES:
                out[f"allocated_wait_{p}_sec"] = fnum(row["duration_sec"]) if a["phase"] == p else 0.0
            out["allocated_wait_retrieval_query_sec"] = fnum(row["duration_sec"]) if a["phase"] == "retrieval" and a["subtype"] == "retrieval_query" else 0.0
            out["allocated_wait_literature_ingestion_sec"] = fnum(row["duration_sec"]) if a["phase"] == "retrieval" and a["subtype"] == "literature_ingestion" else 0.0
            out["multi_pending_ambiguity_sec"] = fnum(row["duration_sec"]) if a["rule"] == "pending_multi_latest_submission" else 0.0
            out["coverage_exception_sec"] = fnum(row["duration_sec"]) if a["phase"] == "coverage_exception" else 0.0
            out.update({
                "allocated_wait_phase": a["phase"], "knowledge_wait_subtype": a["subtype"], "allocation_rule": a["rule"], "evidence_tier": a["tier"],
                "pending_producer_count_before": len(snapshot), "pending_phases_before": ";".join(sorted({v["phase"] for v in snapshot.values()})),
                "pending_task_ids_before": ";".join(sorted({ident for v in snapshot.values() for ident in v["aliases"]})), "notice_task_types_v2": a["notice_types"],
                "previous_substantive_phase": a["previous"]["phase"] if a["previous"] else "",
                "previous_substantive_category": a["previous"]["category"] if a["previous"] else "",
                "previous_substantive_tool": a["previous"]["name"] if a["previous"] else "",
                "previous_substantive_line": a["previous"]["line"] if a["previous"] else "",
            })
            attribution.append(out)
    attribution.sort(key=lambda r: (r["dataset"], r["run"], r["task"], r["start_ts"]))
    gap_fields = list(gaps[0]) + [f"allocated_wait_{p}_sec" for p in PHASES] + ["allocated_wait_retrieval_query_sec", "allocated_wait_literature_ingestion_sec", "multi_pending_ambiguity_sec", "coverage_exception_sec", "allocated_wait_phase", "knowledge_wait_subtype", "allocation_rule", "evidence_tier", "pending_producer_count_before", "pending_phases_before", "pending_task_ids_before", "notice_task_types_v2", "previous_substantive_phase", "previous_substantive_category", "previous_substantive_tool", "previous_substantive_line"]
    write_csv(OUT / "v2_gap_attribution.csv", attribution, gap_fields)

    by_run = defaultdict(list)
    for r in attribution: by_run[(r["dataset"], r["run"], r["task"], r["session_id"])].append(r)
    revised = []
    for r in task_rows:
        out = dict(r); key = (r["dataset"], r["run"], r["task"], r["session_id"])
        gr = by_run.get(key, [])
        T, A = fnum(out.get("observed_task_span_sec")), fnum(out.get("wakeup_union_sec"))
        if T is None or A is None:
            for field in [*WAIT_COLUMNS, "phase_wait_retrieval_query_sec", "phase_wait_literature_ingestion_sec", "multi_pending_ambiguity_sec", "coverage_exception_sec", "phase_wait_total_sec", "conservation_residual_sec"]:
                out[field] = None
            out["phase_wait_conservation_pass"] = ""
        else:
            for p in PHASES: out[f"phase_wait_{p}_sec"] = sum(fnum(x[f"allocated_wait_{p}_sec"]) or 0 for x in gr)
            out["phase_wait_retrieval_query_sec"] = sum(fnum(x["allocated_wait_retrieval_query_sec"]) or 0 for x in gr)
            out["phase_wait_literature_ingestion_sec"] = sum(fnum(x["allocated_wait_literature_ingestion_sec"]) or 0 for x in gr)
            out["multi_pending_ambiguity_sec"] = sum(fnum(x["multi_pending_ambiguity_sec"]) or 0 for x in gr)
            out["coverage_exception_sec"] = sum(fnum(x["coverage_exception_sec"]) or 0 for x in gr)
            out["phase_wait_total_sec"] = sum(out[f"phase_wait_{p}_sec"] for p in PHASES)
            out["conservation_residual_sec"] = T - A - out["phase_wait_total_sec"] - out["coverage_exception_sec"]
            out["phase_wait_conservation_pass"] = abs(out["conservation_residual_sec"]) < 0.001
        revised.append(out)
    write_csv(OUT / "v2_task_run_phase_time.csv", revised, list(task_rows[0]) + WAIT_COLUMNS + ["phase_wait_retrieval_query_sec", "phase_wait_literature_ingestion_sec", "multi_pending_ambiguity_sec", "coverage_exception_sec", "phase_wait_total_sec", "conservation_residual_sec", "phase_wait_conservation_pass"])
    q_rows, summary = build_summary(revised)
    write_csv(OUT / "v2_question_phase_time.csv", q_rows)
    write_csv(OUT / "v2_summary_phase_time.csv", summary)

    rule_groups = defaultdict(lambda: {"gap_count": 0, "seconds": 0.0})
    phase_groups = defaultdict(lambda: {"gap_count": 0, "seconds": 0.0})
    for r in attribution:
        for k, name in ((rule_groups, r["allocation_rule"]), (phase_groups, r["allocated_wait_phase"])):
            k[name]["gap_count"] += 1; k[name]["seconds"] += fnum(r["duration_sec"]) or 0.0
    audit = {
        "method_version": "phase_time_v2",
        "source_files_read": len(input_paths), "gap_count": len(attribution), "registered_task_run_roster_rows": len(revised),
        "valid_timed_task_runs": sum(fnum(r.get("observed_task_span_sec")) is not None for r in revised),
        "rule_distribution": rule_groups, "phase_distribution": phase_groups,
        "conservation_failures": sum(str(r["phase_wait_conservation_pass"]).lower() == "false" for r in revised),
        "left_truncated_task_runs": sum(str(r.get("known_left_truncated")).lower() == "true" for r in revised),
        "coverage_exception_task_runs": sum((fnum(r.get("coverage_exception_sec")) or 0) > 0 for r in revised),
        "note": "Runtime complements are classified as agent non-wakeup waits. They are not ORCA wall-clock execution measurements. Small final-message persistence after runtime end remains in the observed complement and is not elevated to a coverage exception.",
    }
    (OUT / "v2_audit_summary.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding="utf-8")
    readme = """# 阶段等待时间修订 v2（待审）

本目录不改动既有统计或原始实验归档。它从冻结的 `nonwakeup_gaps.csv`、`task_run_time_and_legacy_metrics.csv` 和已审工具分类表读取，再只读解析各 gap 实际引用的 session JSONL。

每条非唤醒 gap 均有一条 `v2_gap_attribution.csv` 记录。普通 gap 的归因优先级为：下一唤醒明确业务通知（含 Slurm PENDING/queued/running）→ 仍未被同一 task/submission 终态关闭的单一 pending 业务 → 多 pending 时最新受理业务 → 最近实质业务工具。状态查询、普通 read 和工作区准备不改变最近实质业务。没有可识别业务时写入“其他/启动协调等待”，不将其称为规划时长。

知识阶段主字段 `phase_wait_retrieval_sec` 合并严格知识检索与文献入库；明细字段 `phase_wait_retrieval_query_sec` 和 `phase_wait_literature_ingestion_sec` 保留二者拆分。`result_analysis` 是结果分析阶段等待归因，不是可直接观测的科学分析时长。两个有原始消息但缺少初始 runtime 配对的 CQE 段单列 `coverage_exception_sec`，不当作等待。

每个有效 timed run 断言：`observed_task_span_sec = wakeup_union_sec + phase_wait_total_sec + coverage_exception_sec`。`source_hashes_before_after.csv` 记录本次实际读取的冻结 CSV 与 session JSONL 的前后 SHA-256。
"""
    (OUT / "README_v2_待审.md").write_text(readme, encoding="utf-8")
    after = {str(p): sha256(p) for p in input_paths}
    hashes = [{"path": p, "sha256_before": before[p], "sha256_after": after[p], "unchanged": before[p] == after[p]} for p in before]
    write_csv(OUT / "source_hashes_before_after.csv", hashes, ["path", "sha256_before", "sha256_after", "unchanged"])
    if any(not r["unchanged"] for r in hashes): raise RuntimeError("A read source changed during analysis")
    if audit["conservation_failures"]: raise RuntimeError("T=A+wait+coverage_exception conservation failed")


if __name__ == "__main__":
    main()
