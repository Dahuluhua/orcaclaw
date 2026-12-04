from __future__ import annotations

import argparse
import json
import time
import traceback
from pathlib import Path
from typing import Any

from orca_openclaw.remote.cleanup import cleanup_remote_junk
from orca_openclaw.remote.config import get_profile
from orca_openclaw.remote.job_monitor import download_remote_outputs, downloaded_remote_execution_facts
from orca_openclaw.remote.job_store import append_job_event, job_dir, write_execution_receipt
from orca_openclaw.remote.session_pool import get_session


def _write_result(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    tmp.replace(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Download one completed remote ORCA job and write a background result.")
    parser.add_argument("--input-file", required=True)
    parser.add_argument("--output-file", required=True)
    parser.add_argument("--debug-dir", required=True)
    args = parser.parse_args()

    output_file = Path(args.output_file).expanduser().resolve()
    try:
        payload = json.loads(Path(args.input_file).read_text(encoding="utf-8"))
        run_id = str(payload.get("run_id") or "")
        job_id = str(payload.get("job_id") or "")
        profile_name = str(payload.get("profile") or "default")
        config_path = payload.get("config_path") or None
        exit_raw = payload.get("exit_code")
        try:
            exit_code = int(exit_raw) if exit_raw is not None else None
        except Exception:
            exit_code = None
        if not run_id or not job_id:
            raise ValueError("run_id and job_id are required for remote download worker.")
        profile = get_profile(profile_name, config_path=config_path)
        session = get_session(profile)
        downloaded = download_remote_outputs(session, profile, run_id, job_id)
        cleanup_manifest = None
        try:
            cleanup_manifest = cleanup_remote_junk(session, profile, run_id, job_id)
        except Exception as cleanup_exc:
            append_job_event(run_id, job_id, {"event": "remote_cleanup_warning", "error_type": type(cleanup_exc).__name__, "error": str(cleanup_exc)})
        facts = downloaded_remote_execution_facts(exit_code, job_dir(run_id, job_id) / "downloaded")
        write_execution_receipt(run_id, job_id, downloaded=downloaded)
        append_job_event(run_id, job_id, {"event": "job_downloaded", "exit_code": exit_code, "downloaded_output_count": len(downloaded)})
        _write_result(output_file, {
            "status": "completed",
            "payload": {
                "run_id": run_id,
                "job_id": job_id,
                "profile": profile_name,
                "exit_code": exit_code,
                "process_state": facts.get("process_state"),
                "has_nonzero_exit_code": facts.get("has_nonzero_exit_code"),
                "has_orca_error": facts.get("has_orca_error"),
                "orca_terminated_normally": facts.get("orca_terminated_normally"),
                "orca_error_termination": facts.get("orca_error_termination"),
                "downloaded_output_count": len(downloaded),
                "downloaded": downloaded,
                "cleanup_manifest_relpath": f"remote/jobs/{job_id}/cleanup_manifest.json" if cleanup_manifest else None,
                "execution_receipt_relpath": f"remote/jobs/{job_id}/execution_receipt.json",
                "finished_at": time.time(),
            },
        })
        return 0
    except Exception as exc:
        _write_result(output_file, {
            "status": "failed",
            "error_type": type(exc).__name__,
            "error": str(exc),
            "traceback": traceback.format_exc(),
        })
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
