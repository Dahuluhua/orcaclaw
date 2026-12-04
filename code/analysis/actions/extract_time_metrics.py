"""Read-only timing extraction for the archived ORCACLAW sessions.

All results are derived from raw session JSONL and their trajectory companions.
No calculation artifact, archive member, scoring API, or network resource is read.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import mean, stdev

DETAIL = Path(__file__).resolve().parents[3] / 'results/action_statistics/combined/details'
OUT = None
ROOTS = {}
# Strict frozen definition: only the three query tools mapped as
# knowledge_retrieval. Skills/files/local search remain their own 13-category
# counts and are never silently folded into the retrieval time headline.
RETRIEVAL_CATEGORIES = {"knowledge_retrieval"}
BUSINESS = {"retrieval", "compute_submission", "result_inspection"}
TIME_FIELDS = [
    "observed_task_span_sec", "wakeup_union_sec", "nonwakeup_gap_sec",
    "initial_unpaired_runtime_coverage_sec",
    "retrieval_tool_response_union_sec", "compute_submission_response_union_sec",
    "result_inspection_response_union_sec",
    "scientific_result_analysis_duration_sec", "all_tool_response_union_sec",
    "all_category_tool_response_union_sum_sec", "all_category_tool_response_cross_category_overlap_sec",
    "tool_response_raw_duration_sum_sec", "tool_response_union_in_wakeup_sec", "tool_response_union_outside_wakeup_sec",
    "planning_duration_sec", "wait_compute_callback_sec",
    "wait_retrieval_callback_sec", "wait_result_inspection_callback_sec", "wait_literature_ingestion_callback_sec",
    "wait_mixed_named_notification_sec", "wait_unknown_or_uncovered_sec",
    "previous_business_retrieval_gap_proxy_sec", "previous_business_compute_submission_gap_proxy_sec",
    "previous_business_result_inspection_gap_proxy_sec", "previous_business_unknown_gap_sec",
]
COUNT_TOKEN_FIELDS = [
    "primary_tool_calls", "explicit_planning_tool_calls", "candidate_planning_or_revision_messages",
    "assistant_text_messages", "tool_results", "reset_events", "raw_usage_input", "raw_usage_output",
    "raw_usage_cache_read", "raw_usage_cache_write", "raw_usage_total_tokens",
    "trajectory_usage_input", "trajectory_usage_output", "trajectory_usage_cache_read",
    "trajectory_usage_cache_write", "trajectory_usage_total", "trajectory_tool_meta_count",
]
CATEGORY_FIELDS = []


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def parse_time(value):
    if value is None or value == "":
        return None
    try:
        if isinstance(value, (int, float)):
            return float(value) / 1000.0
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(timezone.utc).timestamp()
    except (ValueError, TypeError, OverflowError):
        return None


def iso(value):
    return datetime.fromtimestamp(value, timezone.utc).isoformat().replace("+00:00", "Z") if value is not None else None


def text_content(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(str(x.get("text", "")) for x in content if isinstance(x, dict) and x.get("type") in {"text", "output_text"})
    return ""


def union(intervals):
    good = sorted((float(a), float(b)) for a, b in intervals if a is not None and b is not None and b >= a)
    merged = []
    for start, end in good:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged, sum(b - a for a, b in merged)


def overlap_seconds(left, right):
    """Seconds in the intersection of two already merged interval lists."""
    i = j = 0; total = 0.0
    while i < len(left) and j < len(right):
        total += max(0.0, min(left[i][1], right[j][1]) - max(left[i][0], right[j][0]))
        if left[i][1] <= right[j][1]: i += 1
        else: j += 1
    return total


def write_csv(path, rows, fields=None):
    if fields is None:
        fields = sorted({key for row in rows for key in row})
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def task_id(dataset, root, raw):
    rel = raw.relative_to(root)
    parts = rel.parts
    pos = parts.index("session")
    task = parts[pos - 1]
    run = parts[0] if parts[0].lower().startswith("run") else ""
    return dataset, run, task, raw.stem


def read_frozen_categories():
    by_call, by_name, legacy = {}, {}, {}
    for row in csv.DictReader((DETAIL / "details" / "tool_calls.csv").open(encoding="utf-8-sig")):
        by_call[(row["dataset"], row["session_id"], row["tool_call_id"])] = row["category_current"]
    for row in csv.DictReader((DETAIL / "tool_category_mapping.csv").open(encoding="utf-8-sig")):
        by_name[row["tool_name"]] = row["category_current"]
        legacy[row["tool_name"]] = row["category_legacy"]
    return by_call, by_name, legacy


def read_frozen_summary():
    result = {}
    for row in csv.DictReader((DETAIL / "task_summary.csv").open(encoding="utf-8-sig")):
        key = (row["dataset"], row["run"], row["task"])
        result[key] = {name: int(row.get(name) or 0) for name in COUNT_TOKEN_FIELDS}
    return result


def read_frozen_category_counts():
    """Frozen 41-tool/13-category counts, keyed at task-run granularity."""
    grouped = defaultdict(Counter)
    categories = set()
    for row in csv.DictReader((DETAIL / "details" / "tool_calls.csv").open(encoding="utf-8-sig")):
        category = row["category_current"]
        categories.add(category)
        grouped[(row["dataset"], row["run"], row["task"])][category] += 1
    fields = ["tool_calls_category__" + x for x in sorted(categories)]
    result = {}
    for key, values in grouped.items():
        result[key] = {"tool_calls_category__" + x: values.get(x, 0) for x in categories}
    return result, fields


def read_known_left_truncation():
    """Reuse the prior audit's explicit first-user completion-notice flag."""
    out = set()
    for row in csv.DictReader((DETAIL / "session_summary.csv").open(encoding="utf-8-sig")):
        if str(row.get("first_user_is_completion_notice", "")).strip().lower() == "true":
            out.add((row["dataset"], row["run"], row["task"], row["session_id"]))
    return out


def broad(category):
    if category in RETRIEVAL_CATEGORIES:
        return "retrieval"
    return category


def parse_session(dataset, root, raw, category_by_call, category_by_name, known_left_truncated, hashes):
    dataset, run, task, sid = task_id(dataset, root, raw)
    trajectory = raw.with_name(raw.stem + ".trajectory.jsonl")
    pointer = raw.with_name(raw.stem + ".trajectory-path.json")
    for kind, path in (("raw", raw), ("trajectory", trajectory), ("pointer", pointer)):
        if path.exists():
            hashes.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "kind": kind, "path": str(path), "sha256_before": sha256(path)})
    raw_records, calls, results = [], [], []
    first_user, last_message, raw_errors = None, None, 0
    with raw.open("r", encoding="utf-8") as fh:
        for line_no, line in enumerate(fh, 1):
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                raw_errors += 1; continue
            outer = parse_time(rec.get("timestamp"))
            if rec.get("type") != "message" or not isinstance(rec.get("message"), dict):
                continue
            msg = rec["message"]; role = msg.get("role", "")
            if outer is not None:
                last_message = max(last_message, outer) if last_message is not None else outer
            raw_records.append({"line": line_no, "outer": outer, "inner": parse_time(msg.get("timestamp")), "role": role, "text": text_content(msg.get("content"))})
            if role == "user" and outer is not None and first_user is None:
                first_user = outer
            if role == "assistant":
                content = msg.get("content") if isinstance(msg.get("content"), list) else []
                for part in content:
                    if isinstance(part, dict) and part.get("type") == "toolCall":
                        cid = str(part.get("id") or "")
                        name = str(part.get("name") or "")
                        category = category_by_call.get((dataset, sid, cid), category_by_name.get(name, "unmapped"))
                        calls.append({"id": cid, "name": name, "category_current": category, "broad_category": broad(category), "time": outer, "line": line_no})
            elif role == "toolResult":
                results.append({"id": str(msg.get("toolCallId") or ""), "name": str(msg.get("toolName") or ""), "time": outer, "line": line_no})
    starts, wakeups, orphan_ends, traj_errors, all_runtime_starts, all_runtime_ends = [], [], [], 0, [], []
    if trajectory.exists():
        with trajectory.open("r", encoding="utf-8") as fh:
            for line_no, line in enumerate(fh, 1):
                try: event = json.loads(line)
                except json.JSONDecodeError: traj_errors += 1; continue
                typ, ts = event.get("type"), parse_time(event.get("ts"))
                if typ == "session.started":
                    all_runtime_starts.append(ts)
                    starts.append({"time": ts, "line": line_no, "trace": str(event.get("traceId") or ""), "run_id": str(event.get("runId") or "")})
                elif typ == "session.ended":
                    all_runtime_ends.append(ts)
                    # Sequential matching within trace/run; run_id is never deduplicated.
                    match = next((i for i in range(len(starts) - 1, -1, -1) if starts[i]["trace"] == str(event.get("traceId") or "") and starts[i]["run_id"] == str(event.get("runId") or "")), None)
                    if match is None:
                        orphan_ends.append({"line": line_no, "time": ts, "trace": str(event.get("traceId") or ""), "run_id": str(event.get("runId") or "")})
                    else:
                        start = starts.pop(match)
                        if start["time"] is None or ts is None or ts < start["time"]:
                            orphan_ends.append({"line": line_no, "time": ts, "trace": start["trace"], "run_id": start["run_id"], "reason": "invalid_or_negative_pair"})
                        else:
                            wakeups.append({"dataset": dataset, "run": run, "task": task, "session_id": sid, "start_ts": iso(start["time"]), "end_ts": iso(ts), "duration_sec": ts-start["time"], "start_line": start["line"], "end_line": line_no, "trace_id": start["trace"], "run_id": start["run_id"]})
    t_start_candidates = [x for x in (first_user, min((x for x in all_runtime_starts if x is not None), default=None)) if x is not None]
    t_end_candidates = [x for x in (last_message, max((x for x in all_runtime_ends if x is not None), default=None)) if x is not None]
    task_start, task_end = (min(t_start_candidates), max(t_end_candidates)) if t_start_candidates and t_end_candidates and max(t_end_candidates) >= min(t_start_candidates) else (None, None)
    clipped_wakeups = []
    for w in wakeups:
        a, b = parse_time(w["start_ts"]), parse_time(w["end_ts"])
        if task_start is not None: a, b = max(a, task_start), min(b, task_end)
        if b >= a: clipped_wakeups.append((a, b))
    wake_union, wake_sec = union(clipped_wakeups)
    calls_by_id = defaultdict(list)
    for c in calls: calls_by_id[c["id"]].append(c)
    used, windows, anomalies = set(), [], []
    for res in results:
        candidates = [(i, c) for i, c in enumerate(calls_by_id.get(res["id"], [])) if (res["id"], i) not in used and c["time"] is not None and res["time"] is not None and res["time"] >= c["time"]]
        if len(candidates) != 1:
            anomalies.append({"dataset":dataset,"run":run,"task":task,"session_id":sid,"kind":"ambiguous_or_missing_tool_pair","result_line":res["line"],"tool_call_id":res["id"],"candidate_count":len(candidates)})
            continue
        i, call = candidates[0]; used.add((res["id"], i))
        a, b = call["time"], res["time"]
        outside = 0.0
        if task_start is not None:
            ca, cb = max(a, task_start), min(b, task_end)
            outside = max(0.0, (b-a) - max(0.0, cb-ca)); a, b = ca, cb
        if b < a: continue
        windows.append({"dataset":dataset,"run":run,"task":task,"session_id":sid,"tool_call_id":res["id"],"tool_name":call["name"],"category_current":call["category_current"],"broad_category":call["broad_category"],"call_line":call["line"],"result_line":res["line"],"start_ts":iso(a),"end_ts":iso(b),"duration_sec":b-a,"seconds_outside_task_span":outside})
    # Complement of runtime union in the observed task envelope.
    gaps = []
    cursor = task_start
    for a, b in wake_union:
        if cursor is not None and a > cursor: gaps.append([cursor, a])
        cursor = max(cursor, b) if cursor is not None else b
    if cursor is not None and task_end is not None and task_end > cursor: gaps.append([cursor, task_end])
    gap_rows = []
    for a, b in gaps:
        prior = [w for w in wakeups if parse_time(w["end_ts"]) is not None and parse_time(w["end_ts"]) <= a + 1e-6]
        prior_end = max(prior, key=lambda w: parse_time(w["end_ts"])) if prior else None
        proxy = "unknown"
        if prior_end:
            ws, we = parse_time(prior_end["start_ts"]), parse_time(prior_end["end_ts"])
            prior_windows = [x for x in windows if parse_time(x["end_ts"]) is not None and ws <= parse_time(x["end_ts"]) <= we and x["broad_category"] in BUSINESS]
            if prior_windows: proxy = max(prior_windows, key=lambda x: parse_time(x["end_ts"]))["broad_category"]
        # Match only the first user record associated with the next paired
        # wakeup. Parsing is line-anchored, so a copied user goal cannot supply a
        # fake task type.
        next_wake = min((w for w in wakeups if parse_time(w["start_ts"]) >= b - 1e-6), key=lambda w: parse_time(w["start_ts"]), default=None)
        upcoming = []
        if next_wake:
            ns, ne = parse_time(next_wake["start_ts"]), parse_time(next_wake["end_ts"])
            upcoming = [r for r in raw_records if r["role"] == "user" and r["outer"] is not None and ns - 1.0 <= r["outer"] <= ne]
        notice_text = upcoming[0]["text"] if upcoming else ""
        task_types = []
        for notice_line in notice_text.splitlines():
            hit = re.match(r"^\s*(?:ORCA background task\s+(?:completed|failed|pending):|[-*]\s*(?:completed|failed|pending):)\s*([A-Za-z0-9_.-]+)\b", notice_line, re.I)
            if hit:
                task_types.append(hit.group(1).lower())
        unique_types = sorted(set(task_types))
        if unique_types == ["remote_submission_monitor"]:
            causal = "compute_callback_remote_submission_monitor"
        elif unique_types == ["paperqa_query"]:
            causal = "retrieval_callback_paperqa_query"
        elif unique_types == ["paperqa_ingest"]:
            causal = "literature_ingestion_callback_paperqa_ingest"
        elif unique_types == ["result_inspection"]:
            causal = "result_inspection_callback"
        elif len(unique_types) > 1:
            causal = "mixed_named_notification"
        elif unique_types:
            causal = "noncompute_named_notification"
        else:
            causal = "unparseable_or_no_notification"
        if orphan_ends and task_start is not None and abs(a - task_start) < 1e-6:
            # A raw-active prefix preceding an orphan runtime end lacks its
            # matching start. It is unknown runtime coverage, never waiting.
            causal = "initial_runtime_coverage_missing"
            unique_types = []
            task_types = []
        gap_rows.append({"dataset":dataset,"run":run,"task":task,"session_id":sid,"source_file":str(raw),"start_ts":iso(a),"end_ts":iso(b),"duration_sec":b-a,"causal_evidence_class":causal,"notification_task_types":";".join(unique_types),"notification_pattern_count":len(task_types),"previous_business_operation_gap_proxy":proxy,"preceding_wakeup_end_line":prior_end["end_line"] if prior_end else "","next_wakeup_start_line":next_wake["start_line"] if next_wake else "","next_user_line":upcoming[0]["line"] if upcoming else ""})
    def category_union(name):
        return union([(parse_time(x["start_ts"]), parse_time(x["end_ts"])) for x in windows if x["broad_category"] == name])[1]
    all_tool_merged, all_tool_union = union([(parse_time(x["start_ts"]), parse_time(x["end_ts"])) for x in windows])
    all_categories = sorted({x["category_current"] for x in windows})
    category_union_sum = sum(union([(parse_time(x["start_ts"]), parse_time(x["end_ts"])) for x in windows if x["category_current"] == category])[1] for category in all_categories)
    in_wakeup = overlap_seconds(all_tool_merged, wake_union)
    first_paired_start = min((parse_time(w["start_ts"]) for w in wakeups), default=None)
    orphan_before_first_pair = any(x.get("time") is not None and first_paired_start is not None and x["time"] <= first_paired_start for x in orphan_ends)
    initial_unpaired = (first_paired_start-task_start) if orphan_before_first_pair and task_start is not None else None
    metrics = {"dataset":dataset,"run":run,"task":task,"session_id":sid,"known_left_truncated":(dataset,run,task,sid) in known_left_truncated,"runtime_coverage_incomplete":bool(starts or orphan_ends),"initial_runtime_coverage_missing":orphan_before_first_pair,"observed_start_ts":iso(task_start),"observed_end_ts":iso(task_end),"observed_task_span_sec": (task_end-task_start) if task_start is not None else None,"wakeup_union_sec":wake_sec,"nonwakeup_gap_sec":sum(b-a for a,b in gaps),"initial_unpaired_runtime_coverage_sec":initial_unpaired,"retrieval_tool_response_union_sec":category_union("retrieval"),"compute_submission_response_union_sec":category_union("compute_submission"),"result_inspection_response_union_sec":category_union("result_inspection"),"scientific_result_analysis_duration_sec":None,"all_tool_response_union_sec":all_tool_union,"all_category_tool_response_union_sum_sec":category_union_sum,"all_category_tool_response_cross_category_overlap_sec":max(0.0, category_union_sum-all_tool_union),"tool_response_raw_duration_sum_sec":sum(x["duration_sec"] for x in windows),"tool_response_union_in_wakeup_sec":in_wakeup,"tool_response_union_outside_wakeup_sec":all_tool_union-in_wakeup,"planning_duration_sec":None,"wait_compute_callback_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] == "compute_callback_remote_submission_monitor"),"wait_retrieval_callback_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] == "retrieval_callback_paperqa_query"),"wait_result_inspection_callback_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] == "result_inspection_callback"),"wait_literature_ingestion_callback_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] == "literature_ingestion_callback_paperqa_ingest"),"wait_mixed_named_notification_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] == "mixed_named_notification"),"wait_unknown_or_uncovered_sec":sum(x["duration_sec"] for x in gap_rows if x["causal_evidence_class"] in {"unparseable_or_no_notification", "initial_runtime_coverage_missing"}),"previous_business_retrieval_gap_proxy_sec":sum(x["duration_sec"] for x in gap_rows if x["previous_business_operation_gap_proxy"] == "retrieval"),"previous_business_compute_submission_gap_proxy_sec":sum(x["duration_sec"] for x in gap_rows if x["previous_business_operation_gap_proxy"] == "compute_submission"),"previous_business_result_inspection_gap_proxy_sec":sum(x["duration_sec"] for x in gap_rows if x["previous_business_operation_gap_proxy"] == "result_inspection"),"previous_business_unknown_gap_sec":sum(x["duration_sec"] for x in gap_rows if x["previous_business_operation_gap_proxy"] == "unknown"),"raw_parse_errors":raw_errors,"trajectory_parse_errors":traj_errors,"unmatched_started":len(starts),"unmatched_ended":len(orphan_ends),"tool_window_pairing_anomalies":len(anomalies),"wakeup_union_assertion_sec":sum(b-a for a,b in wake_union),"gap_bucket_assertion_sec":sum(x["duration_sec"] for x in gap_rows)}
    anomalies += [{"dataset":dataset,"run":run,"task":task,"session_id":sid,"kind":"unmatched_trajectory_end","source_line":x.get("line"),"detail":x.get("reason", "no_prior_matching_start")} for x in orphan_ends]
    anomalies += [{"dataset":dataset,"run":run,"task":task,"session_id":sid,"kind":"unmatched_trajectory_start","source_line":x.get("line"),"detail":"no_subsequent_matching_end"} for x in starts]
    return metrics, wakeups, windows, gap_rows, anomalies


def sample_sd(values): return stdev(values) if len(values) > 1 else None
def avg(values): return mean(values) if values else None

def pct(num, den): return (100.0*num/den) if num is not None and den not in (None, 0) else None


def summarise(rows, group_fields, level):
    groups = defaultdict(list)
    for row in rows: groups[tuple(row.get(k, "") for k in group_fields)].append(row)
    out = []
    metric_fields = TIME_FIELDS + COUNT_TOKEN_FIELDS + CATEGORY_FIELDS
    for key, group in sorted(groups.items()):
        row = dict(zip(group_fields, key)); row["level"] = level
        row["n_task_runs"] = sum(int(x.get("n_task_runs", 1)) for x in group)
        row["n_questions"] = len({(x.get("dataset", ""),x.get("task", "")) for x in group if x.get("task", "") and int(x.get("n_task_runs", 1) or 0) > 0}) or len(group)
        for field in metric_fields:
            vals = [float(x[field]) for x in group if x.get(field) is not None]
            row[field] = avg(vals); row[field + "_sample_sd"] = sample_sd(vals)
        run_ratios = [x.get("wakeup_pct_mean_of_ratios") if x.get("wakeup_pct_mean_of_ratios") is not None else pct(x.get("wakeup_union_sec"), x.get("observed_task_span_sec")) for x in group]
        run_ratios = [x for x in run_ratios if x is not None]
        row["wakeup_pct_mean_of_ratios"] = avg(run_ratios)
        row["wakeup_pct_ratio_of_means"] = pct(row["wakeup_union_sec"], row["observed_task_span_sec"])
        row["wakeup_pct_pooled"] = pct(sum(float(x["wakeup_union_sec"]) for x in group if x.get("wakeup_union_sec") is not None), sum(float(x["observed_task_span_sec"]) for x in group if x.get("observed_task_span_sec") is not None))
        for field in TIME_FIELDS:
            if field in {"observed_task_span_sec", "wakeup_union_sec"}:
                continue
            ratios = [x.get(field + "_pct_mean_of_ratios") if x.get(field + "_pct_mean_of_ratios") is not None else pct(x.get(field), x.get("observed_task_span_sec")) for x in group]
            row[field + "_pct_mean_of_ratios"] = avg([x for x in ratios if x is not None])
            row[field + "_pct_ratio_of_means"] = pct(row.get(field), row.get("observed_task_span_sec"))
        out.append(row)
    return out


def main():
    import argparse
    global OUT, ROOTS
    ap = argparse.ArgumentParser(description='Recompute timing windows from archived raw sessions')
    ap.add_argument('--raw-root', required=True, type=Path)
    ap.add_argument('--output', required=True, type=Path)
    args = ap.parse_args()
    OUT = args.output.resolve()
    raw = args.raw_root.resolve()
    if OUT == raw or raw in OUT.parents:
        ap.error('Output must be outside the raw input directory')
    ROOTS = {'UQE': raw/'UQE_12_runs_final', 'CQE': raw/'CQE15_runs_final', 'SQT': raw/'SQT_7_final'}
    OUT.mkdir(parents=True, exist_ok=True)
    category_by_call, category_by_name, legacy = read_frozen_categories()
    frozen = read_frozen_summary()
    frozen_category_counts, CATEGORY_FIELDS[:] = read_frozen_category_counts()
    known_left_truncated = read_known_left_truncation()
    input_hashes = []
    for path, kind in ((DETAIL / "details" / "tool_calls.csv", "frozen_tool_call_category_join"), (DETAIL / "tool_category_mapping.csv", "frozen_41_tool_mapping"), (DETAIL / "task_summary.csv", "frozen_count_token_baseline"), (DETAIL / "session_summary.csv", "frozen_left_truncation_flag")):
        input_hashes.append({"dataset":"","run":"","task":"","session_id":"","kind":kind,"path":str(path),"sha256_before":sha256(path)})
    metrics, wakeups, windows, gaps, anomalies = [], [], [], [], []
    for dataset, root in ROOTS.items():
        raws = sorted(p for p in root.rglob("session/*.jsonl") if not p.name.endswith(".trajectory.jsonl"))
        for raw in raws:
            parsed = parse_session(dataset, root, raw, category_by_call, category_by_name, known_left_truncated, input_hashes)
            metrics.append(parsed[0]); wakeups.extend(parsed[1]); windows.extend(parsed[2]); gaps.extend(parsed[3]); anomalies.extend(parsed[4])
    for row in input_hashes:
        row["sha256_after"] = sha256(Path(row["path"]))
        row["unchanged"] = row["sha256_before"] == row["sha256_after"]
    # Join frozen counts/tokens. A timing observation lacking the frozen baseline remains missing, never zero-filled.
    for row in metrics:
        baseline = frozen.get((row["dataset"], row["run"], row["task"]))
        for field in COUNT_TOKEN_FIELDS: row[field] = baseline.get(field) if baseline else None
        # Raw assistant usage explicitly reports cacheWrite=0; trajectory usage
        # omits it, so only the latter must remain missing rather than zero.
        row["trajectory_usage_cache_write"] = None
        row.update(frozen_category_counts.get((row["dataset"], row["run"], row["task"]), {field: None for field in CATEGORY_FIELDS}))
        row["baseline_found"] = baseline is not None
        row["wakeup_pct_of_observed"] = pct(row["wakeup_union_sec"], row["observed_task_span_sec"])
        row["nonwakeup_pct_of_observed"] = pct(row["nonwakeup_gap_sec"], row["observed_task_span_sec"])
        for field in ("retrieval_tool_response_union_sec", "compute_submission_response_union_sec", "result_inspection_response_union_sec", "wait_compute_callback_sec", "previous_business_retrieval_gap_proxy_sec", "previous_business_compute_submission_gap_proxy_sec", "previous_business_result_inspection_gap_proxy_sec"):
            row[field.replace("_sec", "_pct_of_observed")] = pct(row[field], row["observed_task_span_sec"])
    # Explicitly register empty QTB6/QTB7 directories without assigning zero time/count/token values.
    present = {(x["dataset"], x["run"], x["task"]) for x in metrics}
    for run in ["run1", "run2", "run3", "run4", "run5"]:
        for task in ["QTB6", "QTB7"]:
            if ("CQE", run, task) not in present:
                metrics.append({"dataset":"CQE","run":run,"task":task,"session_id":"","coverage_status":"empty_session_dir_no_raw_jsonl_all_metrics_na", **{x:None for x in TIME_FIELDS + COUNT_TOKEN_FIELDS + CATEGORY_FIELDS}})
    valid = [x for x in metrics if x.get("session_id")]
    task_mean = summarise(valid, ["dataset", "task"], "question_mean_across_valid_runs")
    # Registry rows make the CQE single-question table complete (17 tasks) while
    # preserving absent evidence as null and excluding them from 34-task macros.
    for task in ("QTB6", "QTB7"):
        task_mean.append({"dataset":"CQE", "task":task, "level":"question_mean_no_observable_runs_all_metrics_na", "n_task_runs":0, "n_questions":0, **{field:None for field in TIME_FIELDS + COUNT_TOKEN_FIELDS + CATEGORY_FIELDS}})
    dataset_macro = summarise(task_mean, ["dataset"], "dataset_overall_equal_question_macro")
    dataset_run = summarise(valid, ["dataset"], "dataset_overall_task_run_weighted")
    all_macro = summarise(task_mean, [], "all_34_questions_equal_macro")
    all_run = summarise(valid, [], "all_142_runs_weighted")
    summary = task_mean + dataset_macro + dataset_run + all_macro + all_run
    # Sensitivity only removes the seven runs whose previous audit identifies an
    # explicit completion notification as their first observable user event.
    sensitivity_valid = [x for x in valid if not x.get("known_left_truncated")]
    sensitivity_question = summarise(sensitivity_valid, ["dataset", "task"], "sensitivity_question_mean_excluding_known_left_truncated")
    sensitivity = summarise(sensitivity_question, ["dataset"], "sensitivity_dataset_equal_question_macro") + summarise(sensitivity_question, [], "sensitivity_all_34_questions_equal_macro")
    runtime_complete = [x for x in valid if not x.get("runtime_coverage_incomplete")]
    both_complete = [x for x in runtime_complete if not x.get("known_left_truncated")]
    def sensitivity_rows(source, label):
        qs = summarise(source, ["dataset", "task"], label + "_question_mean")
        return summarise(qs, ["dataset"], label + "_dataset_equal_question_macro") + summarise(qs, [], label + "_all_valid_questions_equal_macro")
    sensitivity_runtime = sensitivity_rows(runtime_complete, "sensitivity_excluding_2_runtime_coverage_incomplete")
    sensitivity_both = sensitivity_rows(both_complete, "sensitivity_excluding_7_left_truncated_and_2_runtime_incomplete")
    fields = ["dataset","run","task","session_id","coverage_status","known_left_truncated","runtime_coverage_incomplete","initial_runtime_coverage_missing","observed_start_ts","observed_end_ts"] + TIME_FIELDS + ["wakeup_pct_of_observed","nonwakeup_pct_of_observed"] + COUNT_TOKEN_FIELDS + CATEGORY_FIELDS + ["baseline_found","raw_parse_errors","trajectory_parse_errors","unmatched_started","unmatched_ended","tool_window_pairing_anomalies","wakeup_union_assertion_sec","gap_bucket_assertion_sec"]
    write_csv(OUT / "task_run_time_and_legacy_metrics.csv", sorted(metrics, key=lambda x:(x["dataset"],x["task"],x["run"])), fields)
    write_csv(OUT / "wakeup_intervals.csv", wakeups)
    write_csv(OUT / "tool_response_windows.csv", windows)
    write_csv(OUT / "nonwakeup_gaps.csv", gaps)
    notice_groups = defaultdict(list)
    for gap in gaps: notice_groups[gap["causal_evidence_class"]].append(gap)
    notice_rows, notice_samples = [], []
    for evidence, rows in sorted(notice_groups.items()):
        notice_rows.append({"causal_evidence_class":evidence,"gap_count":len(rows),"total_gap_sec":sum(float(x["duration_sec"]) for x in rows),"distinct_notification_task_types":";".join(sorted({x["notification_task_types"] for x in rows if x["notification_task_types"]}))})
        notice_samples.extend([{**{k:x.get(k, "") for k in ("dataset","run","task","session_id","source_file","next_user_line","next_wakeup_start_line","start_ts","end_ts","duration_sec","notification_task_types","notification_pattern_count")},"causal_evidence_class":evidence} for x in rows[:3]])
    write_csv(OUT / "wait_notification_diagnostics.csv", notice_rows)
    write_csv(OUT / "wait_notification_samples.csv", notice_samples)
    write_csv(OUT / "timing_anomalies.csv", anomalies)
    write_csv(OUT / "source_hashes_before_after.csv", input_hashes)
    write_csv(OUT / "summary_time_count_token.csv", summary)
    write_csv(OUT / "sensitivity_excluding_7_known_left_truncated.csv", sensitivity)
    write_csv(OUT / "sensitivity_excluding_2_runtime_coverage_incomplete.csv", sensitivity_runtime)
    write_csv(OUT / "sensitivity_excluding_7_left_truncated_and_2_runtime_incomplete.csv", sensitivity_both)
    assertions = {"valid_task_runs":len(valid),"registered_empty_cqe_task_runs":len(metrics)-len(valid),"known_left_truncated_task_runs":sum(bool(x.get("known_left_truncated")) for x in valid),"runtime_coverage_incomplete_task_runs":sum(bool(x.get("runtime_coverage_incomplete")) for x in valid),"T_equals_A_plus_W_each_run":all(abs(x["observed_task_span_sec"]-x["wakeup_union_sec"]-x["nonwakeup_gap_sec"]) < 1e-6 for x in valid),"wakeup_union_matches_sum":all(abs(x["wakeup_union_sec"]-x["wakeup_union_assertion_sec"]) < 1e-8 for x in valid),"gap_bucket_matches_W":all(abs(x["nonwakeup_gap_sec"]-x["gap_bucket_assertion_sec"]) < 1e-8 for x in valid),"strong_wait_partition_matches_W":all(abs(x["nonwakeup_gap_sec"] - sum(float(x[field] or 0) for field in ("wait_compute_callback_sec","wait_retrieval_callback_sec","wait_result_inspection_callback_sec","wait_literature_ingestion_callback_sec","wait_mixed_named_notification_sec","wait_unknown_or_uncovered_sec"))) < 1e-6 for x in valid),"all_hashes_unchanged":all(x["unchanged"] for x in input_hashes),"unmatched_started":sum(x["unmatched_started"] for x in valid),"unmatched_ended":sum(x["unmatched_ended"] for x in valid),"tool_pairing_anomalies":sum(x["tool_window_pairing_anomalies"] for x in valid)}
    report = {"methods":{"T":"min(first valid raw user outer timestamp, first runtime session.started) to max(last raw message outer timestamp, last runtime session.ended); orphan end is retained for T but never A","A":"union of sequentially traceId+runId matched session.started/session.ended intervals; runId is provenance only and never a unique key","tool_windows":"raw assistant toolCall outer completion timestamp to uniquely matched raw toolResult outer timestamp; response proxy, not ORCA execution duration","planning":"unobservable: planning_duration_sec is null","wait":"nonwakeup complement is causally unknown unless the next user notification has a bounded ORCA-background header naming remote_submission_monitor; previous-business gaps are labeled sequential proxy only"},"assertions":assertions,"source_files_hashed":len(input_hashes),"summary_rows":summary}
    (OUT / "time_analysis_summary.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    dictionary = {"observed_task_span_sec":{"meaning":"Archived observable task span T: earlier of first valid raw user outer timestamp / first runtime start to later of final raw message outer timestamp / final runtime end. It is not a guaranteed complete real task duration."},"wakeup_union_sec":{"meaning":"A: union of paired session.started to session.ended wall-clock intervals. Includes synchronous tool waits and is not pure reasoning time."},"nonwakeup_gap_sec":{"meaning":"W: complement of paired A inside T. It means not covered by a paired wakeup interval, not proof that the system was asleep; each valid task-run asserts T=A+W."},"initial_unpaired_runtime_coverage_sec":{"meaning":"For a trajectory with an orphan initial session.ended, the span from T start to first paired wakeup start. It is retained in W/unknown and flags incomplete runtime coverage."},"planning_duration_sec":{"meaning":"Null: archived evidence does not identify a planning phase duration."},"retrieval_tool_response_union_sec":{"meaning":"Union of assistant toolCall-to-matched-toolResult outer-timestamp windows for the strict frozen knowledge_retrieval category only. Response-window proxy only."},"compute_submission_response_union_sec":{"meaning":"Union of compute_submission tool response windows. It is not ORCA execution wall time."},"result_inspection_response_union_sec":{"meaning":"Union of result_inspection tool response windows. It is not a scientific-result-analysis duration."},"scientific_result_analysis_duration_sec":{"meaning":"Null: no defensible phase boundary exists for scientific analysis."},"all_tool_response_union_sec":{"meaning":"Union across all uniquely paired tool windows."},"all_category_tool_response_union_sum_sec":{"meaning":"Sum of per-current-category unions across all 13 frozen categories. May exceed all_tool_response_union_sec because categories overlap."},"all_category_tool_response_cross_category_overlap_sec":{"meaning":"All-category union sum minus all-tool union; quantifies cross-category overlap."},"tool_response_union_outside_wakeup_sec":{"meaning":"Portion of all-tool union not intersecting A; retained as diagnostic rather than silently removed."},"wait_compute_callback_sec":{"meaning":"Only W gaps whose next wakeup's bounded notification header says ORCA background completed/updates ready and remote_submission_monitor. Stronger evidence than sequential proxy but still not ORCA wall time."},"previous_business_*_gap_proxy_sec":{"meaning":"Exclusive partition of W by the last strict business tool in the preceding wakeup. It is a temporal-order proxy, not causal attribution."},"*_pct_ratio_of_means":{"meaning":"Ratio of aggregate/mean seconds, useful as a duration-composition display."},"*_pct_mean_of_ratios":{"meaning":"Run proportion first, then task mean, then equal-question macro mean. It is not generally equal to ratio_of_means."},"trajectory_usage_total":{"meaning":"Primary frozen trajectory-token total. Cache-write token fields are null because absent in the archived schema."}}
    (OUT / "metric_dictionary.json").write_text(json.dumps(dictionary, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# ORCACLAW 时长与单题统计（待审）", "", "本报告由 `time_analysis_summary.json` 和 CSV 自动生成。T 为**归档可观测任务跨度**，A 为已配对唤醒区间并集；A 包含同步工具等待，不能解释为纯推理时间。W 是 T 中**未被成对唤醒覆盖的余时**，不证明系统未唤醒。", "", "规划真实时长不可观测，记为 NA。检索、计算提交、结果检查的时长是 raw toolCall→toolResult 的响应窗口并集；计算提交窗口不等同 ORCA 计算墙时。成对唤醒未覆盖余时的业务归因默认为 unknown；“previous business”仅为顺序代理。", "", "比例同时提供：`*_pct_ratio_of_means`（平均秒数之比，便于构成展示）和 `*_pct_mean_of_ratios`（先逐运行占比、再题内均值、再题宏均值）。两者不可互换。工具类别并集可能重叠，`all_tool_response_union_sec` 与类别并集之和分列，`all_category_tool_response_cross_category_overlap_sec` 标示差额。", "", f"有效 task-run：{assertions['valid_task_runs']}；明确左截断：{assertions['known_left_truncated_task_runs']}；登记为空且全部 NA 的 QTB6/QTB7 task-run：{assertions['registered_empty_cqe_task_runs']}；孤立 ended：{assertions['unmatched_ended']}；孤立 started：{assertions['unmatched_started']}。", "", "详见 `summary_time_count_token.csv`（单题均值、数据集总体宏均值、运行加权均值、全体34题宏均值和142次运行加权均值），以及三个敏感性 CSV。"]
    (OUT / "README_待审.md").write_text("\n".join(lines)+"\n", encoding="utf-8")


if __name__ == "__main__": main()
