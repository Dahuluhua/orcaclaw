"""Offline ORCACLAW session audit and item-by-item LLM evaluation."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import statistics
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter, defaultdict, deque
from datetime import datetime
from pathlib import Path
from threading import Condition
from typing import Any

ROOT = Path(__file__).resolve().parent
RUBRIC = ROOT / "rubric" / "agent_process_20_v3.md"
ITEM_RE = re.compile(r"^\| (AP\d{2}) \| ([^|]+) \| (Yes|No) \| ([^|]+) \|", re.M)
SENSITIVE = re.compile(r"(?i)(sk-[A-Za-z0-9_-]{12,}|(?:api[_-]?key|authorization|password|token)\s*[:=]\s*[\"']?[^\s\"',}]+)")


def scrub(value: Any) -> str:
    return SENSITIVE.sub("[REDACTED]", str(value))


def read_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def dump_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding="utf-8")


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    # Excel on Windows otherwise commonly opens UTF-8 Chinese paths as GBK.
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def content_text(parts: Any) -> str:
    if isinstance(parts, str):
        return parts
    if not isinstance(parts, list):
        return str(parts) if parts is not None else ""
    return "\n".join(str(p.get("text", "")) for p in parts if isinstance(p, dict) and p.get("type") == "text")


def parse_ts(value: Any) -> datetime | None:
    try:
        if isinstance(value, (int, float)):
            return datetime.fromtimestamp(value / 1000, tz=__import__("datetime").timezone.utc)
        if value:
            return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (ValueError, OverflowError, TypeError):
        pass
    return None


def category(name: str, args: Any = None) -> str:
    n = name.lower()
    if "query" in n or "search" in n or "manual" in n:
        return "knowledge_retrieval"
    if n in {"read", "read_file"}:
        blob = str(args).lower()
        return "skill_read" if "skill.md" in blob or "/skills/" in blob or "\\skills\\" in blob else "file_read"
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


def extracted_status(text: str, is_error: bool = False) -> str:
    try:
        obj = json.loads(text)
        if isinstance(obj, dict) and isinstance(obj.get("status"), str):
            return str(obj["status"])
    except (ValueError, TypeError):
        pass
    if is_error:
        return "tool_error"
    if re.search(r"\b(error|failed|blocked)\b", text[:250], re.I):
        return "inspect_response"
    return "unclassified"


def canonical_messages(raw: list[dict] | None, trace: list[dict] | None) -> tuple[list[dict], str, list[str]]:
    warnings: list[str] = []
    if raw:
        messages = [dict(x["message"], _record_id=x.get("id"), _ts=x.get("timestamp")) for x in raw if x.get("type") == "message" and isinstance(x.get("message"), dict)]
        return messages, "raw_session", warnings
    if not trace:
        raise ValueError("Neither a raw session nor a runtime trajectory was supplied")
    seen: set[str] = set()
    messages = []
    for event in trace:
        if event.get("type") != "model.completed":
            continue
        for msg in event.get("data", {}).get("messagesSnapshot", []):
            if not isinstance(msg, dict):
                continue
            if msg.get("truncated"):
                warnings.append("A runtime messagesSnapshot contains trajectory-array-size-limit; its later messages may be unavailable.")
                continue
            key = hashlib.sha256(json.dumps(msg, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
            if key not in seen:
                seen.add(key)
                messages.append(dict(msg, _record_id="snapshot_" + key[:16], _ts=msg.get("timestamp")))
    warnings.append("Raw session absent: messages reconstructed from possibly truncated runtime snapshots; tool call coverage may be incomplete.")
    return messages, "runtime_snapshot_fallback", list(dict.fromkeys(warnings))


def build_events(messages: list[dict]) -> list[dict]:
    result = []
    for msg in messages:
        role = msg.get("role", "unknown")
        rid = str(msg.get("_record_id") or f"message_{len(result)+1}")
        ts = msg.get("_ts") or msg.get("timestamp")
        txt = content_text(msg.get("content"))
        base = {"timestamp": str(ts or ""), "record_id": rid, "role": role}
        if txt or role == "toolResult":
            data = dict(base, event_id=f"E{len(result)+1:05d}", kind="tool_result" if role == "toolResult" else "message", tool_name=msg.get("toolName", ""), tool_call_id=msg.get("toolCallId", ""), category="tool_feedback" if role == "toolResult" else "agent_decision" if role == "assistant" else "external_input", status=extracted_status(txt, bool(msg.get("isError"))) if role == "toolResult" else "", text=scrub(txt), arguments="")
            result.append(data)
        for part in msg.get("content", []) if isinstance(msg.get("content"), list) else []:
            if not isinstance(part, dict) or part.get("type") != "toolCall":
                continue
            args = part.get("arguments", {})
            arg_string = json.dumps(args, ensure_ascii=False, default=str) if not isinstance(args, str) else args
            result.append(dict(base, event_id=f"E{len(result)+1:05d}", kind="tool_call", tool_name=part.get("name", ""), tool_call_id=part.get("id", ""), category=category(str(part.get("name", "")), arg_string), status="", text="", arguments=scrub(arg_string)))
    return result


def make_spans(events: list[dict]) -> list[dict]:
    """Candidate behavior spans; these are retrieval aids, not final quality labels."""
    spans = []
    for i, event in enumerate(events):
        role, kind, cat = event["role"], event["kind"], event["category"]
        text = event["text"] if kind != "tool_call" else event["arguments"]
        labels = []
        if kind == "tool_call":
            labels.append(cat)
        if role == "assistant" and kind == "message":
            if re.search(r"\b(plan|first|next|workflow|branch|instead|revise|change|let me|need to)\b", text, re.I):
                labels.append("candidate_planning_or_revision")
            if re.search(r"\b(error|failed|blocked|fix|correct|retry|resubmit|cancel)\b", text, re.I):
                labels.append("candidate_recovery")
            if re.search(r"\b(output|result|extract|analy[sz]|compare|conclud|read)\b", text, re.I):
                labels.append("candidate_analysis")
        if kind == "tool_result" and event["status"].lower() in {"failed", "blocked", "error", "tool_error"}:
            labels.append("failure_signal")
        if kind == "tool_result" and event["status"] in {"completed", "success"}:
            labels.append("completion_signal")
        for label in labels:
            neighbor = events[min(i + 1, len(events)-1)]["event_id"] if events else ""
            spans.append({"span_id": f"S{len(spans)+1:05d}", "label": label, "start_event": event["event_id"], "end_event": neighbor, "status": "candidate_only", "evidence_excerpt": scrub(text[:350]).replace("\n", " ")})
    return spans


def trace_metrics(trace: list[dict] | None) -> dict:
    if not trace:
        return {"available": False}
    completes = [e for e in trace if e.get("type") == "model.completed"]
    artifacts = [e for e in trace if e.get("type") == "trace.artifacts"]
    usage = {k: sum(int(e.get("data", {}).get("usage", {}).get(k, 0) or 0) for e in completes) for k in ("input", "output", "cacheRead", "total")}
    meta = Counter(t.get("toolName", "") for a in artifacts for t in a.get("data", {}).get("toolMetas", []))
    start = parse_ts(trace[0].get("ts")); end = parse_ts(trace[-1].get("ts"))
    return {"available": True, "wake_ups": len(completes), "usage": usage, "tool_meta_count": sum(meta.values()), "tool_meta_names": dict(meta), "wall_seconds": round((end - start).total_seconds(), 3) if start and end else None, "first_timestamp": trace[0].get("ts"), "last_timestamp": trace[-1].get("ts"), "end_statuses": [e.get("data", {}).get("status") for e in trace if e.get("type") == "session.ended"]}


def build_summary(events: list[dict], spans: list[dict], trace: list[dict] | None, source: str, warnings: list[str], path: Path, raw: list[dict] | None) -> dict:
    counter = Counter(e["category"] for e in events if e["kind"] == "tool_call")
    starts = [parse_ts(e["timestamp"]) for e in events if parse_ts(e["timestamp"])]
    meta = trace_metrics(trace)
    if meta.get("available") and meta["tool_meta_count"] > sum(counter.values()):
        warnings.append("Runtime toolMetas lists more calls than the reconstructed message sequence; fine-grained ledger is incomplete.")
    if meta.get("available") and meta["tool_meta_count"] != sum(counter.values()) and source == "raw_session":
        warnings.append("Raw tool-call count differs from runtime toolMetas; retain both counts and review provenance.")
    return {"session_id": path.name.split(".")[0], "source": source, "raw_message_count": sum(x.get("type") == "message" for x in (raw or [])), "event_count": len(events), "tool_call_count": sum(counter.values()), "tool_category_counts": dict(counter), "candidate_behavior_counts": dict(Counter(s["label"] for s in spans)), "tool_names": dict(Counter(e["tool_name"] for e in events if e["kind"] == "tool_call")), "user_message_count": sum(e["role"] == "user" for e in events if e["kind"] == "message"), "raw_message_wall_seconds": round((max(starts)-min(starts)).total_seconds(),3) if len(starts)>1 else None, "runtime": meta, "warnings": list(dict.fromkeys(warnings))}


def _render_report_once(summary: dict, events: list[dict], spans: list[dict], max_excerpt: int) -> str:
    lines = ["# ORCACLAW Session Evidence Report", "", "This report is generated solely from session files. Long events retain their beginning, ending, and source-positioned excerpts around results and cautions. Full redacted text remains in event_ledger.json. Candidate behavior spans are navigation aids, not judge scores.", "", "## Provenance and observability", "", "```json", json.dumps(summary, ensure_ascii=False, indent=2), "```", "", "## Original user requests", ""]
    for e in events:
        if e["role"] == "user" and e["kind"] == "message":
            lines.extend([f"- {e['event_id']} ({e['timestamp']}): {scrub(e['text'][:max_excerpt]).replace(chr(10),' ')}"])
    lines += ["", "## Candidate behavior spans", "", "The complete candidate list is in behavior_spans.csv. The table below indexes decision and failure spans; all tool actions also appear in the ordered ledger.", "", "| Span | Label | Evidence event | Nearby event | Excerpt |", "|:--|:--|:--|:--|:--|"]
    for s in spans:
        if not (s["label"].startswith("candidate_") or s["label"] == "failure_signal"):
            continue
        ex = s["evidence_excerpt"].replace("|", "\\|").replace("\n", " ")[:100]
        lines.append(f"| {s['span_id']} | {s['label']} | {s['start_event']} | {s['end_event']} | {ex} |")
    lines += ["", "## Ordered event ledger (condensed)", "", "Every event ID is retained in order. Source-positioned excerpts preserve late results and caveats; omitted portions can be fetched from event_ledger.json before a score is assigned.", ""]
    for e in events:
        body = e["arguments"] if e["kind"] == "tool_call" else e["text"]
        short = body[:max_excerpt].replace("\n", " ")
        if len(body) > max_excerpt:
            short += " ... [excerpt shortened]"
            if e["kind"] in {"tool_result", "message"}:
                # Preserve compact, source-positioned snippets of quantitative
                # results and caveats that often occur late in long outputs.
                patterns = (
                    r"(?i)\bPt\s+[-+−]?\d+(?:\.\d+)?",
                    r"(?i)\btotal\b.{0,120}\biso\s*=",
                    r"(?i)(?:isotropic|free energy|final energy|dipole|polarizability|barrier|frequency).{0,120}[-+−]?\d+(?:\.\d+)?",
                    r"(?i)caveat|warning|limitation|picture.change|gauge|not fully",
                ) if e["kind"] == "tool_result" else (
                    r"(?i)caveat|warning|limitation|picture.change|gauge|not fully",
                )
                windows = []
                for pattern in patterns:
                    for match in re.finditer(pattern, body):
                        start, end = max(0, match.start() - 100), min(len(body), match.start() + 190)
                        if start < max_excerpt or any(start < prior_end and end > prior_start for prior_start, prior_end in windows):
                            continue
                        windows.append((start, end))
                        break
                    if len(windows) == 4:
                        break
                for start, end in sorted(windows):
                    short += f"\n[additional source excerpt chars {start}:{end}] " + body[start:end].replace("\n", " ")
                tail_start = max(max_excerpt, len(body) - 400)
                if tail_start < len(body) and not any(tail_start < end for _, end in windows):
                    short += f"\n[final source excerpt chars {tail_start}:{len(body)}] " + body[tail_start:].replace("\n", " ")
        lines.extend([f"### {e['event_id']} | {e['timestamp']} | {e['role']} | {e['kind']} | {e['category']} | {e['tool_name']} | status={e['status']}", "", scrub(short), ""])
    return "\n".join(lines) + "\n"


def render_report(summary: dict, events: list[dict], spans: list[dict], max_excerpt: int = 1200, max_report_chars: int = 600000) -> str:
    # Reduce the per-event head when a long session exceeds the whole-report
    # budget. Keep every event ID and the keyword/tail windows at every level.
    caps = list(dict.fromkeys(min(max_excerpt, cap) for cap in (max_excerpt, 900, 600, 400, 240)))
    for cap in caps:
        report = _render_report_once(summary, events, spans, cap)
        if len(report) <= max_report_chars:
            return report
    raise ValueError(f"Evidence report exceeds {max_report_chars} characters even after adaptive condensation; no report was written")


def discover(root: Path) -> list[Path]:
    if root.is_file():
        if root.name.endswith(".trajectory.jsonl"):
            return [root]
        if root.name.endswith(".jsonl"):
            candidate = root.with_name(root.name[:-6] + ".trajectory.jsonl")
            return [candidate if candidate.exists() else root]
        raise ValueError("Provide a .jsonl file or a dataset directory")
    # Dataset roots also contain calculation outputs with thousands of event
    # JSONL files. Only files directly inside a task's session/ are agent traces.
    session_files = [p for p in root.rglob("*.jsonl") if p.parent.name.lower() == "session"]
    traces = sorted(p for p in session_files if p.name.endswith(".trajectory.jsonl"))
    seen = {p.with_name(p.name.replace(".trajectory.jsonl", ".jsonl")) for p in traces}
    return traces + sorted(p for p in session_files if p not in seen and not p.name.endswith(".trajectory.jsonl"))


def output_relative_parent(input_path: Path, dataset_root: Path, output_root: Path) -> Path:
    """Keep the source dataset/run/task/session layout for both file and directory inputs."""
    anchor = next((p for p in input_path.parents if re.search(r"_runs_final$", p.name, re.I)), None)
    if anchor is not None:
        relative = input_path.parent.relative_to(anchor)
        return relative if output_root.name.casefold() == anchor.name.casefold() else Path(anchor.name) / relative
    try:
        return input_path.parent.relative_to(dataset_root)
    except ValueError:
        return Path()


def extract_one(input_path: Path, dataset_root: Path, output_root: Path, max_excerpt: int, max_report_chars: int) -> dict:
    if input_path.name.endswith(".trajectory.jsonl"):
        stem = input_path.name.removesuffix(".trajectory.jsonl")
    else:
        stem = input_path.name.removesuffix(".jsonl")
    raw_path = input_path.with_name(stem + ".jsonl")
    if not raw_path.exists():
        reset_raw = sorted(input_path.parent.glob(stem + ".jsonl.reset.*"))
        if len(reset_raw) == 1:
            raw_path = reset_raw[0]
        elif len(reset_raw) > 1:
            raise ValueError(f"Multiple reset raw-session candidates for {stem}; choose one explicitly")
    trace_path = input_path.with_name(stem + ".trajectory.jsonl")
    pointer_path = input_path.with_name(stem + ".trajectory-path.json")
    raw = read_jsonl(raw_path) if raw_path.exists() else None
    trace = read_jsonl(trace_path) if trace_path.exists() else None
    pointer = json.loads(pointer_path.read_text(encoding="utf-8")) if pointer_path.exists() else None
    messages, source, warnings = canonical_messages(raw, trace)
    if raw and raw_path.name != stem + ".jsonl":
        warnings.append("Canonical raw JSONL was recovered from a same-UUID .jsonl.reset snapshot; original source path is recorded.")
    if pointer and pointer.get("sessionId") != stem:
        warnings.append("Pointer session ID differs from the filename; pointer never used as an automatic read path.")
    events = build_events(messages)
    spans = make_spans(events)
    summary = build_summary(events, spans, trace, source, warnings, input_path, raw)
    summary["pointer_present"] = pointer is not None
    summary["source_files"] = {"raw": str(raw_path) if raw else None, "runtime_trajectory": str(trace_path) if trace else None, "pointer": str(pointer_path) if pointer else None}
    destination = output_root / output_relative_parent(input_path, dataset_root, output_root) / stem
    destination.mkdir(parents=True, exist_ok=True)
    dump_json(destination / "summary.json", summary)
    dump_json(destination / "event_ledger.json", events)
    write_csv(destination / "event_ledger.csv", events, ["event_id", "timestamp", "record_id", "role", "kind", "tool_name", "tool_call_id", "category", "status", "text", "arguments"])
    write_csv(destination / "behavior_spans.csv", spans, ["span_id", "label", "start_event", "end_event", "status", "evidence_excerpt"])
    (destination / "session_report.md").write_text(render_report(summary, events, spans, max_excerpt, max_report_chars), encoding="utf-8-sig")
    return {"session_id": stem, "input": str(input_path), "output": str(destination), "source": source, "event_count": len(events), "tool_call_count": summary["tool_call_count"], "warnings": " | ".join(summary["warnings"])}


def extract(root: Path, output_root: Path, max_excerpt: int = 1200, max_report_chars: int = 600000) -> list[dict]:
    files = discover(root)
    if not files:
        raise FileNotFoundError(f"No session JSONL files found under {root}")
    dataset_root = root if root.is_dir() else root.parent
    output_root.mkdir(parents=True, exist_ok=True)
    manifest = []
    for path in files:
        try:
            manifest.append(extract_one(path, dataset_root, output_root, max_excerpt, max_report_chars))
        except Exception as exc:
            manifest.append({"session_id": path.name.split(".")[0], "input": str(path), "output": "", "source": "ERROR", "event_count": 0, "tool_call_count": 0, "warnings": f"{type(exc).__name__}: {exc}"})
    write_csv(output_root / "extraction_manifest.csv", manifest, ["session_id", "input", "output", "source", "event_count", "tool_call_count", "warnings"])
    return manifest


def items() -> list[dict]:
    content = RUBRIC.read_text(encoding="utf-8")
    data = [{"id": m.group(1), "dimension": m.group(2).strip(), "conditional": m.group(3) == "Yes", "criterion": m.group(4).strip()} for m in ITEM_RE.finditer(content)]
    if len(data) != 20 or {d["id"] for d in data} != {f"AP{i:02d}" for i in range(1, 21)}:
        raise ValueError("Rubric must contain exactly AP01–AP20")
    if any(item["conditional"] for item in data):
        raise ValueError("The fixed-denominator questionnaire cannot contain conditional items")
    return data


SYSTEM_PROMPT = """You are an independent evaluator of one item in a scientific agent's complete task session. Evaluate the observed process, not numerical chemistry correctness. Allow alternative sound workflows and evidence-based plan changes. Tool returns outrank assistant claims; a call, promise, or run ID alone does not prove competence. Audit the entire relevant sequence: find the strongest supporting observation -> decision/action -> later feedback/status chain, then seek material counterevidence. A material issue changes a consequential choice, launches unusable or misidentified work, loses a requested branch, supports an ungrounded conclusion, repeats a known ineffective action, or prevents defensible continuation. A harmless first attempt corrected before downstream reliance need not fail. One favorable example does not excuse another material violation. Award 1 only when the criterion holds across the observable decisive interval; otherwise award 0 with a cited counterexample or an explanation of missing required behavior. Cite at least two actual event IDs when two steps are observable. Explain briefly why apparent counterevidence does or does not defeat the item. If a shortened excerpt hides decisive evidence, do not guess: reply {"item_id":"APxx","needs_evidence":["E00001"],"reason":"what context is needed"}. The caller will provide full events and ask again. Otherwise reply with one JSON object only: {"item_id":"APxx","score":0,"evidence_ids":["E00001"],"reason":"grounded rationale, including relevant counterevidence"}. Score must be integer 0 or 1; no N/A, null, or not-observable result. Never fabricate event IDs. Keep reason under 100 words."""


def parse_response(raw: str, item: dict, valid_ids: set[str]) -> dict:
    string = raw.strip()
    if string.startswith("```"):
        string = re.sub(r"^```(?:json)?\s*|\s*```$", "", string, flags=re.I)
    obj = json.loads(string)
    if obj.get("item_id") != item["id"]:
        raise ValueError("Judge returned a mismatched item ID")
    score = obj.get("score")
    if type(score) is not int or score not in (0, 1):
        raise ValueError("Every judged item requires an integer score of 0 or 1")
    ids = obj.get("evidence_ids", [])
    if not isinstance(ids, list) or any(x not in valid_ids for x in ids):
        raise ValueError("Judge cited unknown evidence IDs")
    if score == 1 and not ids:
        raise ValueError("Positive score requires a cited event ID")
    if not isinstance(obj.get("reason"), str) or not obj["reason"].strip():
        raise ValueError("Judge omitted reason")
    return {"item_id": item["id"], "dimension": item["dimension"], "score": score, "evidence_ids": ids, "reason": scrub(obj["reason"])}


class TokenRateLimiter:
    """Reserve estimated prompt tokens in a shared rolling one-minute window."""

    def __init__(self, budget: int = 800000) -> None:
        self.budget = budget
        self.condition = Condition()
        self.reservations: deque[tuple[float, int]] = deque()
        self.used = 0

    def acquire(self, prompt_chars: int) -> None:
        estimated = int(prompt_chars * 0.34) + 2000
        if estimated > self.budget:
            raise ValueError(f"Estimated prompt size {estimated} tokens exceeds the rate budget {self.budget}")
        with self.condition:
            while True:
                now = time.monotonic()
                while self.reservations and now - self.reservations[0][0] >= 60:
                    _, expired = self.reservations.popleft()
                    self.used -= expired
                if self.used + estimated <= self.budget:
                    self.reservations.append((now, estimated))
                    self.used += estimated
                    self.condition.notify_all()
                    return
                self.condition.wait(timeout=max(0.25, self.reservations[0][0] + 60 - now + 0.25))


def judge_one(client: Any, model: str, report: str, item: dict, ledger_by_id: dict[str, dict], temperature: float, max_attempts: int = 4, rate_limiter: TokenRateLimiter | None = None) -> tuple[dict, dict]:
    ids = set(ledger_by_id)
    base_user = f"Criterion: {item['id']} ({item['dimension']}): {item['criterion']}\n\nFULL SESSION REPORT:\n{report}"
    supplement = ""
    supplied_ids: set[str] = set()
    usage_totals: Counter = Counter()
    for attempt in range(max_attempts):
        try:
            if rate_limiter is not None:
                rate_limiter.acquire(len(base_user + supplement) + len(SYSTEM_PROMPT))
            response = client.chat.completions.create(model=model, temperature=temperature, messages=[{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": base_user + supplement}], timeout=180)
            answer = response.choices[0].message.content
            if response.usage is not None:
                usage_totals.update({k: v for k, v in response.usage.model_dump().items() if isinstance(v, int)})
            candidate = json.loads(re.sub(r"^```(?:json)?\s*|\s*```$", "", answer.strip(), flags=re.I))
            if "needs_evidence" in candidate:
                requested = candidate["needs_evidence"]
                if candidate.get("item_id") != item["id"] or not isinstance(requested, list) or not requested or any(x not in ids for x in requested):
                    raise ValueError("Judge requested invalid evidence IDs")
                fresh = [x for x in requested if x not in supplied_ids]
                if not fresh:
                    raise ValueError("Judge could not decide after receiving the requested full evidence")
                chunks = []
                for event_id in fresh:
                    event = ledger_by_id[event_id]
                    body = event["arguments"] if event["kind"] == "tool_call" else event["text"]
                    chunks.append(f"\n### FULL {event_id} ({event['role']}, {event['kind']}, {event['tool_name']})\n{body}\n")
                if len(supplement) + sum(map(len, chunks)) > 120000:
                    raise ValueError("Requested full evidence exceeds the per-item supplement budget")
                supplement += "\n\nFULL REQUESTED EVENT EVIDENCE:\n" + "".join(chunks)
                supplied_ids.update(fresh)
                continue
            result = parse_response(answer, item, ids)
            return result, dict(usage_totals)
        except (KeyboardInterrupt, SystemExit):
            raise
        except Exception as exc:
            if "insufficient_balance" in str(exc):
                raise RuntimeError("Judge API balance is insufficient; top up the account before resuming") from exc
            if attempt + 1 == max_attempts:
                raise
            time.sleep(65 if type(exc).__name__ == "RateLimitError" else min(2 ** attempt, 8))
    raise RuntimeError("unreachable")


def aggregate(judgments: list[dict], rubric: list[dict], required_repeats: int = 5) -> dict:
    expected = len(rubric) * required_repeats
    repeats = {}
    for repeat in sorted({int(x["repeat"]) for x in judgments}):
        arr = [x for x in judgments if int(x["repeat"]) == repeat]
        dims = {}
        for dim in dict.fromkeys(x["dimension"] for x in rubric):
            subset = [x for x in arr if x["dimension"] == dim]
            observed = [x["score"] for x in subset]
            dims[dim] = {"passed": sum(observed), "denominator": len(observed), "score": sum(observed)/len(observed) if observed else None}
        known = [x["score"] for x in arr]
        repeats[str(repeat)] = {"passed": sum(known), "denominator": len(known), "score": sum(known)/len(known) if known else None, "dimensions": dims, "completed_items": len(arr)}
    scores = [x["score"] for x in repeats.values() if x["score"] is not None]
    agreement = {}
    for item in rubric:
        vals = [x["score"] for x in judgments if x["item_id"] == item["id"]]
        agreement[item["id"]] = {"judgments": len(vals), "observed_binary": sum(x in (0, 1) for x in vals), "all_five_identical": len(vals) == 5 and len(set(vals)) == 1, "scores": vals}
    completed = {(int(x["repeat"]), x["item_id"]) for x in judgments}
    required = {(r, item["id"]) for r in range(1, required_repeats + 1) for item in rubric}
    return {"expected_judgments": expected, "completed_judgments": len(required & completed), "complete": required <= completed, "repeats": repeats, "score_mean": statistics.mean(scores) if scores else None, "score_sample_std": statistics.stdev(scores) if len(scores) > 1 else None, "item_agreement": agreement}


def load_client(env_file: Path) -> tuple[Any, str]:
    try:
        from dotenv import load_dotenv
        from openai import OpenAI
    except ImportError as exc:
        raise RuntimeError("Install the project's requirements.txt before live judging") from exc
    load_dotenv(env_file, override=False)
    key = os.getenv("LLM_API_KEY")
    base = os.getenv("LLM_BASE_URL")
    model = os.getenv("UQE_JUDGE_MODEL")
    if not key or not base or not model or key.startswith("replace-"):
        raise RuntimeError(f"Provide LLM_API_KEY, LLM_BASE_URL and UQE_JUDGE_MODEL via {env_file}")
    return OpenAI(api_key=key, base_url=base), model


def judge_reports(output_root: Path, env_file: Path, repeats: int = 5, temperature: float = 0, dry_run: bool = False, max_report_chars: int = 600000, limit: int | None = None, max_workers: int = 1, token_per_minute_budget: int = 800000) -> list[dict]:
    rubric = items()
    reports = sorted(output_root.rglob("session_report.md"))
    if limit is not None:
        reports = reports[:limit]
    if not reports:
        raise FileNotFoundError("Run extraction first: no session_report.md found")
    if not 1 <= repeats <= 5:
        raise ValueError("repeats must be between 1 and 5")
    if max_workers < 1:
        raise ValueError("max_workers must be positive")
    if token_per_minute_budget < 1:
        raise ValueError("token_per_minute_budget must be positive")
    client, model = (None, "DRY_RUN") if dry_run else load_client(env_file)
    rate_limiter = TokenRateLimiter(token_per_minute_budget) if not dry_run else None
    status = []
    for report_path in reports:
        folder = report_path.parent
        report = report_path.read_text(encoding="utf-8-sig")
        summary_path = folder / "summary.json"
        if not summary_path.exists():
            status.append({"session_id": folder.name, "completed": 0, "expected": len(rubric) * repeats, "status": "SKIPPED: missing extraction summary; complete raw-session evidence is required"})
            continue
        source_summary = json.loads(summary_path.read_text(encoding="utf-8"))
        if source_summary.get("source") != "raw_session" or source_summary.get("raw_message_count", 0) == 0:
            status.append({"session_id": folder.name, "completed": 0, "expected": len(rubric) * repeats, "status": "SKIPPED: raw session is missing"})
            continue
        if len(report) > max_report_chars:
            status.append({"session_id": folder.name, "completed": 0, "expected": len(rubric) * repeats, "status": f"SKIPPED: report {len(report)} chars exceeds {max_report_chars}; re-extract with adaptive condensation or raise the budget"})
            continue
        ledger = json.loads((folder / "event_ledger.json").read_text(encoding="utf-8"))
        ledger_by_id = {x["event_id"]: x for x in ledger}
        save = folder / "judgments.jsonl"
        existing = [json.loads(line) for line in save.read_text(encoding="utf-8").splitlines() if line.strip()] if save.exists() else []
        report_hash = hashlib.sha256(report.encode()).hexdigest()
        rubric_hash = hashlib.sha256(RUBRIC.read_bytes()).hexdigest()
        if existing and not dry_run and any(x.get("report_sha256") != report_hash or x.get("rubric_sha256") != rubric_hash or x.get("model") != model or x.get("temperature") != temperature for x in existing):
            status.append({"session_id": folder.name, "completed": len(existing), "expected": len(rubric) * repeats, "status": "SKIPPED: existing judgments use another report/rubric/model/temperature; move judgments.jsonl aside before a new experiment"})
            continue
        done = {(int(x["repeat"]), x["item_id"]) for x in existing}
        pending = [(r, item) for r in range(1, repeats + 1) for item in rubric if (r, item["id"]) not in done]
        if dry_run:
            status.append({"session_id": folder.name, "completed": len(existing), "expected": len(rubric) * repeats, "status": f"DRY_RUN: {len(pending)} requests; {len(report)} report chars/request; ~{len(report)*len(pending)} total report chars sent (before provider caching)"})
            continue
        def record_result(repeat: int, item: dict, result: dict, usage: dict) -> None:
            row = {"session_id": folder.name, "repeat": repeat, "model": model, "temperature": temperature, "report_sha256": report_hash, "rubric_sha256": rubric_hash, "usage": usage, **result}
            with save.open("a", encoding="utf-8") as handle:
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            existing.append(row)

        errors = []
        fatal_error = None
        if max_workers == 1:
            work = ((repeat, item, None) for repeat, item in pending)
        else:
            pool = ThreadPoolExecutor(max_workers=max_workers)
            futures = {
                pool.submit(judge_one, client, model, report, item, ledger_by_id, temperature, rate_limiter=rate_limiter): (repeat, item)
                for repeat, item in pending
            }
            work = ((futures[future][0], futures[future][1], future) for future in as_completed(futures))
        for repeat, item, future in work:
            try:
                result, usage = future.result() if future is not None else judge_one(client, model, report, item, ledger_by_id, temperature, rate_limiter=rate_limiter)
                record_result(repeat, item, result, usage)
            except Exception as exc:
                errors.append(f"Repeat {repeat} / {item['id']}: {type(exc).__name__}: {scrub(exc)}")
                if "balance is insufficient" in str(exc):
                    fatal_error = exc
                    break
                if max_workers == 1:
                    break
        if max_workers > 1:
            pool.shutdown(cancel_futures=fatal_error is not None)
        if fatal_error is not None:
            (folder / "judge_error.txt").write_text("\n".join(errors) + "\n", encoding="utf-8")
            raise fatal_error
        if errors:
            (folder / "judge_error.txt").write_text("\n".join(errors) + "\n", encoding="utf-8")
        else:
            (folder / "judge_error.txt").unlink(missing_ok=True)
        summary = aggregate(existing, rubric, repeats)
        dump_json(folder / "scores.json", summary)
        status.append({"session_id": folder.name, "completed": summary["completed_judgments"], "expected": len(rubric) * repeats, "status": "COMPLETE" if summary["complete"] else "PARTIAL: see judge_error.txt"})
    if not dry_run:
        write_csv(output_root / "judge_manifest.csv", status, ["session_id", "completed", "expected", "status"])
        export_scores(output_root)
    return status


def export_scores(output_root: Path) -> None:
    rows = []
    session_means = []
    for score_path in sorted(output_root.rglob("scores.json")):
        result = json.loads(score_path.read_text(encoding="utf-8"))
        session_dir = score_path.parent
        rel = session_dir.relative_to(output_root)
        session_id = session_dir.name
        run = next((p for p in rel.parts if re.fullmatch(r"run\d+", p, re.I)), "")
        task = next((p for p in rel.parts if re.fullmatch(r"(?:CQE\d+|SQT\d+|UQE\d+|Q\d+L\d+)", p, re.I)), "")
        if not run or not task:
            source_summary = session_dir / "summary.json"
            if source_summary.exists():
                source_files = json.loads(source_summary.read_text(encoding="utf-8")).get("source_files", {})
                source_path = source_files.get("raw") or source_files.get("runtime_trajectory") or ""
                parts = Path(source_path).parts
                run = run or next((p for p in parts if re.fullmatch(r"run\d+", p, re.I)), "")
                task = task or next((p for p in parts if re.fullmatch(r"(?:CQE\d+|SQT\d+|UQE\d+|Q\d+L\d+)", p, re.I)), "")
        for repeat, entry in result["repeats"].items():
            rows.append({"run": run, "task": task, "session_id": session_id, "repeat": repeat, "dimension": "OVERALL", "passed": entry["passed"], "denominator": entry["denominator"], "score": entry["score"], "complete_session": result["complete"]})
            for dim, d in entry["dimensions"].items():
                rows.append({"run": run, "task": task, "session_id": session_id, "repeat": repeat, "dimension": dim, "passed": d["passed"], "denominator": d["denominator"], "score": d["score"], "complete_session": result["complete"]})
        for dim in ["OVERALL"] + list(dict.fromkeys(item["dimension"] for item in items())):
            scores = [entry["score"] if dim == "OVERALL" else entry["dimensions"].get(dim, {}).get("score") for entry in result["repeats"].values()]
            good = [s for s in scores if s is not None]
            session_means.append({"run": run, "task": task, "session_id": session_id, "dimension": dim, "mean_of_repeats": statistics.mean(good) if good else "", "scored_repeats": len(good), "complete_session": result["complete"]})
    if rows:
        write_csv(output_root / "scores_by_session_repeat_dimension.csv", rows, ["run", "task", "session_id", "repeat", "dimension", "passed", "denominator", "score", "complete_session"])
        write_csv(output_root / "scores_by_session_mean.csv", session_means, ["run", "task", "session_id", "dimension", "mean_of_repeats", "scored_repeats", "complete_session"])
        for grouping in ("task", "dataset"):
            group_rows = []
            keys = sorted({(r["task"] if grouping == "task" else "ALL", r["dimension"]) for r in session_means})
            for task_name, dim in keys:
                selected = [r for r in session_means if r["dimension"] == dim and (grouping == "dataset" or r["task"] == task_name)]
                good = [float(r["mean_of_repeats"]) for r in selected if r["mean_of_repeats"] != "" and r["complete_session"]]
                group_rows.append({"group": task_name, "dimension": dim, "complete_sessions": len(good), "all_sessions": len(selected), "mean_session_score": statistics.mean(good) if good else "", "sample_std_across_sessions": statistics.stdev(good) if len(good) > 1 else ""})
            write_csv(output_root / ("scores_by_task.csv" if grouping == "task" else "scores_dataset.csv"), group_rows, ["group", "dimension", "complete_sessions", "all_sessions", "mean_session_score", "sample_std_across_sessions"])


def rebuild_result_summaries(output_root: Path, expected_sessions: int = 75, repeats: int = 5) -> dict:
    """Rebuild root tables from already judged sessions without calling the LLM."""
    rubric = items()
    reports = sorted(output_root.rglob("session_report.md"))
    if len(reports) != expected_sessions:
        raise ValueError(f"Expected {expected_sessions} session reports; found {len(reports)}")
    required = {(repeat, item["id"]) for repeat in range(1, repeats + 1) for item in rubric}
    rubric_hash = hashlib.sha256(RUBRIC.read_bytes()).hexdigest()
    extraction_rows: list[dict] = []
    judge_rows: list[dict] = []
    item_scores: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    run_tasks: set[tuple[str, str]] = set()
    models: set[str] = set()
    temperatures: set[float] = set()

    for report_path in reports:
        folder = report_path.parent
        rel = folder.relative_to(output_root)
        run = next((part for part in rel.parts if re.fullmatch(r"run\d+", part, re.I)), None)
        task = next((part for part in rel.parts if re.fullmatch(r"(?:CQE\d+|SQT\d+|UQE\d+|Q\d+L\d+)", part, re.I)), None)
        if run is None or task is None or (run, task) in run_tasks:
            raise ValueError(f"Missing or duplicated run/task identity: {rel}")
        run_tasks.add((run, task))
        summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
        if summary.get("source") != "raw_session" or summary.get("raw_message_count", 0) == 0:
            raise ValueError(f"Raw session evidence is incomplete: {rel}")
        judgments = read_jsonl(folder / "judgments.jsonl")
        keys = {(int(row["repeat"]), row["item_id"]) for row in judgments}
        if len(judgments) != len(required) or keys != required:
            raise ValueError(f"Incomplete or duplicated judgments: {rel}")
        report_hash = hashlib.sha256(report_path.read_text(encoding="utf-8-sig").encode()).hexdigest()
        for row in judgments:
            if (row.get("session_id") != folder.name or row.get("rubric_sha256") != rubric_hash
                    or row.get("report_sha256") != report_hash or type(row.get("score")) is not int
                    or row["score"] not in (0, 1)):
                raise ValueError(f"Judgment provenance or score mismatch: {rel}")
            models.add(row["model"])
            temperatures.add(row["temperature"])
            item_scores[row["item_id"]][folder.name].append(row["score"])
        saved_score = json.loads((folder / "scores.json").read_text(encoding="utf-8"))
        recalculated = aggregate(judgments, rubric, repeats)
        if (not saved_score.get("complete") or not recalculated["complete"]
                or saved_score.get("completed_judgments") != len(required)
                or abs(saved_score["score_mean"] - recalculated["score_mean"]) > 1e-12
                or saved_score.get("repeats") != recalculated["repeats"]):
            raise ValueError(f"Saved score does not match judgments: {rel}")
        source_files = summary.get("source_files", {})
        extraction_rows.append({
            "session_id": folder.name,
            "input": source_files.get("runtime_trajectory") or source_files.get("raw") or "",
            "output": str(folder),
            "source": summary["source"],
            "event_count": summary["event_count"],
            "tool_call_count": summary["tool_call_count"],
            "warnings": " | ".join(summary.get("warnings", [])),
        })
        judge_rows.append({"session_id": folder.name, "completed": len(required), "expected": len(required), "status": "COMPLETE"})

    if len(models) != 1 or len(temperatures) != 1:
        raise ValueError(f"Mixed judge settings: models={models}, temperatures={temperatures}")
    item_rows = []
    for item in rubric:
        by_session = item_scores[item["id"]]
        if len(by_session) != expected_sessions or any(len(scores) != repeats for scores in by_session.values()):
            raise ValueError(f"Incomplete item-level repeats: {item['id']}")
        positive = sum(sum(scores) for scores in by_session.values())
        same = sum(len(set(scores)) == 1 for scores in by_session.values())
        item_rows.append({
            "item_id": item["id"], "positive_judgments": positive,
            "judgments": expected_sessions * repeats,
            "positive_rate": positive / (expected_sessions * repeats),
            "all_five_same_sessions": same, "sessions": expected_sessions,
            "agreement_rate": same / expected_sessions,
        })

    write_csv(output_root / "extraction_manifest.csv", extraction_rows,
              ["session_id", "input", "output", "source", "event_count", "tool_call_count", "warnings"])
    write_csv(output_root / "judge_manifest.csv", judge_rows,
              ["session_id", "completed", "expected", "status"])
    write_csv(output_root / "item_positive_rate_and_repeat_agreement.csv", item_rows,
              ["item_id", "positive_judgments", "judgments", "positive_rate", "all_five_same_sessions", "sessions", "agreement_rate"])
    export_scores(output_root)
    (output_root / "rubric_used.md").write_bytes(RUBRIC.read_bytes())
    return {"sessions": len(reports), "run_tasks": len(run_tasks), "judgments": len(reports) * len(required),
            "model": next(iter(models)), "temperature": next(iter(temperatures)),
            "positive_judgments": sum(row["positive_judgments"] for row in item_rows)}


def main() -> None:
    global RUBRIC
    parser = argparse.ArgumentParser(description="Offline ORCACLAW session process evaluation")
    parser.add_argument("--dataset", type=Path, required=True, help="Dataset root containing run*/Q*/session/*, or one session JSONL")
    parser.add_argument("--output", type=Path, default=ROOT / "outputs_v3")
    parser.add_argument("--env", type=Path, default=ROOT / ".env")
    parser.add_argument("--rubric", type=Path, default=RUBRIC, help="20-item questionnaire Markdown file (default: v3)")
    parser.add_argument("--mode", choices=("extract", "judge", "both"), default="extract")
    parser.add_argument("--dry-run", action="store_true", help="Produce extraction and judge request plan without API calls")
    parser.add_argument("--limit", type=int, help="Process only the first N sessions (for local inspection)")
    parser.add_argument("--repeats", type=int, default=5, help="Judge repetitions per item, 1 to 5 (default: 5)")
    parser.add_argument("--workers", type=int, default=1, help="Concurrent judge requests (default: 1)")
    parser.add_argument("--token-per-minute-budget", type=int, default=800000, help="Estimated prompt-token reservation budget per rolling minute (default: 800000)")
    parser.add_argument("--excerpt-chars", type=int, default=1200)
    parser.add_argument("--max-report-chars", type=int, default=600000)
    args = parser.parse_args()
    RUBRIC = args.rubric.resolve()
    if args.mode in ("extract", "both"):
        records = extract(args.dataset, args.output, args.excerpt_chars, args.max_report_chars)
        print(json.dumps({"extracted": len(records), "errors": sum(x["source"] == "ERROR" for x in records), "manifest": str(args.output / "extraction_manifest.csv")}, ensure_ascii=False))
    if args.mode in ("judge", "both"):
        result = judge_reports(args.output, args.env, repeats=args.repeats, dry_run=args.dry_run, max_report_chars=args.max_report_chars, limit=args.limit, max_workers=args.workers, token_per_minute_budget=args.token_per_minute_budget)
        print(json.dumps({"judge_sessions": len(result), "statuses": result}, ensure_ascii=False))


if __name__ == "__main__":
    main()
