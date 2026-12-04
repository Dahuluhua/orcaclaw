# ORCA OpenClaw Project Guide

## Execution model

One physical OpenClaw Session owns one user task and one durable ORCA run:

```text
Session -> user request -> run_id
        -> geometries, inputs, branches, submissions, and jobs
        -> downloaded artifacts and bounded evidence
        -> one evidence-based answer
```

Call `create_orca_run` once and pass its `run_id` explicitly to every later
run-scoped tool. A run may contain many molecules and calculations, so batch
work uses the same run and submission tools rather than another orchestration
identity. Preserve user-supplied coordinates and the original request.

The model owns the scientific plan: method selection, alternatives, active
spaces, comparability, interpretation, and whether the available evidence
answers the request. The backend owns factual operations: durable artifacts,
input-boundary checks, SSH/Slurm execution, downloads, parsing indexes, and
same-Session notifications. Tool completion is not scientific acceptance, and
the backend does not dictate a task-specific sequence or final conclusion.

## Installation and configuration

Use the intended Python environment, then install the project skills, MCP
server, and workflow plugin into the existing OpenClaw configuration:

```bash
python scripts/install_openclaw_config_schema_driven.py \
  --project-root "$PWD" \
  --config ~/.openclaw/openclaw.json \
  --python "$(command -v python)" \
  --enable-workflow-hook

openclaw config validate
openclaw gateway restart
openclaw gateway status
```

Keep SSH private keys, passwords, API keys, and Gateway tokens outside the
repository. Put an HPC key in a user-owned location such as
`~/.ssh/orca_hpc_key`, set mode `0600`, and point the local SSH configuration
or its supported environment override to that path. Do not commit credentials
or copy them into a run artifact. Remote runtime, scheduler, download, and
cleanup settings live in `configs/remote_execution.default.json`; host identity
and credential references live in the local `configs/ssh_config.json` setup.

## Skills and tools

The prompt-facing tool surface deliberately stays small, with the authoritative tool list in
`configs/orca_tool_surface_v0_7_1.json`.

- `orca` is the compact execution and evidence-navigation center. Detailed
  input/version and remote-execution mechanics are loaded from its references
  only when needed.
- `literature-guidance` covers local PaperQA literature context.
- `orca-visualization` covers requested structure and cube visualization.
- `skills/chemistry` contains focused, automatically discoverable guidance for
  ground states, active spaces, ligand fields, core spectroscopy, magnetic
  resonance, hyperfine/Mössbauer properties, state crossings, and spin-phonon
  calculations. Only the relevant direction should be loaded for a task.

Tools return observations, identifiers, artifact references, and explicit
errors. They do not assign confidence scores, decide scientific sufficiency, or
encode a hidden workflow. Add a tool only when it exposes a distinct factual
capability that the existing general tools cannot express.

## Background work and callbacks

Long remote, PaperQA, and knowledge-query operations return a compact
background-task envelope. The workflow plugin binds its task ID to the trusted
current Session context. When the worker reaches a terminal result, it sends a
short, idempotent callback through Gateway `sessions.send` to that same
Session. The callback identifies the inspection tool and arguments; the full
result stays in durable artifacts.

This is a real asynchronous callback, not model polling or a simulated
completion. After receiving it, the model inspects the operation once and
decides the next scientific step from the original request and accumulated
evidence.

## Remote execution and sidecars

One call to `submit_orca_remote_jobs` reserves a submission containing one or
more jobs for a detached uploader. `submission_id` identifies the submit/monitor operation;
`job_id` and `slurm_ref` identify each concrete ORCA execution. Inspect those
authoritative records rather than inferring state from filenames or log words.
Do not overwrite referenced input, XYZ, or sidecar artifacts after reservation;
write revisions to a new run-relative path and cancel/resubmit when appropriate.

An ORCA application failure remains an explicit failed calculation even when
its output was successfully downloaded and indexed for diagnosis. SSH,
transfer, scheduler, and application failures retain their concrete error
context. A failed input can therefore inform a revised scientific plan without
being reported as a successful calculation.

Scratch files are not implicitly preserved. For a dependent calculation:

1. List each required producer filename in `retain_output_files` at submission.
2. After successful completion, take its returned
   `retained_output_artifacts[].relpath`.
3. Pass it as `input_sidecars=[{"relpath": artifact["relpath"],
   "filename": "seed.gbw"}]`. Here `filename` is the consumer bundle basename
   referenced by its ORCA input; do not pass the producer artifact's `name`
   field in its place.

This is the supported path for wavefunction restart files and other explicit
job-to-job dependencies.

## Literature and ORCA documentation

PaperQA supplies published context for method choice, benchmark background,
and interpretation limits. It does not certify the current calculation and is
not an ORCA syntax manual. Query an existing library narrowly before ingesting
new papers; only completed answers and their cited sources count as literature
evidence.

The ORCA manual knowledge graph answers concrete questions about ORCA keywords,
modules, syntax, and input/output conventions. It does not replace PaperQA or
computed evidence. If either source is unavailable or inconclusive, keep that
failure visible and use a small real ORCA smoke calculation when runtime
compatibility is the question.

## Output evidence

Large ORCA outputs are indexed as records, headings, sections, and raw pages.
Keep model context bounded:

1. Use `retrieve_orca_output_evidence` with a few precise section targets.
2. Read selected occurrences with `read_orca_output_section`.
3. Use `read_orca_output_pages` only for a precise audit or a missing section.

Final claims should identify the relevant run, input, submission/job, parser
record, and raw output section. Catalogs and statuses locate evidence; they do
not replace the numerical text. Distinguish computed results, literature
context, and scientific inference in the answer.

## Avogadro 2 and visualization

Visualization is opt-in and uses exact user-selected or accepted run artifacts.
Do not choose the newest file heuristically, and do not render failed or
superseded results as final data. Avogadro 2 provides interactive opening and
native snapshots; the headless standardized renderer provides reproducible
isovalues and colors from `configs/visualization.avogadro.json`.

Plan requested ORCA cube output before submission. Keep alpha and beta frontier
orbitals labelled for open-shell systems, save images with provenance under the
run artifacts, and reuse existing accepted XYZ/cube files for later rendering
when possible. Local rendering never substitutes for a missing remote
calculation.

## Validation

Validate the configured OpenClaw runtime after code or configuration changes:

```bash
openclaw config validate
openclaw gateway restart
openclaw gateway status
```

Then validate the actual integration with a fresh physical Session and the
unaltered request file:

```bash
python scripts/openclaw_session_once.py start \
  --message-file request/example.txt

python scripts/openclaw_session_once.py inspect \
  --session-key 'agent:main:dashboard:...'

python scripts/openclaw_session_once.py stop \
  --session-key 'agent:main:dashboard:...'
```

For an end-to-end acceptance run, verify the created manifest, real Gateway
callback, SSH/Slurm submission, ORCA exit record, downloaded artifacts, and raw
evidence. Offline checks support this validation but do not replace it.
