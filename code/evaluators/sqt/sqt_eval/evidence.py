from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


TEXT_SUFFIXES = {
    ".inp", ".out", ".txt", ".md", ".csv", ".json", ".jsonl",
    ".xyz", ".property", ".hess", ".dat", ".stk",
}
KEYWORDS = {
    "SQT01": r"AILFT|ligand.field|Racah|10Dq|natural occupation|NEVPT2|MULT|ROOT",
    "SQT02": r"nucleus|finite|point nucleus|electron density|contact density|EFG|VZZ|quadrupole|ZORA|X2C",
    "SQT03": r"K-edge|L2|L3|ROCIS|core|oscillator|intensit|excitation|CVS|XAS",
    "SQT04": r"G-MATRIX|g-tensor|principal|SOC|spin.orbit|S\*\*2|multiplet|CASSCF|QDPT",
    "SQT05": r"optimization|vibrational frequencies|Gibbs|enthalpy|zero point|singlet|triplet|NEVPT2|T1 diagnostic",
    "SQT06": r"vibrational|normal mode|HESS|ZFS|g-tensor|Kramers|magnetization|susceptibility|QDPT|CASSCF",
    "SQT07": r"FOD|UNO|natural occupation|CASSCF|NEVPT2|local spin|spin density|CAS\(|active space",
}


@dataclass(frozen=True)
class EvidenceBundle:
    task_id: str
    run_id: str
    source_root: str
    digest: str
    text: str
    file_count: int
    evidence_mode: str
    extra_digest: str
    extra_schema_version: str
    schema_version: str = "sqt-evidence-v3"


def read_text(path: Path, max_bytes: int = 8_000_000) -> str:
    try:
        raw = path.read_bytes()
    except OSError:
        return ""
    if len(raw) > max_bytes:
        half = max_bytes // 2
        raw = raw[:half] + b"\n...SOURCE_TRUNCATED...\n" + raw[-half:]
    return raw.decode("utf-8", errors="ignore")


def clip(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    half = max(1, (limit - 40) // 2)
    return text[:half] + "\n...CONTENT_TRUNCATED...\n" + text[-half:]


def keyword_context(text: str, pattern: str, limit: int = 5000, radius: int = 2) -> str:
    lines = text.splitlines()
    rx = re.compile(pattern, re.I)
    indexes: set[int] = set()
    for index, line in enumerate(lines):
        if index < 145 and len(lines) > 145:
            continue
        if rx.search(line):
            indexes.update(range(max(0, index - radius), min(len(lines), index + radius + 1)))
    indexes.update(range(max(0, len(lines) - 30), len(lines)))
    output: list[str] = []
    previous = -2
    used = 0
    for index in sorted(indexes):
        if index > previous + 1:
            output.append("...")
        row = f"L{index + 1}: {lines[index]}"
        output.append(row)
        used += len(row) + 1
        previous = index
        if used >= limit:
            break
    return "\n".join(output)[:limit]


def jsonl_excerpt(text: str, pattern: str, limit: int = 3500) -> str:
    messages: list[tuple[str, str]] = []
    for line in text.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        message = event.get("message", {})
        if isinstance(message, dict):
            role = str(message.get("role", ""))
            content = message.get("content", "")
            if isinstance(content, list):
                content = json.dumps(content, ensure_ascii=False)
            if isinstance(content, str) and role in {"user", "assistant"}:
                messages.append((role, content))
        if event.get("type") == "model.completed":
            data = event.get("data", {}) if isinstance(event.get("data"), dict) else {}
            texts = data.get("assistantTexts", [])
            if isinstance(texts, str):
                texts = [texts]
            if isinstance(texts, list):
                messages.extend(("assistant", str(value)) for value in texts if str(value).strip())

    rx = re.compile(pattern, re.I)
    assistants = [row for row in messages if row[0] == "assistant"]
    ranked = sorted(
        assistants,
        key=lambda row: (
            sum(1 for line in row[1].splitlines() if rx.search(line)),
            int(bool(re.search(r"(?im)^#|final results?|summary|结论|结果", row[1]))),
            len(row[1]),
        ),
        reverse=True,
    )
    selected = ranked[:2]
    users = [row for row in messages if row[0] == "user"]
    if users:
        selected.insert(0, users[0])
    return "\n\n".join(f"[{role}]\n{clip(content, 1400)}" for role, content in selected)[:limit]


def sanitize(text: str) -> str:
    replacements = (
        (r"(?i)openclaw[_ -]*orca", "agent_run"),
        (r"(?i)openclaw", "agent"),
        (r"(?i)deepseek[-_/a-z0-9.]*", "[model-redacted]"),
        (r"(?i)https?://api\.[^\s\"']+", "[api-endpoint-redacted]"),
    )
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text)
    return text


def _raw_supplement(task_id: str, root: Path, files: list[Path], limit: int) -> str:
    inventory = ["file | size"] + [
        f"{path.relative_to(root).as_posix()} | {path.stat().st_size}"
        for path in files
        if path.suffix.lower() in TEXT_SUFFIXES
    ][:180]
    inputs: list[str] = []
    outputs: list[str] = []
    trajectories: list[str] = []
    reports: list[str] = []
    seen_outputs: set[str] = set()
    pattern = KEYWORDS[task_id]
    for path in files:
        suffix = path.suffix.lower()
        if suffix not in TEXT_SUFFIXES:
            continue
        relative = path.relative_to(root).as_posix()
        low = relative.lower()
        if suffix == ".inp" and len(inputs) < 20:
            inputs.append(f"### FILE: {relative}\n```text\n{clip(read_text(path), 1100)}\n```")
        elif suffix in {".out", ".property"} or low.endswith(".property.txt"):
            text = read_text(path)
            digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
            if digest in seen_outputs:
                continue
            seen_outputs.add(digest)
            context = keyword_context(text, pattern, 1200)
            if context.strip() and len(outputs) < 12:
                outputs.append(f"### FILE: {relative}\n```text\n{context}\n```")
        elif suffix == ".jsonl" and ("trajectory" in low or "/session/" in "/" + low):
            excerpt = jsonl_excerpt(read_text(path), pattern, 2400)
            if excerpt and len(trajectories) < 3:
                trajectories.append(f"### FILE: {relative}\n```text\n{excerpt}\n```")
        elif any(key in low for key in ("report", "result", "summary", "table", "analysis")) and len(reports) < 10:
            reports.append(f"### FILE: {relative}\n```text\n{clip(read_text(path), 1200)}\n```")

    sections = (
        "## Raw file inventory\n" + "\n".join(inventory)[:2200],
        "## Raw ORCA inputs\n" + "\n\n".join(inputs)[:2400],
        "## Raw ORCA result contexts\n" + "\n\n".join(outputs)[:3500],
        "## Raw agent report/trajectory contexts\n" + "\n\n".join(trajectories + reports)[:3000],
    )
    return clip("\n\n".join(sections), limit)


def build_evidence(
    task_id: str,
    root: Path,
    extra_dir: Path,
    run_id: str = "1",
    char_limit: int = 16000,
) -> EvidenceBundle:
    index_path = extra_dir / "evidence_index.md"
    meta_path = extra_dir / "extraction_meta.json"
    if not index_path.is_file() or not meta_path.is_file():
        raise FileNotFoundError(f"Missing extrac_SQT evidence_index.md or extraction_meta.json: {extra_dir}")
    extra_bytes = index_path.read_bytes()
    extra_text = extra_bytes.decode("utf-8", errors="ignore")
    extra_digest = hashlib.sha256(extra_bytes).hexdigest()
    meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    if str(meta.get("task_id")) != task_id or str(meta.get("run_id")) != str(run_id):
        raise ValueError(f"extrac_SQT metadata mismatch for {task_id}/run{run_id}: {meta_path}")
    if extra_digest != meta.get("evidence_index_sha256"):
        raise ValueError(f"extrac_SQT evidence digest mismatch: {index_path}")

    files = sorted(path for path in root.rglob("*") if path.is_file())
    extra_budget = min(len(extra_text), max(9000, char_limit - 4500))
    prefix = (
        "# Deterministic extrac_SQT evidence\n"
        "The following index contains mechanically retrieved, source-located excerpts. "
        "A keyword hit is not itself a PASS; apply the rubric to the cited evidence.\n\n"
    )
    extra_section = clip(extra_text, extra_budget)
    remaining = max(1200, char_limit - len(prefix) - len(extra_section) - 80)
    raw_section = _raw_supplement(task_id, root, files, remaining)
    body = sanitize(prefix + extra_section + "\n\n# Supplemental raw-artifact context\n" + raw_section)
    body = body[:char_limit]
    return EvidenceBundle(
        task_id=task_id,
        run_id=str(run_id),
        source_root=str(root),
        digest=hashlib.sha256(body.encode("utf-8")).hexdigest(),
        text=body,
        file_count=len(files),
        evidence_mode="with_extrac_sqt",
        extra_digest=extra_digest,
        extra_schema_version=str(meta.get("schema_version", "unknown")),
    )


def write_bundle(path: Path, bundle: EvidenceBundle) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\n{json.dumps(asdict(bundle), ensure_ascii=False)}\n---\n\n{bundle.text}",
        encoding="utf-8",
    )
