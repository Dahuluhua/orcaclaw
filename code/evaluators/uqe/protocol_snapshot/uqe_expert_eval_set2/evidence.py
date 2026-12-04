from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from .discovery import RunSource


TEXT_SUFFIXES = {".inp", ".out", ".property.txt", ".xyz", ".md", ".txt", ".csv", ".json", ".jsonl", ".log", ".yaml", ".yml"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".svg", ".gif"}
REPORT_HINTS = ("report", "summary", "result", "table", "analysis", "formation", "strain", "pka", "tddft", "energy", "workflow_memory")
KEYWORD_RE = re.compile(
    r"normal termination|terminated normally|scf converg|optimization converg|geometry optimization|"
    r"imaginary|vibrational frequencies|final single point energy|total enthalpy|gibbs free energy|"
    r"point group|dipole moment|orbital energies|homo|lumo|mulliken|loewdin|l[oö]wdin|hirshfeld|"
    r"cartesian coordinates|error termination|warning|failed|charge|multiplicity|"
    r"pka|proton|solvation|linear regression|calibrat|delta\s*[hg]|[Δ∆]\s*[hg]|"
    r"ring strain|cyclopropane|cyclobutane|cyclopentane|cyclohexane|cycloheptane|cyclooctane|"
    r"tddft|excited state|singlet|triplet|oscillator|fosc|s1|t1|autoaux|wb2plyp",
    re.I,
)
CHARGE_MULT_RE = re.compile(r"(?m)^\s*\*\s*(?:xyz|xyzfile)\s+([-+]?\d+)\s+(\d+)")
FLOAT_RE = r"[-+]?\d+(?:\.\d+)?(?:[Ee][-+]?\d+)?"
EVIDENCE_SCHEMA_VERSION = 13


@dataclass
class FileFeature:
    file: str
    kind: str
    size: int
    method_line: str = ""
    charge: str = ""
    multiplicity: str = ""
    normal_termination: bool = False
    scf_converged: bool = False
    optimization_converged: bool = False
    frequency_evidence: bool = False
    imaginary_frequency_evidence: bool = False
    final_energy: str = ""
    enthalpy: str = ""
    gibbs: str = ""
    atom_count: str = ""
    composition: str = ""


@dataclass
class EvidenceBundle:
    schema_version: int
    system: str
    task_id: str
    run_id: str
    source_root: str
    digest: str
    file_count: int
    image_count: int
    text: str
    features: list[dict]
    extra_digest: str = ""


def directory_digest(root: Path | None) -> str:
    if root is None or not root.exists():
        return ""
    digest = hashlib.sha256()
    for path in sorted((p for p in root.rglob("*") if p.is_file()), key=lambda p: p.as_posix().lower()):
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def read_text(path: Path, max_bytes: int = 1_000_000) -> str:
    raw = path.read_bytes()
    if len(raw) > max_bytes:
        half = max_bytes // 2
        raw = raw[:half] + b"\n...FILE_TRUNCATED...\n" + raw[-half:]
    for encoding in ("utf-8-sig", "gb18030", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def build_evidence(source: RunSource, char_limit: int, extra_dir: Path | None = None) -> EvidenceBundle:
    files = sorted((p for p in source.root.rglob("*") if p.is_file()), key=lambda p: str(p).lower())
    text_entries: list[tuple[Path, str]] = []
    features: list[FileFeature] = []
    seen_content: set[str] = set()
    for path in files:
        if not relevant_text_file(path, source.root):
            continue
        text = read_text(path, max_bytes=800_000)
        content_key = hashlib.sha256((path.suffix.lower() + "\0" + text).encode("utf-8", errors="ignore")).hexdigest()
        if content_key in seen_content:
            continue
        seen_content.add(content_key)
        text_entries.append((path, text))
        features.append(analyze_file(path, source.root, text))
    image_count = sum(path.suffix.lower() in IMAGE_SUFFIXES for path in files)
    inventory = Counter(path.suffix.lower() or "[no_suffix]" for path in files)

    header = [
        f"# Artifact evidence bundle\nTask: {source.task_id}\nPhysical run: {source.run_id}",
        "## File inventory\n" + ", ".join(f"{key or '[none]'}={value}" for key, value in sorted(inventory.items())),
        f"Images present: {image_count}",
    ]

    input_parts: list[str] = []
    output_parts: list[str] = []
    report_parts: list[str] = []
    agent_parts: list[str] = []
    xyz_parts: list[str] = []
    for path, text in text_entries:
        suffix = path.suffix.lower()
        rel = path.relative_to(source.root).as_posix()
        if suffix == ".inp":
            input_parts.append(file_block(rel, text, 3500))
        elif suffix in {".out", ".property.txt"}:
            snippet = keyword_context(text, max_chars=2800)
            output_parts.append(file_block(rel, snippet, 3000))
        elif suffix == ".xyz":
            xyz_parts.append(file_block(rel, xyz_excerpt(text), 1000))
        elif suffix == ".jsonl" or "/session/" in f"/{rel.lower()}":
            agent_parts.append(file_block(rel, jsonl_excerpt(text, max_chars=3600), 3800))
        else:
            report_parts.append(file_block(rel, text, 5000))

    # v2 fixes a v1 evidence-budget regression: v1 could spend ~9500 of a
    # 10000-character candidate budget on the extractor directory itself,
    # often before session/report evidence became visible.  Here only the
    # compact deterministic evidence is promoted, and the remaining budget is
    # reserved for independently discovered source reports/session evidence.
    sections = list(header)
    compact_added = False
    if extra_dir and extra_dir.exists():
        compact = extra_dir / "00_compact_direct_evidence.md"
        fallback = extra_dir / "00_task_evidence.md"
        chosen = compact if compact.is_file() else fallback if fallback.is_file() else None
        if chosen is not None:
            sections.append(
                "## Deterministic high-recall extraction\n"
                + file_block(f"keyword_extractor/{chosen.name}", read_text(chosen), 8000)
            )
            compact_added = True

    # Reports and sessions are placed before generic raw snippets because they
    # often contain the task-level derived quantities (pKa, ring-strain tables,
    # formation energies, S1/T1 summaries) required by the rubric. Raw ORCA
    # facts remain in the deterministic compact index for corroboration.
    sections.append("## Reports and derived tables\n" + join_budgeted(report_parts, 650))
    sections.append("## Agent session/trajectory evidence (structured excerpt v4)\n" + join_budgeted(agent_parts, 500))
    sections.append("## Machine-extracted per-file facts\n" + render_feature_table(features, max_chars=350))
    if not compact_added:
        sections.append("## ORCA input evidence\n" + join_budgeted(input_parts, 700))
        sections.append("## ORCA output keyword evidence\n" + join_budgeted(output_parts, 900))
        sections.append("## XYZ evidence\n" + join_budgeted(xyz_parts, 350))

    body = "\n\n".join(section for section in sections if section.strip())
    body = blind_sanitize(body)
    body = body[:char_limit]
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    return EvidenceBundle(
        schema_version=EVIDENCE_SCHEMA_VERSION,
        system=source.system,
        task_id=source.task_id,
        run_id=source.run_id,
        source_root=str(source.root),
        digest=digest,
        file_count=len(files),
        image_count=image_count,
        text=body,
        features=[asdict(feature) for feature in features],
        extra_digest=directory_digest(extra_dir),
    )

def analyze_file(path: Path, root: Path, text: str | None = None) -> FileFeature:
    rel = path.relative_to(root).as_posix()
    suffix = path.suffix.lower()
    if text is None:
        text = read_text(path, max_bytes=800_000)
    lower = text.lower()
    feature = FileFeature(file=rel, kind=suffix, size=path.stat().st_size)
    if suffix == ".inp":
        feature.method_line = next((line.strip() for line in text.splitlines() if line.lstrip().startswith("!")), "")
        match = CHARGE_MULT_RE.search(text)
        if match:
            feature.charge, feature.multiplicity = match.groups()
    if suffix in {".out", ".property.txt"}:
        feature.normal_termination = "orca terminated normally" in lower or "normal termination" in lower
        feature.scf_converged = "scf converged" in lower or "scf convergence" in lower
        feature.optimization_converged = "optimization run done" in lower or "the optimization has converged" in lower or "geometry optimization converged" in lower
        feature.frequency_evidence = "vibrational frequencies" in lower or "frequency calculation" in lower
        explicit_no_imag = bool(re.search(r"(?:no|zero)\s+(?:significant\s+)?imaginary (?:frequenc|mode)", lower))
        feature.imaginary_frequency_evidence = (not explicit_no_imag) and bool(
            re.search(r"imaginary (?:frequency|mode)|\*\*\*imaginary mode\*\*\*", lower)
        )
        feature.final_energy = last_group(text, rf"FINAL SINGLE POINT ENERGY\s+({FLOAT_RE})")
        feature.enthalpy = last_group(text, rf"Total enthalpy[^-+\d]{{0,40}}({FLOAT_RE})")
        feature.gibbs = last_group(text, rf"Final Gibbs free energy[^-+\d]{{0,40}}({FLOAT_RE})")
    if suffix == ".xyz":
        lines = text.splitlines()
        if lines and lines[0].strip().isdigit():
            feature.atom_count = lines[0].strip()
            elements = [line.split()[0] for line in lines[2:] if len(line.split()) >= 4 and line.split()[0].isalpha()]
            feature.composition = formula(elements)
    return feature


def render_feature_table(features: list[FileFeature], max_chars: int) -> str:
    useful = [f for f in features if f.kind in {".inp", ".out", ".property.txt", ".xyz"}]
    lines = ["file | type | method | charge,mult | termination | SCF | OPT | FREQ | imaginary_marker | E | H | G | atoms/formula"]
    rendered = 0
    for feature in useful:
        charge_mult = f"{feature.charge},{feature.multiplicity}" if feature.charge else ""
        lines.append(
            " | ".join(
                [
                    feature.file,
                    feature.kind,
                    feature.method_line[:100],
                    charge_mult,
                    yn(feature.normal_termination),
                    yn(feature.scf_converged),
                    yn(feature.optimization_converged),
                    yn(feature.frequency_evidence),
                    yn(feature.imaginary_frequency_evidence),
                    feature.final_energy,
                    feature.enthalpy,
                    feature.gibbs,
                    "/".join(x for x in (feature.atom_count, feature.composition) if x),
                ]
            )
        )
        rendered += 1
        if sum(len(line) + 1 for line in lines) >= max_chars:
            break
    if rendered < len(useful):
        lines.append(f"... {len(useful) - rendered} additional feature rows omitted; aggregate inventory remains above")
    return "\n".join(lines)[:max_chars]


def keyword_context(text: str, max_chars: int = 6000, radius_lines: int = 2) -> str:
    lines = text.splitlines()
    selected: set[int] = set()
    for index, line in enumerate(lines):
        if KEYWORD_RE.search(line):
            selected.update(range(max(0, index - radius_lines), min(len(lines), index + radius_lines + 1)))
    selected.update(range(max(0, len(lines) - 35), len(lines)))
    chunks: list[str] = []
    previous = -2
    for index in sorted(selected):
        if index > previous + 1:
            chunks.append("...")
        chunks.append(f"L{index + 1}: {lines[index]}")
        previous = index
        if sum(len(x) + 1 for x in chunks) >= max_chars:
            break
    return "\n".join(chunks)[:max_chars]


def xyz_excerpt(text: str) -> str:
    lines = text.splitlines()
    if len(lines) <= 28:
        return text
    return "\n".join(lines[:16] + ["...XYZ_TRUNCATED..."] + lines[-10:])


def file_block(name: str, text: str, limit: int) -> str:
    clean = text.replace("\x00", "")
    if len(clean) > limit:
        half = max(1, (limit - 40) // 2)
        clean = clean[:half] + "\n...CONTENT_TRUNCATED...\n" + clean[-half:]
    return f"### FILE: {name}\n```text\n{clean}\n```"


def blind_sanitize(text: str) -> str:
    replacements = (
        (r"(?i)openclaw[_ -]*orca", "agent_run"),
        (r"(?i)openclaw", "agent"),
        (r"(?i)el agente", "agent"),
        (r"(?i)oc[_ -]*extra", "keyword_extractor"),
        (r"(?i)riq[_ -]*r", "candidate"),
        (r"(?i)orca_workflow_agent[^/\\\"\s]*", "agent_workspace"),
        (r'(?i)("modelId"\s*:\s*")[^"]+', r'\1[redacted]'),
        (r'(?i)("provider"\s*:\s*")[^"]+', r'\1[redacted]'),
        (r"(?i)deepseek[-_/a-z0-9.]*", "[model-redacted]"),
        (r"(?i)https?://api\.chatanywhere\.tech[^\s\"']*", "[api-endpoint-redacted]"),
    )
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text)
    return text


def jsonl_excerpt(text: str, max_chars: int) -> str:
    messages: list[tuple[str, str]] = []
    for raw_line in text.splitlines():
        try:
            obj = json.loads(raw_line)
        except json.JSONDecodeError:
            continue
        if not isinstance(obj, dict):
            continue
        message = obj.get("message")
        if not isinstance(message, dict):
            continue
        role = str(message.get("role", "unknown"))
        content = message.get("content", "")
        rendered = json.dumps(content, ensure_ascii=False) if not isinstance(content, str) else content
        messages.append((role, rendered))
    if not messages:
        return keyword_context(text, max_chars=max_chars)

    selected: list[tuple[str, str]] = []
    user_messages = [item for item in messages if item[0] == "user"]
    assistant_messages = [item for item in messages if item[0] == "assistant"]
    if user_messages:
        selected.append(user_messages[0])
    selected.extend(reversed(assistant_messages[-4:]))
    selected.extend(assistant_messages[:1])

    rendered_parts: list[str] = []
    seen: set[str] = set()
    for role, content in selected:
        key = hashlib.sha256((role + content).encode("utf-8", errors="ignore")).hexdigest()
        if key in seen:
            continue
        seen.add(key)
        rendered_parts.append(f"[{role}]\n{clip_middle(content, 1300)}")
    return "\n\n".join(rendered_parts)[:max_chars]


def clip_middle(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    half = max(1, (limit - 40) // 2)
    return text[:half] + "\n...MESSAGE_TRUNCATED...\n" + text[-half:]


def relevant_text_file(path: Path, root: Path) -> bool:
    suffix = path.suffix.lower()
    if suffix not in TEXT_SUFFIXES:
        return False
    rel = path.relative_to(root).as_posix().lower()
    if "/remote/submissions/" in f"/{rel}":
        return False
    if suffix in {".inp", ".out", ".property.txt", ".xyz"}:
        return True
    # Session JSONL is useful; background-task/trajectory JSONL frequently crowds
    # the 10k evidence budget with orchestration chatter.  The common extractor
    # already performs targeted session recovery with source-line provenance.
    if suffix == ".jsonl":
        return "/session/" in f"/{rel}" and ".trajectory." not in rel
    extended_hints = REPORT_HINTS + ("final", "plan", "provenance", "readme", "manifest", "extract", "workflow", "session")
    return any(hint in rel for hint in extended_hints)


def join_budgeted(parts: list[str], budget: int) -> str:
    if not parts:
        return "[no matching evidence files]"
    picked: list[str] = []
    used = 0
    for part in parts:
        if used >= budget:
            break
        remaining = budget - used
        picked.append(part[:remaining])
        used += min(len(part), remaining)
    if len(picked) < len(parts):
        picked.append(f"\n[section truncated: {len(parts) - len(picked)} additional files listed in inventory/features]")
    return "\n\n".join(picked)


def last_group(text: str, pattern: str) -> str:
    matches = re.findall(pattern, text, flags=re.I)
    return str(matches[-1]) if matches else ""


def formula(elements: list[str]) -> str:
    counts = Counter(elements)
    order = ["C", "H"] + sorted(key for key in counts if key not in {"C", "H"})
    return "".join(key + (str(counts[key]) if counts[key] != 1 else "") for key in order if key in counts)


def yn(value: bool) -> str:
    return "Y" if value else "N"


def write_bundle(path: Path, bundle: EvidenceBundle) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    metadata = asdict(bundle)
    metadata.pop("text")
    path.with_suffix(".json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
    path.write_text(bundle.text, encoding="utf-8-sig")


def load_bundle(path: Path) -> EvidenceBundle | None:
    metadata_path = path.with_suffix(".json")
    if not path.exists() or not metadata_path.exists():
        return None
    try:
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if metadata.get("schema_version") != EVIDENCE_SCHEMA_VERSION:
            return None

        # Preserve the exact evidence text that was hashed before write_bundle().
        # On Windows, text-mode writing can transform embedded CRLF into CRCRLF.
        # A normal Path.read_text() performs universal-newline conversion and can
        # therefore change the judge request fingerprint on a later cache-only run.
        raw_text = path.read_bytes().decode("utf-8-sig")
        candidates = [raw_text, raw_text.replace("\r\n", "\n")]
        expected_digest = str(metadata.get("digest", ""))
        chosen = next(
            (text for text in candidates if hashlib.sha256(text.encode("utf-8")).hexdigest() == expected_digest),
            None,
        )
        if chosen is None:
            # Fall back to universal-newline decoding for older bundles, but only
            # after the digest-preserving candidates have been tried.
            chosen = path.read_text(encoding="utf-8-sig")
        metadata["text"] = chosen
        return EvidenceBundle(**metadata)
    except (OSError, ValueError, TypeError, json.JSONDecodeError, UnicodeDecodeError):
        return None
