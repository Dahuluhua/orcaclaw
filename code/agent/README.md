# ORCA OpenClaw Workflow Agent

This project gives one OpenClaw Session the tools needed to plan, run, monitor,
and analyze a complete computational-chemistry task with ORCA.

The execution model is intentionally direct:

```text
one physical OpenClaw Session
  -> one user request
  -> one durable ORCA run
  -> one or many geometries, inputs, branches, and remote jobs
  -> automatic download and parsing
  -> one evidence-based final answer
```

The model controls scientific choices and workflow planning. The backend
provides authoritative artifacts, execution state, bounded output indexes, and
same-Session completion callbacks. It does not impose a task-specific workflow
or acceptance state machine.

## Main capabilities

- Preserve the original user request in the run manifest.
- Prepare or import one or many molecular geometries.
- Write model-authored XYZ-based ORCA inputs after bounded local structure and
  charge/multiplicity checks.
- Submit multiple inputs as single, Slurm array, or packed jobs.
- Retain explicit output files such as `ORCA.gbw` and stage them as sidecars for
  dependent calculations.
- Monitor, cancel, download, and parse real remote ORCA jobs.
- Retrieve compact section catalogs and bounded raw evidence from large output
  files.
- Inspect and render structures or cube data with Avogadro 2 or headless tools.
- Resume work in the same Session when a background task completes.

Batch molecular calculations use the same run and remote-submission tools as a
single calculation: create multiple run-local inputs and pass them together to
`submit_orca_remote_jobs`. No separate orchestration layer is required.

## Install

No SSH key or Gateway token is bundled. Keep credentials outside the repository,
then follow the [project guide](docs/PROJECT_GUIDE.md#installation-and-configuration)
to configure remote execution and install the local skills, MCP server, and
workflow plugin:

```bash
python scripts/install_openclaw_config_schema_driven.py \
  --project-root "$PWD" \
  --config ~/.openclaw/openclaw.json \
  --python "$(command -v python)" \
  --enable-workflow-hook

openclaw config validate
openclaw gateway restart
```

## One-shot Session testing

The test utility sends a UTF-8 request file exactly as stored. It does not add
instructions or normalize whitespace.

```bash
python scripts/openclaw_session_once.py start \
  --message-file request/example1.txt

python scripts/openclaw_session_once.py inspect \
  --session-key 'agent:main:dashboard:...'

python scripts/openclaw_session_once.py stop \
  --session-key 'agent:main:dashboard:...'
```

`stop` aborts the active Agent Run, suppresses pending callbacks, cancels bound
remote work when needed, and deletes the physical Session and transcript.

## Runtime checks

Validate the OpenClaw configuration and start a fresh one-shot Session with an
unchanged request file. Inspect the resulting remote submission, downloaded
artifacts, parser records, and callback before treating the deployment as
ready. The current MCP surface is listed in
`configs/orca_tool_surface_v0_7_1.json`.

Architecture, runtime boundaries, evidence retrieval, visualization, and
end-to-end validation are documented in the
[project guide](docs/PROJECT_GUIDE.md).
