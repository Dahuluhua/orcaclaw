from __future__ import annotations

import re
from typing import Any, Dict, Optional, Tuple

from orca_openclaw.remote.config import RemoteProfile

_PAL_BLOCK_RE = re.compile(r"(?P<block>%pal\b.*?\bend)", re.IGNORECASE | re.DOTALL)
_INLINE_PAL_RE = re.compile(r"%pal\s+nprocs\s+[-+]?\d+\s+end", re.IGNORECASE)
_NPROCS_RE = re.compile(r"(\bnprocs\s+)([-+]?\d+)", re.IGNORECASE)
_MAXCORE_RE = re.compile(r"^\s*%maxcore\s+[-+]?\d+\s*$", re.IGNORECASE | re.MULTILINE)
_ROUTE_LINE_RE = re.compile(r"^\s*!.*$", re.MULTILINE)


def resolve_job_resources(
    profile: RemoteProfile,
    *,
    nprocs: Optional[int] = None,
    scheduler_cores: Optional[int] = None,
    maxcore_mb: Optional[int] = None,
) -> Dict[str, Any]:
    """Resolve factual execution resources for a remote ORCA submission.

    This is a machine-side resource contract, not scientific content. It keeps the
    scheduler allocation and ORCA %pal/%maxcore controls aligned before upload.
    """

    cfg = dict(getattr(profile, "resources", {}) or {})
    sched = dict(profile.scheduler or {})
    runner = dict(profile.runner or {})

    default_nprocs = _positive_int(cfg.get("default_nprocs"), _positive_int(runner.get("default_nprocs"), None))
    if default_nprocs is None:
        default_nprocs = 1
    value_nprocs = _positive_int(nprocs, default_nprocs) or 1

    default_maxcore = _positive_int(cfg.get("default_maxcore_mb"), _positive_int(runner.get("default_maxcore_mb"), None))
    value_maxcore = _positive_int(maxcore_mb, default_maxcore)

    # Explicit submit-time scheduler cores should win. If omitted, keep the
    # scheduler allocation aligned with ORCA %pal nprocs. scheduler.cores remains
    # a legacy fallback only when nprocs cannot be resolved.
    value_scheduler_cores = _positive_int(scheduler_cores, None)
    if value_scheduler_cores is None:
        value_scheduler_cores = value_nprocs
    if value_scheduler_cores is None:
        value_scheduler_cores = _positive_int(sched.get("cores"), 1)
    if value_scheduler_cores is None:
        value_scheduler_cores = 1
    value_scheduler_cores = max(int(value_scheduler_cores), int(value_nprocs))

    # max_nprocs is still accepted as an optional administrator safety cap, but
    # it is intentionally absent from the default profile so config acts as a
    # fallback instead of locking dynamic probe-selected resources to 1 core.
    max_nprocs = _positive_int(cfg.get("max_nprocs"), None)
    if max_nprocs is not None:
        value_nprocs = min(int(value_nprocs), max_nprocs)
        value_scheduler_cores = min(int(value_scheduler_cores), max_nprocs)
        value_scheduler_cores = max(int(value_scheduler_cores), int(value_nprocs))

    return {
        "nprocs": int(value_nprocs),
        "scheduler_cores": int(value_scheduler_cores),
        "maxcore_mb": int(value_maxcore) if value_maxcore is not None else None,
        "enforce_on_submit": bool(cfg.get("enforce_on_submit", True)),
    }


def apply_orca_resource_policy(input_text: str, resources: Dict[str, Any]) -> Tuple[str, Dict[str, Any]]:
    """Return ORCA input text with factual resource controls upserted.

    The function only edits machine resource directives (%pal nprocs and
    %maxcore). It does not change method, basis, charge, multiplicity, or task
    keywords such as Opt/Freq.
    """

    text = (input_text or "").rstrip() + "\n"
    if not bool(resources.get("enforce_on_submit", True)):
        return text, {"changed": False, "changes": [], "effective_resources": resources}

    changes = []
    nprocs = _positive_int(resources.get("nprocs"), None)
    if nprocs is not None:
        new_text, changed = _upsert_pal_nprocs(text, nprocs)
        if changed:
            changes.append(f"%pal nprocs {nprocs}")
        text = new_text

    maxcore = _positive_int(resources.get("maxcore_mb"), None)
    if maxcore is not None:
        new_text, changed = _upsert_maxcore(text, maxcore)
        if changed:
            changes.append(f"%maxcore {maxcore}")
        text = new_text

    return text.rstrip() + "\n", {"changed": bool(changes), "changes": changes, "effective_resources": resources}


def _upsert_pal_nprocs(text: str, nprocs: int) -> Tuple[str, bool]:
    inline = _INLINE_PAL_RE.search(text)
    if inline:
        replacement = f"%pal nprocs {nprocs} end"
        old = inline.group(0)
        return text[:inline.start()] + replacement + text[inline.end():], old.strip().lower() != replacement.lower()

    block = _PAL_BLOCK_RE.search(text)
    if block:
        old_block = block.group("block")
        if _NPROCS_RE.search(old_block):
            new_block = _NPROCS_RE.sub(rf"\g<1>{nprocs}", old_block, count=1)
        else:
            lines = old_block.splitlines()
            if len(lines) == 1:
                new_block = f"%pal nprocs {nprocs} end"
            else:
                insert_at = max(1, len(lines) - 1)
                lines.insert(insert_at, f"  nprocs {nprocs}")
                new_block = "\n".join(lines)
        return text[:block.start()] + new_block + text[block.end():], new_block != old_block

    insertion = f"\n%pal nprocs {nprocs} end\n"
    route = _ROUTE_LINE_RE.search(text)
    if route:
        end = route.end()
        return text[:end] + insertion + text[end:], True
    return insertion.lstrip() + text, True


def _upsert_maxcore(text: str, maxcore_mb: int) -> Tuple[str, bool]:
    replacement = f"%maxcore {maxcore_mb}"
    m = _MAXCORE_RE.search(text)
    if m:
        old = m.group(0).strip()
        return text[:m.start()] + replacement + text[m.end():], old.lower() != replacement.lower()

    pal = _PAL_BLOCK_RE.search(text) or _INLINE_PAL_RE.search(text)
    if pal:
        end = pal.end()
        return text[:end] + f"\n{replacement}" + text[end:], True
    route = _ROUTE_LINE_RE.search(text)
    if route:
        end = route.end()
        return text[:end] + f"\n\n{replacement}" + text[end:], True
    return replacement + "\n" + text, True


def _positive_int(value: Any, default: Optional[int]) -> Optional[int]:
    if value is None or value == "":
        return default
    try:
        parsed = int(value)
    except Exception:
        return default
    if parsed <= 0:
        return default
    return parsed
