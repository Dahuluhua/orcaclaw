from __future__ import annotations

import fnmatch
import posixpath
import shlex
import time
from typing import Any, Dict, List

from orca_openclaw.core.json_io import write_json
from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.job_runner import remote_job_root
from orca_openclaw.remote.job_store import append_job_event, job_dir, job_relpath, record_remote_artifact
from orca_openclaw.remote.ssh_session import SshSession


def cleanup_remote_junk(
    session: SshSession,
    profile: RemoteProfile,
    run_id: str,
    submission_id: str,
    job_id: str,
) -> Dict[str, Any]:
    cfg = profile.remote_cleanup or {}
    if not cfg.get("enabled", False) or not cfg.get("delete_after_download", False):
        return {"enabled": False, "deleted": [], "warnings": []}
    patterns = [str(x) for x in (cfg.get("delete_patterns") or [])]
    never = [str(x) for x in (cfg.get("never_delete") or [])]
    remote_root = remote_job_root(profile, run_id, submission_id, job_id)
    candidates: List[str] = []
    warnings: List[Dict[str, str]] = []
    for subdir in [".", "generated_outputs"]:
        base = remote_root if subdir == "." else posixpath.join(remote_root, subdir)
        try:
            names = session.listdir(base)
        except Exception as exc:
            warnings.append({"base": base, "error_type": type(exc).__name__, "error": str(exc)})
            continue
        for name in names:
            if _matches(name, patterns) and not _matches(name, never):
                candidates.append(posixpath.join(base, name))
    deleted: List[str] = []
    for remote_path in sorted(set(candidates)):
        try:
            session.exec("rm -f -- " + shlex.quote(session.remote_abspath(remote_path)), check=False)
            deleted.append(remote_path)
        except Exception as exc:
            warnings.append({"remote_path": remote_path, "error_type": type(exc).__name__, "error": str(exc)})
    manifest = {
        "submission_id": submission_id,
        "job_id": job_id,
        "enabled": True,
        "deleted_count": len(deleted),
        "deleted_remote_paths": deleted,
        "warnings": warnings,
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    path = job_dir(run_id, job_id, submission_id) / "cleanup_manifest.json"
    write_json(path, manifest)
    record_remote_artifact(
        run_id,
        job_id,
        kind="remote_cleanup_manifest",
        relpath=job_relpath(submission_id, job_id, "cleanup_manifest.json"),
        name="cleanup_manifest.json",
    )
    append_job_event(
        run_id,
        job_id,
        {"event": "remote_cleanup_finished", "deleted_count": len(deleted), "warning_count": len(warnings)},
        submission_id=submission_id,
    )
    return manifest


def _matches(name: str, patterns: List[str]) -> bool:
    return any(fnmatch.fnmatch(name, pat) for pat in patterns)
