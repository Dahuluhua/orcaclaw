from __future__ import annotations

import posixpath
import shlex
from pathlib import Path
from typing import Any, Dict

from orca_openclaw.remote.config import RemoteProfile
from orca_openclaw.remote.job_store import append_job_event
from orca_openclaw.remote.ssh_session import SshSession


def remote_run_root(profile: RemoteProfile, run_id: str) -> str:
    return posixpath.join(profile.remote_root.rstrip("/"), run_id)


def remote_submission_root(profile: RemoteProfile, run_id: str, submission_id: str) -> str:
    return posixpath.join(remote_run_root(profile, run_id), "submissions", submission_id)


def remote_job_root(profile: RemoteProfile, run_id: str, submission_id: str, job_id: str) -> str:
    return posixpath.join(remote_submission_root(profile, run_id, submission_id), "jobs", job_id)


def upload_bundle(
    session: SshSession,
    profile: RemoteProfile,
    run_id: str,
    submission_id: str,
    job_id: str,
    stage_dir: Path,
) -> Dict[str, Any]:
    """Upload one immutable job payload below its parent submission."""

    root = remote_job_root(profile, run_id, submission_id, job_id)
    session.mkdir_p(root)
    uploaded = []
    for p in sorted(stage_dir.iterdir()):
        if p.is_file():
            remote_path = posixpath.join(root, p.name)
            session.put_file(p, remote_path)
            uploaded.append({"name": p.name, "remote_path": remote_path})
            if p.name.endswith(".sh"):
                session.exec("chmod +x " + shlex.quote(session.remote_abspath(remote_path)), check=True)
    append_job_event(
        run_id,
        job_id,
        {"event": "uploaded_bundle", "file_count": len(uploaded)},
        submission_id=submission_id,
    )
    return {"remote_root": root, "uploaded": uploaded}
